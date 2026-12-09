"""Reference transaction checks on exact metadata + catalog DDL; not product code."""
import sqlite3, tempfile, hashlib
from pathlib import Path
from publication_schema_reference import setup, request, receipt, finish, pointer, event, publish_member, T, END
P=Path(__file__).parent
assert hashlib.sha1(b'blob '+str(len((P/'p1-publication-schema.sql').read_bytes())).encode()+b'\0'+(P/'p1-publication-schema.sql').read_bytes()).hexdigest()=='5e9d218e73a67b71f64ad231ec2d62979dda5faa'
def one(db,q,args=()):return db.execute(q,args).fetchone()
def guard(db,key,scope,digest,fence,now,allowed=True,verified=True):
    r=one(db,'''SELECT q.scope_hash,q.request_hash,q.state,q.fence,q.lease_until,q.result_ref,q.source_version,q.rights_generation,q.activation_generation,s.status,s.active_version,x.status,x.generation,v.expires_at,a.status,a.source_version,a.generation,b.intent,b.rights_id,x.rights_id FROM ingest_request q JOIN source s ON s.id=q.source_id JOIN rights_state x ON x.source_id=q.source_id AND x.dataset_key=q.dataset_key JOIN rights_version v ON v.id=x.rights_id JOIN source_dataset_state a ON a.source_id=q.source_id AND a.dataset_key=q.dataset_key JOIN dataset_binding b ON b.source_id=q.source_id AND b.source_version=q.source_version AND b.dataset_key=q.dataset_key WHERE q.key=?''',(key,))
    if not r or r[0]!=scope:return 'FORBIDDEN'
    if not allowed or r[11]!='active' or now>=r[13] or r[18]!=r[19]:return 'RIGHTS_DENIED'
    if digest!=r[1]:return 'CONFLICT'
    if r[2] in ('committed','quarantined'):
        return 'REPLAY' if verified and one(db,'SELECT id FROM ingest_receipt WHERE id=? AND request_key=?',(r[5],key)) else 'INTEGRITY_FAILURE'
    if r[2]!='running' or r[3]!=fence or now>=r[4]:return 'STALE'
    if r[9]!='approved' or r[10]!=r[6] or r[12]!=r[7] or r[14]!='active' or r[15]!=r[6] or r[16]!=r[8] or r[17]!='enabled':return 'STALE'
    return 'OK' if verified else 'INTEGRITY_FAILURE'
def main():
    checks=[]
    def check(k,v):assert v,k;checks.append(k)
    def tx(db,key='a',**opts):
        db.execute('BEGIN IMMEDIATE')
        try:
            x=guard(db,key,opts.get('scope','scope'),opts.get('digest','hash'),opts.get('fence','fence'),opts.get('now',T),opts.get('allowed',True),opts.get('verified',True))
            if x!='OK':db.rollback();return x
            publish_member(db,key,'a',opts.get('expected',0),None)
            if opts.get('fail'):raise RuntimeError('fault')
            db.commit();return 'COMMITTED'
        except BaseException:db.rollback();raise
    with tempfile.TemporaryDirectory() as td:
        db=sqlite3.connect(Path(td)/'m.sqlite',isolation_level=None);setup(db);request(db,'a');request(db,'b')
        for name,kwargs,expected in [('wrong scope',{'scope':'other'},'FORBIDDEN'),('wrong digest',{'digest':'other'},'CONFLICT'),('wrong fence',{'fence':'other'},'STALE'),('expiry',{'now':END},'RIGHTS_DENIED'),('operation denied',{'allowed':False},'RIGHTS_DENIED'),('bad staging',{'verified':False},'INTEGRITY_FAILURE')]:
            check(name,tx(db,**kwargs)==expected)
        db.execute("UPDATE ingest_request SET lease_until=? WHERE key='a'",(T,));check('lease expiry',tx(db)=='STALE');db.execute("UPDATE ingest_request SET lease_until=? WHERE key='a'",(END,))
        db.execute("UPDATE source_dataset_state SET status='disabled',generation=2");check('disabled source binding',tx(db)=='STALE');db.execute("UPDATE source_dataset_state SET status='active',generation=3");check('stale activation generation',tx(db)=='STALE')
        # Rollback a transactional test of generation change rather than mutate immutable request identity.
        db.close();db=sqlite3.connect(Path(td)/'n.sqlite',isolation_level=None);setup(db);request(db,'a');request(db,'b')
        db.execute("UPDATE rights_state SET status='revoked',generation=2");check('revoked before write',tx(db)=='RIGHTS_DENIED');db.execute("UPDATE rights_state SET status='active',generation=3");check('stale rights generation',tx(db)=='STALE');db.close()
        db=sqlite3.connect(Path(td)/'p.sqlite',isolation_level=None);setup(db);request(db,'a');request(db,'b')
        try:tx(db,fail=True)
        except RuntimeError:pass
        else:raise AssertionError('fault')
        check('atomic rollback',pointer(db,'a')==(0,None) and one(db,'SELECT count(*) FROM outbox')==(0,))
        check('publish',tx(db)=='COMMITTED');check('lost ack replay',tx(db)=='REPLAY' and one(db,'SELECT count(*) FROM outbox')==(1,))
        check('replay corrupt',tx(db,verified=False)=='INTEGRITY_FAILURE');check('replay scope',tx(db,scope='other')=='FORBIDDEN')
        # Actual stale generation on a second publication, not only injected exception.
        try:tx(db,key='b',expected=0)
        except (sqlite3.IntegrityError,AssertionError):pass
        else:raise AssertionError('stale generation')
        check('stale generation rollback',pointer(db,'a')==(1,'m-a') and one(db,'SELECT count(*) FROM outbox')==(1,) and one(db,"SELECT state FROM ingest_request WHERE key='b'")==('running',))
        db.execute("UPDATE rights_state SET status='revoked',generation=2");check('revoked replay',tx(db)=='RIGHTS_DENIED')
        check('integrity',one(db,'PRAGMA integrity_check')==('ok',) and not db.execute('PRAGMA foreign_key_check').fetchall());db.close()
    print(sqlite3.sqlite_version,len(checks),'checks passed',checks)
if __name__=='__main__':main()
