"""Exact-schema design oracle, temporary local files only; not application code."""
import hashlib, json, os, sqlite3, tempfile
from pathlib import Path
P=Path(__file__).parent
FILES={
'p1-metadata-schema.sql':'f24b5c1105900475f3ce0114d4c9d7b196b0cffb',
'p0-budget-schema.sql':'a3e51dd9727a49601d5686fe87eec3759ad1b1fb',
'p0-budget-guards.sql':'415e9269e827e25d98d4f2ef5764e978939c0a4c',
'p0-budget-accounting-guards.sql':'0e5e683d183c55cb41f517c46c9746f64b39e3f2',
'budget-exceptional-guards.sql':'0cdf8c15321ee6e39103d8b5bb8c1f0c2433bf4f',
'p1-publication-schema.sql':'5e9d218e73a67b71f64ad231ec2d62979dda5faa',
'p1-publication-seals.sql':'0975ef9fb97b3fb5ef990793205db909ad7ee975',
'p1-physical-catalog.sql':'7140ab79868bd474d7810c385fa8069293673f27',
'p1-physical-holds.sql':'0562ea37b4bd59670b2765ca852d0dce4de1fe07'}
T='2026-12-10T00:00:00.000000Z'; END='2026-12-10T00:15:00.000000Z'; NOW='2026-12-10T00:01:00.000000Z'
checks=[]
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def canon(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=True)
def digest(v):return sha(canon(v).encode())
def one(db,q,args=()):return db.execute(q,args).fetchone()
def check(name,value):assert value,name;checks.append(name)
def reject(db,name,fn,exc=(ValueError,sqlite3.IntegrityError)):
    try:fn()
    except exc:checks.append(name)
    else:raise AssertionError(name)
def load():
    s={}
    for n,h in FILES.items():
        raw=(P/n).read_bytes();assert blob(raw)==h,n;s[n]=raw.decode()
    b=s['p0-budget-schema.sql'];prefix='PRAGMA foreign_keys = ON;\nBEGIN IMMEDIATE;\n';assert b.count(prefix)==1 and b.endswith('COMMIT;\n')
    s['p0-budget-schema.sql']=b.replace(prefix,'',1)[:-8]
    return [s['p1-metadata-schema.sql'],''.join(s[n] for n in list(FILES)[1:5]),s['p1-publication-schema.sql'],s['p1-publication-seals.sql'],s['p1-physical-catalog.sql']+s['p1-physical-holds.sql']]
def fingerprint(db):
    rows=db.execute("SELECT type,name,tbl_name,sql FROM main.sqlite_schema WHERE name NOT IN ('sqlite_stat1','sqlite_stat4') ORDER BY type COLLATE BINARY,name COLLATE BINARY,tbl_name COLLATE BINARY").fetchall()
    return sha(json.dumps(rows,ensure_ascii=False,separators=(',',':')).encode())
def open_db(p):
    db=sqlite3.connect(p,isolation_level=None);db.execute('PRAGMA foreign_keys=ON');db.execute('PRAGMA journal_mode=WAL');db.execute('PRAGMA synchronous=FULL');return db
def apply(db,ms,expected=None,fail=None):
    db.execute('BEGIN IMMEDIATE')
    try:
        history=db.execute('SELECT version,checksum FROM schema_migration ORDER BY version').fetchall() if one(db,"SELECT 1 FROM sqlite_schema WHERE name='schema_migration'") else []
        if not history and one(db,"SELECT 1 FROM sqlite_schema WHERE name NOT LIKE 'sqlite_%' LIMIT 1"):raise ValueError('UNKNOWN_SCHEMA')
        if history!=[(i+1,sha(s.encode())) for i,s in enumerate(ms[:len(history)])]:raise ValueError('HISTORY')
        if expected and history and fingerprint(db)!=expected[len(history)-1]:raise ValueError('DRIFT')
        for i in range(len(history),len(ms)):
            if i in (3,4):
                tables=('ingest_receipt','publication_group') if i==3 else ('manifest','snapshot_pin','ingest_receipt','publication_group')
                if any(one(db,'SELECT 1 FROM '+t+' LIMIT 1') for t in tables):raise ValueError('NONEMPTY_PRE_RELEASE_HISTORY')
            buf=''
            for ch in ms[i]:
                buf+=ch
                if ch==';' and sqlite3.complete_statement(buf):db.execute(buf);buf=''
            assert not buf.strip()
            db.execute('INSERT INTO schema_migration VALUES(?,?,?)',(i+1,sha(ms[i].encode()),T))
            if expected and fingerprint(db)!=expected[i]:raise ValueError('DRIFT')
            if i+1==fail:raise ValueError('INJECTED')
        assert not db.execute('PRAGMA foreign_key_check').fetchall();db.commit();return len(ms)-len(history)
    except BaseException:db.rollback();raise
def seed(db):
    db.execute("INSERT INTO source VALUES('s','origin',NULL,'candidate')")
    db.execute("INSERT INTO source_version VALUES('s',1,'{}','h',?)",(T,))
    db.execute("UPDATE source SET active_version=1,status='approved' WHERE id='s'")
    db.execute("INSERT INTO rights_version VALUES('right','s','k',1,'https://test.invalid','h',?,?,'{}')",(T,END))
    db.execute("INSERT INTO rights_state VALUES('s','k','right','active',1)")
    db.execute("INSERT INTO dataset_binding VALUES('s',1,'k','right','h','h','{}','enabled')")
    db.execute("INSERT INTO source_dataset_state VALUES('s','k',1,'active',1)")
    db.execute("INSERT INTO dataset VALUES('d','observations','scope',NULL,0)")
def request(db,k):db.execute("INSERT INTO ingest_request VALUES(?,'scope',?,'s',1,'k',1,1,'running',NULL,1,?,?,NULL)",(k,'req-'+k,END,'f-'+k))
def event(db,e):db.execute("INSERT INTO outbox VALUES(?,?,?,'fixture','1.0.0',?,?,?,NULL)",(e,e,e,e,e,NOW))
def install(root,b):
    h=sha(b);tmp=root/(h+'.tmp');dst=root/h
    with tmp.open('xb') as f:f.write(b);f.flush();os.fsync(f.fileno())
    os.link(tmp,dst);tmp.unlink();fd=os.open(root,os.O_DIRECTORY);os.fsync(fd);os.close(fd)
    assert sha(dst.read_bytes())==h;return h
def publish(db,k,h,b,expected,fail=False):
    # Synthetic byte payload, NOT Parquet; provenance/authority simplified to one fixture source.
    m='m-'+k;rid='receipt-'+k;ev='e-'+k;desc={'manifest_id':m,'files':[h],'generation':expected+1};dh=digest(desc)
    db.execute('BEGIN IMMEDIATE')
    try:
        q=one(db,"SELECT r.state,r.fence,r.lease_until,x.status,x.generation,y.status,y.generation FROM ingest_request r JOIN rights_state x ON x.source_id=r.source_id AND x.dataset_key=r.dataset_key JOIN source_dataset_state y ON y.source_id=r.source_id AND y.dataset_key=r.dataset_key WHERE r.key=?",(k,))
        if q!=('running','f-'+k,END,'active',1,'active',1):raise ValueError('STALE')
        if not one(db,"SELECT 1 FROM physical_stage WHERE request_key=? AND file_hash=? AND fence=? AND state='active' AND expires_at>?",(k,h,'f-'+k,NOW)):raise ValueError('NO_STAGE')
        old=one(db,"SELECT generation,active_manifest_id FROM dataset WHERE id='d'")
        if old[0]!=expected:raise ValueError('CAS')
        db.execute("INSERT INTO manifest VALUES(?,'d',?,?,?,? ,?,?,'published')",(m,old[1],old[0] or None,expected+1,digest([h]),dh,NOW))
        db.execute("INSERT INTO manifest_storage_state VALUES(?,'building',1)",(m,));db.execute('INSERT INTO manifest_file VALUES(?,?)',(m,h));db.execute("INSERT INTO physical_file_entitlement VALUES(?,?,'s','k','right')",(m,h))
        db.execute('INSERT INTO physical_manifest_seal VALUES(?,?,?,1)',(m,canon(desc),dh))
        db.execute("UPDATE manifest_storage_state SET state='available',generation=2 WHERE manifest_id=?",(m,));db.execute("UPDATE dataset SET generation=?,active_manifest_id=? WHERE id='d' AND generation=?",(expected+1,m,expected))
        body={'request':k,'manifest':m,'accepted_count':1};bh=digest(body);event(db,ev)
        db.execute("INSERT INTO ingest_receipt VALUES(?,?,'scope',?,'committed',?,NULL,?,1,0,'[]',?,?)",(rid,k,'req-'+k,m,ev,bh,NOW));db.execute('INSERT INTO ingest_receipt_seal VALUES(?,?,?)',(rid,canon(body),bh))
        db.execute("UPDATE physical_stage SET state='consumed' WHERE request_key=? AND file_hash=?",(k,h))
        db.execute("UPDATE ingest_request SET state='committed',result_ref=?,lease_until=NULL,fence=NULL WHERE key=?",(rid,k))
        if fail:raise ValueError('INJECTED')
        db.commit();return m
    except BaseException:db.rollback();raise
def stage(db,k,h,b):
    db.execute("INSERT INTO physical_file VALUES(?, ?,1,'schema',2026,12,?,?,'verified')",(h,len(b),T,END))
    db.execute("INSERT INTO physical_stage VALUES(?,?,?, ?,?,'active')",('stage-'+k,k,h,'f-'+k,END))
def recovery(db,e,h,m,prior):
    event(db,e);db.execute("INSERT INTO physical_recovery VALUES(?,?,?,?,?,?,'issued')",(e,h,m,prior,'e'*64,e))
def main():
    ms=load();fps=[]
    with tempfile.TemporaryDirectory() as td:
        root=Path(td);prefixes=[]
        for i in range(1,6):
            db=open_db(root/f'prefix{i}');check('prefix'+str(i),apply(db,ms[:i])==i);fps.append(fingerprint(db));db.close()
        db=open_db(root/'upgrade');apply(db,ms[:4],fps);seed(db);prior=fingerprint(db)
        reject(db,'upgrade rollback',lambda:apply(db,ms,fps,fail=5));check('rollback history',one(db,'SELECT max(version) FROM schema_migration')==(4,) and fingerprint(db)==prior and one(db,"SELECT id FROM source") == ('s',))
        check('upgrade success',apply(db,ms,fps)==1 and fingerprint(db)==fps[-1]);check('no-op',apply(db,ms,fps)==0);db.close()
        db=open_db(root/'legacy');apply(db,ms[:4],fps);seed(db);db.execute("INSERT INTO manifest VALUES('old','d',NULL,NULL,1,'l','h',?,'published')",(T,));db.execute("INSERT INTO snapshot_pin VALUES('legacy','old','owner',NULL)")
        reject(db,'legacy history blocked',lambda:apply(db,ms,fps));check('legacy preserved',one(db,'SELECT max(version) FROM schema_migration')==(4,) and one(db,'SELECT pin_id FROM snapshot_pin')==('legacy',));db.close()
        db=open_db(root/'full');check('fresh five migrations',apply(db,ms,fps)==5)
        check('52 tables',one(db,"SELECT count(*) FROM sqlite_schema WHERE type='table' AND name NOT LIKE 'sqlite_%'")== (52,));seed(db);request(db,'a');request(db,'b')
        h1=install(root,b'first synthetic file');h2=install(root,b'second synthetic file');stage(db,'a',h1,b'first synthetic file');stage(db,'b',h2,b'second synthetic file')
        reject(db,'wrong-stage ownership',lambda:publish(db,'a',h2,b'',0))
        reject(db,'atomic failed publication',lambda:publish(db,'a',h1,b'',0,True));check('all publication rollback',one(db,"SELECT generation FROM dataset WHERE id='d'")== (0,) and one(db,'SELECT count(*) FROM ingest_receipt')==(0,) and one(db,'SELECT count(*) FROM outbox')==(0,) and one(db,"SELECT state FROM physical_stage WHERE stage_id='stage-a'")==('active',))
        m1=publish(db,'a',h1,b'',0);check('first receipt sealed',one(db,'SELECT count(*) FROM ingest_receipt_seal')==(1,));check('stage consumed',one(db,"SELECT state FROM physical_stage WHERE stage_id='stage-a'")==('consumed',))
        db.execute("INSERT INTO physical_snapshot VALUES('snap','scope',?,'sh',1,0)",(NOW,));db.execute("INSERT INTO physical_snapshot_member SELECT 'snap',dataset_id,generation,id,descriptor_hash,logical_digest FROM manifest WHERE id=?",(m1,));db.execute("UPDATE physical_snapshot SET sealed=1 WHERE id='snap'");db.execute("INSERT INTO physical_snapshot_lease VALUES('pin','snap','owner','scope',?,?,'active')",(NOW,END));db.execute("INSERT INTO physical_read_guard VALUES('guard','pin','boot','active')")
        reject(db,'stale CAS',lambda:publish(db,'b',h2,b'',0));m2=publish(db,'b',h2,b'',1);check('old snapshot preserved',one(db,"SELECT manifest_id FROM physical_snapshot_member WHERE snapshot_id='snap'")== (m1,) and one(db,"SELECT active_manifest_id FROM dataset WHERE id='d'")==(m2,))
        db.execute("UPDATE manifest_storage_state SET state='retired',generation=3 WHERE manifest_id=?",(m1,));db.execute("UPDATE physical_snapshot_lease SET state='expired' WHERE pin_id='pin'")
        reject(db,'active read guard prevents GC',lambda:db.execute("UPDATE physical_file SET state='deleting' WHERE hash=?",(h1,)))
        db.execute("INSERT INTO physical_retention_hold VALUES('hold',?,'backup','owner',?,'active')",(h1,NOW));db.execute("UPDATE physical_read_guard SET state='released' WHERE guard_id='guard'");reject(db,'backup hold prevents GC',lambda:db.execute("UPDATE physical_file SET state='deleting' WHERE hash=?",(h1,)))
        db.execute("UPDATE physical_retention_hold SET state='released' WHERE hold_id='hold'");db.execute("UPDATE physical_file SET state='deleting' WHERE hash=?",(h1,));(root/h1).unlink();fd=os.open(root,os.O_DIRECTORY);os.fsync(fd);os.close(fd);db.execute("UPDATE physical_file SET state='deleted' WHERE hash=?",(h1,));check('durable local unlink',not (root/h1).exists() and one(db,'SELECT state FROM physical_file WHERE hash=?',(h1,))==('deleted',))
        reject(db,'current file protected',lambda:db.execute("UPDATE physical_file SET state='deleting' WHERE hash=?",(h2,)))
        (root/h2).write_bytes(b'corrupt');check('corruption detected',sha((root/h2).read_bytes())!=h2)
        db.execute('BEGIN IMMEDIATE');db.execute("UPDATE physical_file SET state='quarantined' WHERE hash=?",(h2,));db.execute("UPDATE manifest_storage_state SET state='unavailable',generation=3 WHERE manifest_id=?",(m2,));event(db,'corruption');db.commit()
        check('corruption no pointer fallback',one(db,"SELECT active_manifest_id FROM dataset WHERE id='d'")==(m2,) and one(db,'SELECT state FROM manifest_storage_state WHERE manifest_id=?',(m2,))==('unavailable',))
        (root/h2).unlink();check('exact reinstall bytes',install(root,b'second synthetic file')==h2)
        db.execute('BEGIN IMMEDIATE');recovery(db,'repair-file',h2,None,'quarantined');db.execute("UPDATE physical_file SET state='verified' WHERE hash=?",(h2,));recovery(db,'repair-manifest',None,m2,'unavailable');db.execute("UPDATE manifest_storage_state SET state='available',generation=4 WHERE manifest_id=?",(m2,));db.commit()
        check('exact restore',one(db,'SELECT state FROM manifest_storage_state WHERE manifest_id=?',(m2,))==('available',) and one(db,"SELECT count(*) FROM physical_recovery WHERE state='issued'")== (0,))
        before=one(db,'SELECT epoch FROM physical_rights_epoch')[0];db.execute("UPDATE rights_state SET status='revoked',generation=2 WHERE source_id='s' AND dataset_key='k'");check('revocation epoch',one(db,'SELECT epoch FROM physical_rights_epoch')==(before+1,))
        check('integrity',one(db,'PRAGMA integrity_check')==('ok',));check('FK',not db.execute('PRAGMA foreign_key_check').fetchall());db.close()
    print(json.dumps({'sqlite':sqlite3.sqlite_version,'source_blobs':FILES,'migration_sha256':[sha(x.encode()) for x in ms],'fingerprints':fps,'checks':checks,'count':len(checks),'script_blob':blob(Path(__file__).read_bytes())},indent=2))
if __name__=='__main__':main()
