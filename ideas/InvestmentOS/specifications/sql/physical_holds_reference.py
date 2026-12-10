"""Reduced-parent design test. Run in a disposable SQLite database only."""
import hashlib, sqlite3, tempfile
from pathlib import Path
P=Path(__file__).parent
BASE='''
CREATE TABLE source(id TEXT PRIMARY KEY,status TEXT,active_version INTEGER) STRICT;
CREATE TABLE rights_state(id TEXT PRIMARY KEY,status TEXT) STRICT;
CREATE TABLE source_dataset_state(id TEXT PRIMARY KEY,status TEXT) STRICT;
CREATE TABLE auth_principal(id TEXT PRIMARY KEY,state TEXT) STRICT;
CREATE TABLE auth_grant(id TEXT PRIMARY KEY,state TEXT) STRICT;
CREATE TABLE rights_version(source_id TEXT,dataset_key TEXT,id TEXT,PRIMARY KEY(source_id,dataset_key,id)) STRICT;
CREATE TABLE outbox(event_id TEXT PRIMARY KEY) STRICT;
CREATE TABLE snapshot_pin(pin_id TEXT PRIMARY KEY) STRICT;
CREATE TABLE dataset(id TEXT PRIMARY KEY,active_manifest_id TEXT) STRICT;
CREATE TABLE manifest(id TEXT PRIMARY KEY,descriptor_hash TEXT) STRICT;
CREATE TABLE physical_file(hash TEXT PRIMARY KEY,state TEXT) STRICT;
CREATE TABLE manifest_storage_state(manifest_id TEXT PRIMARY KEY REFERENCES manifest(id),state TEXT,generation INTEGER) STRICT;
CREATE TABLE manifest_file(manifest_id TEXT REFERENCES manifest(id),file_hash TEXT REFERENCES physical_file(hash),PRIMARY KEY(manifest_id,file_hash)) STRICT;
CREATE TRIGGER file_transition BEFORE UPDATE OF state ON physical_file BEGIN SELECT RAISE(ABORT,'placeholder'); END;
CREATE TRIGGER storage_transition BEFORE UPDATE ON manifest_storage_state BEGIN SELECT RAISE(ABORT,'placeholder'); END;
CREATE TRIGGER storage_available_guard BEFORE UPDATE OF state ON manifest_storage_state WHEN NEW.state='available' AND (NOT EXISTS(SELECT 1 FROM manifest_file WHERE manifest_id=OLD.manifest_id) OR EXISTS(SELECT 1 FROM manifest_file f JOIN physical_file p ON p.hash=f.file_hash WHERE f.manifest_id=OLD.manifest_id AND p.state<>'verified')) BEGIN SELECT RAISE(ABORT,'unverified manifest files'); END;
'''
# Reduced compatible parent columns. Existing catalog guard behavior is not retested here.
H='a'*64; H2='b'*64; D='c'*64; E='d'*64
checks=[]
def check(name,ok):
    assert ok,name; checks.append(name)
def reject(db,name,q,args=()):
    try: db.execute(q,args)
    except sqlite3.IntegrityError: checks.append(name)
    else: raise AssertionError(name)
def one(db,q,args=()):return db.execute(q,args).fetchone()
def epoch(db):return one(db,'SELECT epoch FROM physical_rights_epoch')[0]
def evidence(db,r,file,manifest,prior):
    db.execute('INSERT INTO outbox VALUES(?)',(r,))
    db.execute('INSERT INTO physical_recovery VALUES(?,?,?,?,?,?,?)',(r,file,manifest,prior,E,r,'issued'))
def main():
    with tempfile.TemporaryDirectory() as td:
        db=sqlite3.connect(Path(td)/'test.sqlite',isolation_level=None)
        db.execute('PRAGMA foreign_keys=ON');db.execute('PRAGMA journal_mode=WAL');db.execute('PRAGMA synchronous=FULL')
        db.executescript(BASE+(P/'p1-physical-holds.sql').read_text())
        check('initial epoch',epoch(db)==1)
        for table in ('rights_state','source_dataset_state','auth_principal','auth_grant'):
            col='status' if table in ('rights_state','source_dataset_state') else 'state'
            before=epoch(db);db.execute(f"INSERT INTO {table} VALUES('x','active')")
            check(table+' insert',epoch(db)==before+1)
            db.execute(f"UPDATE {table} SET {col}='revoked'")
            check(table+' update',epoch(db)==before+2)
            db.execute(f'DELETE FROM {table}')
            check(table+' delete',epoch(db)==before+3)
        db.execute("INSERT INTO source VALUES('s','approved',1)")
        before=epoch(db);db.execute('BEGIN IMMEDIATE');db.execute("UPDATE source SET status='disabled'")
        check('source epoch',epoch(db)==before+1);db.rollback()
        check('atomic epoch rollback',epoch(db)==before and one(db,'SELECT status FROM source')==('approved',))
        reject(db,'epoch rewind','UPDATE physical_rights_epoch SET epoch=1')
        reject(db,'epoch delete','DELETE FROM physical_rights_epoch')
        reject(db,'legacy pin blocked',"INSERT INTO snapshot_pin VALUES('old')")
        db.execute("INSERT INTO rights_version VALUES('s','k','right')")
        db.execute('INSERT INTO physical_file VALUES(?,\'verified\')',(H,));db.execute('INSERT INTO physical_file VALUES(?,\'verified\')',(H2,))
        db.execute('INSERT INTO manifest VALUES(?,?)',('m',D));db.execute("INSERT INTO manifest_storage_state VALUES('m','building',1)")
        db.execute('INSERT INTO manifest_file VALUES(?,?)',('m',H))
        reject(db,'no seal publication',"UPDATE manifest_storage_state SET state='available',generation=2 WHERE manifest_id='m'")
        reject(db,'no entitlement',"INSERT INTO physical_manifest_seal VALUES('m','{}',?,1)",(D,))
        reject(db,'wrong entitlement',"INSERT INTO physical_file_entitlement VALUES('m',?,'s','k','other')",(H,))
        db.execute("INSERT INTO physical_file_entitlement VALUES('m',?,'s','k','right')",(H,))
        reject(db,'wrong seal count',"INSERT INTO physical_manifest_seal VALUES('m','{}',?,2)",(D,))
        reject(db,'wrong seal hash',"INSERT INTO physical_manifest_seal VALUES('m','{}',?,1)",(E,))
        db.execute("INSERT INTO physical_manifest_seal VALUES('m','{}',?,1)",(D,))
        reject(db,'late file',"INSERT INTO manifest_file VALUES('m',?)",(H2,))
        reject(db,'immutable seal',"UPDATE physical_manifest_seal SET descriptor_json='{}'")
        reject(db,'immutable entitlement',"DELETE FROM physical_file_entitlement")
        db.execute("UPDATE manifest_storage_state SET state='available',generation=2 WHERE manifest_id='m'")
        db.execute("INSERT INTO dataset VALUES('d','m')")
        reject(db,'active retirement',"UPDATE manifest_storage_state SET state='retired',generation=3")
        db.execute("INSERT INTO physical_retention_hold VALUES('hold',?,'backup','backup-1','2026-12-10','active')",(H2,))
        reject(db,'backup hold deletion',"UPDATE physical_file SET state='deleting' WHERE hash=?",(H2,))
        reject(db,'hold identity',"UPDATE physical_retention_hold SET owner_id='other'")
        db.execute("UPDATE physical_retention_hold SET state='released' WHERE hold_id='hold'")
        reject(db,'hold reopen',"UPDATE physical_retention_hold SET state='active'")
        db.execute("UPDATE physical_file SET state='deleting' WHERE hash=?",(H2,))
        reject(db,'new hold during delete',"INSERT INTO physical_retention_hold VALUES('h2',?,'backup','b','t','active')",(H2,))
        db.execute("UPDATE physical_file SET state='deleted' WHERE hash=?",(H2,))
        reject(db,'unapproved reinstall',"UPDATE physical_file SET state='verified' WHERE hash=?",(H2,))
        db.execute('BEGIN IMMEDIATE');evidence(db,'r1',H2,None,'deleted');db.execute("UPDATE physical_file SET state='verified' WHERE hash=?",(H2,));db.rollback()
        check('repair rollback',one(db,'SELECT state FROM physical_file WHERE hash=?',(H2,))==('deleted',) and one(db,'SELECT count(*) FROM physical_recovery')==(0,) and one(db,'SELECT count(*) FROM outbox')==(0,))
        db.execute('BEGIN IMMEDIATE');evidence(db,'r1',H2,None,'deleted');db.execute("UPDATE physical_file SET state='verified' WHERE hash=?",(H2,));db.commit()
        check('repair consumed',one(db,"SELECT state FROM physical_recovery WHERE recovery_id='r1'")==('consumed',))
        db.execute("UPDATE physical_file SET state='quarantined' WHERE hash=?",(H2,))
        reject(db,'recovery replay',"UPDATE physical_file SET state='verified' WHERE hash=?",(H2,))
        db.execute('BEGIN IMMEDIATE');db.execute("UPDATE physical_file SET state='quarantined' WHERE hash=?",(H,));db.execute("UPDATE manifest_storage_state SET state='unavailable',generation=3");db.commit()
        reject(db,'unapproved manifest restore',"UPDATE manifest_storage_state SET state='available',generation=4")
        db.execute('BEGIN IMMEDIATE');evidence(db,'r2',None,'m','unavailable')
        reject(db,'corrupt file blocks manifest restore',"UPDATE manifest_storage_state SET state='available',generation=4");db.rollback()
        db.execute('BEGIN IMMEDIATE');evidence(db,'r3',H,None,'quarantined');db.execute("UPDATE physical_file SET state='verified' WHERE hash=?",(H,));evidence(db,'r2',None,'m','unavailable');db.execute("UPDATE manifest_storage_state SET state='available',generation=4");db.commit()
        check('exact restore state',one(db,"SELECT state,generation FROM manifest_storage_state WHERE manifest_id='m'")==('available',4))
        check('all recovery consumed',one(db,"SELECT count(*) FROM physical_recovery WHERE state='issued'")== (0,))
        reject(db,'recovery history immutable',"DELETE FROM physical_recovery")
        check('integrity',one(db,'PRAGMA integrity_check')==('ok',));check('FK',not db.execute('PRAGMA foreign_key_check').fetchall());db.close()
    print(sqlite3.sqlite_version,len(checks),checks)
    for n in ('p1-physical-holds.sql','physical_holds_reference.py'):
        b=(P/n).read_bytes();print(n,hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(),hashlib.sha256(b).hexdigest())
if __name__=='__main__':main()
