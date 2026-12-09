"""Design-only SQLite constraints and group rollback reference, no product code."""
import sqlite3, hashlib, tempfile
from pathlib import Path
P=Path(__file__).parent
BASE=(P/'p1-metadata-schema.sql').read_bytes()
assert hashlib.sha1(b'blob '+str(len(BASE)).encode()+b'\0'+BASE).hexdigest()=='f24b5c1105900475f3ce0114d4c9d7b196b0cffb'
EXT=(P/'p1-publication-schema.sql').read_text()
T='2026-01-01T00:00:00.000000Z'; END='2027-01-01T00:00:00.000000Z'
def setup(db):
    db.execute('PRAGMA foreign_keys=ON');db.execute('PRAGMA journal_mode=WAL');db.execute('PRAGMA synchronous=FULL')
    db.executescript('BEGIN IMMEDIATE;\n'+BASE.decode()+EXT+'COMMIT;')
    db.executescript("""BEGIN;
INSERT INTO source VALUES('s','root',NULL,'candidate');
INSERT INTO source_version VALUES('s',1,'{}','h','2026-01-01');
UPDATE source SET active_version=1,status='approved';
INSERT INTO rights_version VALUES('r','s','d',1,'https://test.invalid','h','2026-01-01','2027-01-01','{}');
INSERT INTO rights_state VALUES('s','d','r','active',1);
INSERT INTO dataset_binding VALUES('s',1,'d','r','h','h','{}','enabled');
INSERT INTO source_dataset_state VALUES('s','d',1,'active',1);
INSERT INTO dataset VALUES('a','observations','scope',NULL,0),('b','observations','scope',NULL,0),('foreign','observations','other',NULL,0);
INSERT INTO coverage_stream VALUES('stream','scope','s','d','selector','calendar','policy');
INSERT INTO coverage_epoch VALUES('stream',1,0,1,1,1,'2026-01-01');
INSERT INTO coverage_projection VALUES('stream',1,0,0,1);
COMMIT;""")
def request(db,key):
    db.execute("INSERT INTO ingest_request VALUES(?, 'scope','hash','s',1,'d',1,1,'running',NULL,1,?,'fence',NULL)",(key,END))
def event(db,key):
    db.execute('INSERT INTO outbox VALUES(?,?,?,?,?,?,?,?,NULL)',(key,key,key,'publish','1.0.0',key,key,T))
def receipt(db,key,status,manifest=None,group=None,accepted=0,rejected=0,diag='[]'):
    event(db,'event-'+key)
    db.execute('INSERT INTO ingest_receipt VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)',('receipt-'+key,key,'scope','hash',status,manifest,group,'event-'+key,accepted,rejected,diag,'digest',T))
def finish(db,key,status='committed'):
    db.execute('UPDATE ingest_request SET state=?,result_ref=?,lease_until=NULL,fence=NULL WHERE key=?',(status,'receipt-'+key,key))
def pointer(db,d):return db.execute('SELECT generation,active_manifest_id FROM dataset WHERE id=?',(d,)).fetchone()
def publish_member(db,key,d,expected,group):
    parent=pointer(db,d)[1]
    db.execute("INSERT INTO manifest VALUES(?,?,?,?,?,'logical','hash',?,'published')",('m-'+key,d,parent,expected if parent else None,expected+1,T))
    receipt(db,key,'committed','m-'+key,group,1)
    assert db.execute('UPDATE dataset SET generation=?,active_manifest_id=? WHERE id=? AND generation=?',(expected+1,'m-'+key,d,expected)).rowcount==1,'CAS'
    finish(db,key)
def main():
    passed=[]
    def check(k,v):assert v,k;passed.append(k)
    def reject(k,fn):
        db.execute('BEGIN IMMEDIATE')
        try:fn();db.commit()
        except (sqlite3.IntegrityError,AssertionError):db.rollback();passed.append(k)
        else:raise AssertionError(k)
    with tempfile.TemporaryDirectory() as td:
        db=sqlite3.connect(Path(td)/'metadata.sqlite',isolation_level=None);setup(db)
        for key in ('a','b','empty','bad','quarantine','wrong','partial'):request(db,key)
        def group(fail):
            event(db,'group-event');db.execute("INSERT INTO publication_group VALUES('group','scope','hash','group-event',2,?)",(T,))
            publish_member(db,'a','a',0,'group')
            if fail:raise AssertionError('second member stale')
            publish_member(db,'b','b',0,'group')
            assert db.execute("SELECT count(DISTINCT m.dataset_id) FROM ingest_receipt r JOIN manifest m ON m.id=r.manifest_id WHERE group_id='group'").fetchone()==(2,)
        reject('group rollback after first member',lambda:group(True))
        check('no half group',pointer(db,'a')==(0,None) and pointer(db,'b')==(0,None) and db.execute('SELECT count(*) FROM outbox').fetchone()==(0,))
        db.execute('BEGIN IMMEDIATE');group(False);db.commit()
        check('group committed',pointer(db,'a')==(1,'m-a') and pointer(db,'b')==(1,'m-b'))
        check('member receipts',db.execute('SELECT count(*) FROM ingest_receipt').fetchone()==(2,))
        check('same file events',db.execute('SELECT count(*) FROM outbox').fetchone()==(3,))
        reject('group immutable',lambda:db.execute("UPDATE publication_group SET member_count=3 WHERE id='group'"))
        reject('receipt immutable',lambda:db.execute("DELETE FROM ingest_receipt WHERE id='receipt-a'"))
        reject('terminal without receipt',lambda:finish(db,'wrong'))
        reject('empty with rejects',lambda:receipt(db,'bad','empty',rejected=1,diag='[{}]'))
        reject('empty missing diagnostic',lambda:receipt(db,'bad','empty'))
        db.execute('BEGIN IMMEDIATE');receipt(db,'empty','empty',diag='[{"code":"NO_RECORDS_VERIFIED"}]');db.execute("INSERT INTO coverage_proof VALUES('proof','stream',1,'receipt-empty',0,1,'complete','proofhash')");db.execute("UPDATE coverage_projection SET watermark_tick=1,generation=2 WHERE stream_id='stream'");finish(db,'empty');db.commit()
        check('empty advances without manifest',pointer(db,'a')==(1,'m-a') and db.execute("SELECT watermark_tick FROM coverage_projection").fetchone()==(1,))
        reject('watermark regresses',lambda:db.execute("UPDATE coverage_projection SET watermark_tick=0,generation=3"))
        reject('proof immutable',lambda:db.execute("UPDATE coverage_proof SET hi_tick=3"))
        db.execute('BEGIN IMMEDIATE');receipt(db,'quarantine','quarantined',rejected=1,diag='[{}]');finish(db,'quarantine','quarantined');db.commit()
        reject('quarantine terminal immutable',lambda:db.execute("UPDATE ingest_request SET error_code='changed' WHERE key='quarantine'"))
        reject('quarantine coverage',lambda:db.execute("INSERT INTO coverage_proof VALUES('q','stream',1,'receipt-quarantine',1,2,'complete','hash')"))
        db.execute("INSERT INTO coverage_epoch VALUES('stream',2,0,1,1,1,?)",(T,));db.execute("UPDATE coverage_projection SET epoch=2,watermark_tick=0,generation=3")
        check('epoch explicit reset',db.execute('SELECT epoch,watermark_tick FROM coverage_projection').fetchone()==(2,0))
        reject('stale proof',lambda:db.execute("INSERT INTO coverage_proof VALUES('stale','stream',1,'receipt-empty',1,2,'complete','hash')"))
        reject('manifest wrong scope',lambda:(db.execute("INSERT INTO manifest VALUES('foreign-m','foreign',NULL,NULL,1,'l','h',?,'published')",(T,)),receipt(db,'wrong','committed','foreign-m',accepted=1)))
        check('integrity',db.execute('PRAGMA integrity_check').fetchone()==('ok',) and not db.execute('PRAGMA foreign_key_check').fetchall())
        db.close()
    print(sqlite3.sqlite_version, len(passed), 'checks passed',passed)
    print('extension sha256',hashlib.sha256(EXT.encode()).hexdigest())
if __name__=='__main__':main()
