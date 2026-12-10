"""Exact six-migration design oracle; synthetic bytes and authority, not product code."""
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
'p1-physical-holds.sql':'0562ea37b4bd59670b2765ca852d0dce4de1fe07',
'p1-maintenance-publication.sql':'2ae3dda33c04659d5cc35e809097ce28cb5bad75'}
PREFIX=['05f461c95d91a35e043576b34fca1f4d8331f4465566b0c5d1bf50dae9e6335b','8dc69810dfd01f1f224dac3cfa24dde0277e656c25ea19e2a58c407a5f2d24ae','5cd22071dbdf3cfcac10cbb45fce181385c92e297b19fa0237f05abcee8a58a0','60cf163c3cf2de49ff1fd9a49bde96b3a94be078e8cb5812a291ec437b332f8c','b7b4bb951c5da7e8af726eb0bccce382867b6666e09a597ec3357af24d24b301']
HASHES=['c9b1764b9d9c0c81b3597773d23b10b5871382cdd70863ee35c2465086bf36e3','d112a61d4d95cc1fe79c31f3937072f56f9183350304319c2c940b114eef53bc','2987f1f074380374951649ee589c9bf5eab2d259a60cb84c34e42f5cd25da13f','ef3e4b27e299fee276543b41e31647c373ae95e774b548f47441ea91cf0271ec','2ed084bb034de3136adae9cfd405092b4f6900555bc66780077b47e9e9f21034']
T='2026-12-10T00:00:00.000000Z';NOW='2026-12-10T00:01:00.000000Z';END='2026-12-10T00:15:00.000000Z'
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def canon(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=True)
def digest(v):return sha(canon(v).encode())
def one(db,q,a=()):return db.execute(q,a).fetchone()
def load():
    s=[]
    for n,h in FILES.items():
        b=(P/n).read_bytes();assert blob(b)==h,n;s.append(b.decode())
    pre='PRAGMA foreign_keys = ON;\nBEGIN IMMEDIATE;\n';assert s[1].count(pre)==1 and s[1].endswith('COMMIT;\n');s[1]=s[1].replace(pre,'',1)[:-8]
    m=[s[0],''.join(s[1:5]),s[5],s[6],s[7]+s[8],s[9]];assert [sha(x.encode()) for x in m[:5]]==HASHES;return m
def fp(db):
    return sha(json.dumps(db.execute("SELECT type,name,tbl_name,sql FROM main.sqlite_schema WHERE name NOT IN ('sqlite_stat1','sqlite_stat4') ORDER BY type COLLATE BINARY,name COLLATE BINARY,tbl_name COLLATE BINARY").fetchall(),ensure_ascii=False,separators=(',',':')).encode())
def open_db(p):
    db=sqlite3.connect(p,isolation_level=None);db.execute('PRAGMA foreign_keys=ON');db.execute('PRAGMA journal_mode=WAL');db.execute('PRAGMA synchronous=FULL');return db
def apply(db,m,fail=None):
    db.execute('BEGIN IMMEDIATE')
    try:
        hist=db.execute('SELECT version,checksum FROM schema_migration ORDER BY version').fetchall() if one(db,"SELECT 1 FROM sqlite_schema WHERE name='schema_migration'") else []
        assert hist==[(i+1,sha(x.encode())) for i,x in enumerate(m[:len(hist)])]
        if hist and len(hist)<=5:assert fp(db)==PREFIX[len(hist)-1]
        for i in range(len(hist),len(m)):
            if i in (3,4):
                tables=('ingest_receipt','publication_group') if i==3 else ('manifest','snapshot_pin','ingest_receipt','publication_group')
                assert all(not one(db,'SELECT 1 FROM '+t+' LIMIT 1') for t in tables)
            buf=''
            for ch in m[i]:
                buf+=ch
                if ch==';' and sqlite3.complete_statement(buf):db.execute(buf);buf=''
            assert not buf.strip();db.execute('INSERT INTO schema_migration VALUES(?,?,?)',(i+1,sha(m[i].encode()),T))
            if i<5:assert fp(db)==PREFIX[i],i+1
            if fail==i+1:raise ValueError('INJECTED')
        assert not db.execute('PRAGMA foreign_key_check').fetchall();db.commit();return len(m)-len(hist)
    except BaseException:db.rollback();raise
ROWS=[{'revision_id':'a','source_id':'s','dataset_key':'k','rights_id':'right','value':'1.25'},{'revision_id':'b','source_id':'s','dataset_key':'k','rights_id':'right','value':'2.50'}]
def logical(rows):
    assert len({r['revision_id'] for r in rows})==len(rows)
    return sha(''.join(canon(r)+'\n' for r in sorted(rows,key=lambda r:r['revision_id'])).encode())
L=logical(ROWS)
def install(root,rows,pretty=False):
    b=json.dumps(rows,indent=2 if pretty else None,separators=None if pretty else (',',':')).encode();h=sha(b);tmp=root/(h+'.tmp');dst=root/h
    if not dst.exists():
        with tmp.open('xb') as f:f.write(b);f.flush();os.fsync(f.fileno())
        os.link(tmp,dst);tmp.unlink();fd=os.open(root,os.O_DIRECTORY);os.fsync(fd);os.close(fd)
    assert dst.read_bytes()==b;return h,len(b)
def register(db,h,n):db.execute("INSERT INTO physical_file VALUES(?,?,2,'schema',2026,12,?,?,'verified')",(h,n,T,END))
def manifest(db,mid,parent,g,h,ld=L):
    body={'id':mid,'parent':parent,'generation':g,'file':h,'logical_digest':ld};dh=digest(body)
    db.execute("INSERT INTO manifest VALUES(?,'d',?,?,?,?,?,?,'published')",(mid,parent,g-1 if parent else None,g,ld,dh,NOW))
    db.execute("INSERT INTO manifest_storage_state VALUES(?,'building',1)",(mid,));db.execute('INSERT INTO manifest_file VALUES(?,?)',(mid,h));db.execute("INSERT INTO physical_file_entitlement VALUES(?,?,'s','k','right')",(mid,h));db.execute('INSERT INTO physical_manifest_seal VALUES(?,?,?,1)',(mid,canon(body),dh));db.execute("UPDATE manifest_storage_state SET state='available',generation=2 WHERE manifest_id=?",(mid,))
def seed(db,root):
    db.execute("INSERT INTO source VALUES('s','root',NULL,'candidate')");db.execute("INSERT INTO source_version VALUES('s',1,'{}','h',?)",(T,));db.execute("UPDATE source SET active_version=1,status='approved' WHERE id='s'")
    db.execute("INSERT INTO rights_version VALUES('right','s','k',1,'https://test.invalid','h',?,?,'{}')",(T,END));db.execute("INSERT INTO rights_state VALUES('s','k','right','active',1)");db.execute("INSERT INTO dataset_binding VALUES('s',1,'k','right','h','h','{}','enabled')");db.execute("INSERT INTO source_dataset_state VALUES('s','k',1,'active',1)")
    db.execute("INSERT INTO dataset VALUES('d','observations','scope',NULL,0)");db.execute("INSERT INTO ingest_request VALUES('a','scope','request-a','s',1,'k',1,1,'running',NULL,1,?,'f-a',NULL)",(END,))
    h,n=install(root,ROWS);db.execute('BEGIN IMMEDIATE');register(db,h,n);db.execute("INSERT INTO physical_stage VALUES('stage-a','a',?,'f-a',?,'active')",(h,END));manifest(db,'m1',None,1,h);db.execute("UPDATE dataset SET active_manifest_id='m1',generation=1 WHERE id='d'")
    db.execute("INSERT INTO coverage_stream VALUES('stream','scope','s','k','selector','calendar','policy')");db.execute("INSERT INTO coverage_epoch VALUES('stream',1,0,1,1,1,?)",(T,));db.execute("INSERT INTO coverage_projection VALUES('stream',1,0,0,1)")
    body={'request':'a','manifest':'m1','checkpoint':{'stream_id':'stream','epoch':1,'generation':2,'watermark_tick':1}};bh=digest(body)
    db.execute("INSERT INTO outbox VALUES('e-a','d','m1','ingest.committed','1.0.0','receipt-a','e-a',?,NULL)",(NOW,));db.execute("INSERT INTO ingest_receipt VALUES('receipt-a','a','scope','request-a','committed','m1',NULL,'e-a',2,0,'[]',?,?)",(bh,NOW));db.execute("INSERT INTO coverage_proof VALUES('proof-a','stream',1,'receipt-a',0,1,'complete','evidence')");db.execute("UPDATE coverage_projection SET watermark_tick=1,generation=2 WHERE stream_id='stream'");db.execute("INSERT INTO ingest_receipt_seal VALUES('receipt-a',?,?)",(canon(body),bh));db.execute("UPDATE physical_stage SET state='consumed' WHERE stage_id='stage-a'");db.execute("UPDATE ingest_request SET state='committed',result_ref='receipt-a',lease_until=NULL,fence=NULL WHERE key='a'");db.commit()
    db.execute("INSERT INTO physical_snapshot VALUES('snap','scope',?,'snapshot-hash',1,0)",(NOW,));db.execute("INSERT INTO physical_snapshot_member SELECT 'snap',dataset_id,generation,id,descriptor_hash,logical_digest FROM manifest WHERE id='m1'");db.execute("UPDATE physical_snapshot SET sealed=1 WHERE id='snap'");db.execute("INSERT INTO physical_snapshot_lease VALUES('pin','snap','owner','scope',?,?,'active')",(NOW,END));return h
SOURCE_TABLES=('ingest_request','ingest_receipt','ingest_receipt_seal','coverage_stream','coverage_epoch','coverage_projection','coverage_proof','source','source_dataset_state')
def source_state(db):return [db.execute('SELECT * FROM '+t+' ORDER BY 1').fetchall() for t in SOURCE_TABLES]
def entitled(db,mid,now):
    e=db.execute("SELECT e.source_id,e.dataset_key,e.rights_id,r.status,r.rights_id,v.expires_at FROM physical_file_entitlement e LEFT JOIN rights_state r ON r.source_id=e.source_id AND r.dataset_key=e.dataset_key LEFT JOIN rights_version v ON v.id=r.rights_id WHERE e.manifest_id=?",(mid,)).fetchall()
    return bool(e) and all(x[3]=='active' and x[2]==x[4] and x[5]>now for x in e)
def available(db,mid):return one(db,'SELECT state FROM manifest_storage_state WHERE manifest_id=?',(mid,))==('available',)
def hold(db,j,h):db.execute("INSERT INTO physical_retention_hold VALUES(?,?,'retention',?,?,'active')",(j+'-'+h,h,j,NOW))
def plan(j,parent,g,scope='scope'):return {'scope_hash':scope,'request_key':j,'dataset_id':'d','expected_manifest_id':parent,'expected_generation':g,'logical_digest':L,'policy_snapshot_hash':'policy'}
def begin(db,j,p,h):
    db.execute('BEGIN IMMEDIATE')
    try:
        db.execute('INSERT INTO maintenance_publication VALUES(?,?,?,?,?,?,?,?,?,?,?,?,NULL,NULL,NULL,NULL)',(j,p['scope_hash'],p['request_key'],canon(p),digest(p),'d',p['expected_generation'],p['expected_manifest_id'],p['logical_digest'],'f-'+j,END,'running'));hold(db,j,h);db.commit()
    except BaseException:db.rollback();raise
def output(db,root,j,rows):
    h,n=install(root,rows,True);db.execute('BEGIN IMMEDIATE')
    try:
        if not one(db,'SELECT 1 FROM physical_file WHERE hash=?',(h,)):register(db,h,n)
        if not one(db,'SELECT 1 FROM physical_retention_hold WHERE hold_id=?',(j+'-'+h,)):hold(db,j,h)
        db.commit();return h
    except BaseException:db.rollback();raise
def verify_bytes(db,root,mid):
    rec=one(db,'SELECT descriptor_json,descriptor_hash FROM physical_manifest_seal WHERE manifest_id=?',(mid,));assert rec and digest(json.loads(rec[0]))==rec[1]
    rows=[]
    for h,n in db.execute('SELECT f.hash,f.byte_count FROM manifest_file m JOIN physical_file f ON f.hash=m.file_hash WHERE m.manifest_id=?',(mid,)):
        b=(root/h).read_bytes();assert sha(b)==h and len(b)==n;rows.extend(json.loads(b))
    assert rows and logical(rows)==one(db,'SELECT logical_digest FROM manifest WHERE id=?',(mid,))[0];return rows
def publish(db,root,j,h,fence,now=NOW,fail=False):
    db.execute('BEGIN IMMEDIATE')
    try:
        r=one(db,'SELECT state,fence,expires_at,expected_manifest_id,expected_generation,logical_digest FROM maintenance_publication WHERE id=?',(j,));assert r
        state,ef,expiry,parent,g,ld=r
        if state!='running' or fence!=ef or now>=expiry:raise ValueError('STALE')
        if not entitled(db,parent,now):raise ValueError('RIGHTS_DENIED')
        if not available(db,parent):raise ValueError('UNAVAILABLE')
        if one(db,"SELECT active_manifest_id,generation FROM dataset WHERE id='d'")!=(parent,g):raise ValueError('CONFLICT')
        old=verify_bytes(db,root,parent);b=(root/h).read_bytes();new=json.loads(b)
        if sha(b)!=h or logical(new)!=ld or sorted(map(canon,new))!=sorted(map(canon,old)):raise ValueError('INTEGRITY_FAILURE')
        mid='m-'+j;manifest(db,mid,parent,g+1,h,ld);assert db.execute("UPDATE dataset SET active_manifest_id=?,generation=? WHERE id='d' AND generation=? AND active_manifest_id=?",(mid,g+1,g,parent)).rowcount==1
        if fail:raise ValueError('INJECTED')
        ev='event-'+j;result={'job_id':j,'previous_manifest_id':parent,'result_manifest_id':mid,'logical_digest':ld,'event_id':ev}
        db.execute("INSERT INTO outbox VALUES(?,'d',?,'catalog.compacted','1.0.0',?,?,?,NULL)",(ev,mid,j,ev,NOW));db.execute("UPDATE maintenance_publication SET state='committed',result_manifest_id=?,result_json=?,result_hash=?,event_id=? WHERE id=?",(mid,canon(result),digest(result),ev,j));db.execute("UPDATE physical_retention_hold SET state='released' WHERE owner_id=? AND kind='retention' AND state='active'",(j,));db.commit();return result
    except BaseException:db.rollback();raise
def replay(db,root,j,p,scope='scope'):
    if scope!=p['scope_hash']:return 'FORBIDDEN',None
    db.execute('BEGIN')
    try:
        r=one(db,'SELECT scope_hash,request_json,request_hash,state,expected_manifest_id,result_manifest_id,result_json,result_hash,event_id FROM maintenance_publication WHERE id=? AND scope_hash=?',(j,scope))
        if not r:return 'NOT_FOUND',None
        if any(not entitled(db,mid,NOW) for mid in (r[4],r[5]) if mid):return 'RIGHTS_DENIED',None
        if any(not available(db,mid) for mid in (r[4],r[5]) if mid):return 'UNAVAILABLE',None
        if digest(p)!=r[2]:return 'CONFLICT',None
        if r[3]!='committed':return r[3].upper(),None
        try:
            body=json.loads(r[6]);assert canon(p)==r[1] and digest(json.loads(r[1]))==r[2] and digest(body)==r[7]
            assert body['job_id']==j and body['previous_manifest_id']==r[4] and body['result_manifest_id']==r[5] and body['event_id']==r[8]
            assert one(db,'SELECT event_type,entity_id,revision_id,payload_ref FROM outbox WHERE event_id=?',(r[8],))==('catalog.compacted','d',r[5],j)
            assert logical(verify_bytes(db,root,r[4]))==logical(verify_bytes(db,root,r[5]))==body['logical_digest']
        except (AssertionError,ValueError,OSError,KeyError,TypeError):return 'INTEGRITY_FAILURE',None
        return 'REPLAY',body
    finally:db.rollback()
def main():
    ms=load();checks=[]
    def check(n,v):assert v,n;checks.append(n)
    def reject(n,fn,want=None):
        try:fn()
        except (ValueError,sqlite3.IntegrityError) as e:check(n,want is None or str(e)==want)
        else:raise AssertionError(n)
    with tempfile.TemporaryDirectory() as td:
        root=Path(td);fresh=open_db(root/'fresh.sqlite');check('fresh six',apply(fresh,ms)==6);six=fp(fresh);check('53 tables',one(fresh,"SELECT count(*) FROM sqlite_schema WHERE type='table' AND name NOT LIKE 'sqlite_%'")== (53,));fresh.close()
        db=open_db(root/'upgrade.sqlite');check('five exact prefixes',apply(db,ms[:5])==5);h1=seed(db,root);base=source_state(db);reject('migration rollback',lambda:apply(db,ms,6),'INJECTED');check('prefix rollback',fp(db)==PREFIX[4] and one(db,'SELECT max(version) FROM schema_migration')==(5,) and source_state(db)==base)
        check('upgrade parity',apply(db,ms)==1 and fp(db)==six);check('no-op',apply(db,ms)==0 and fp(db)==six);check('source survives upgrade',source_state(db)==base)
        p=plan('job','m1',1);reject('wrong scope',lambda:begin(db,'wrong',plan('wrong','m1',1,'foreign'),h1));begin(db,'job',p,h1);check('running replay',replay(db,root,'job',p)==('RUNNING',None));begin(db,'stale',plan('stale','m1',1),h1)
        h2=output(db,root,'job',list(reversed(ROWS)));check('new physical same logical',h1!=h2 and logical(json.loads((root/h2).read_bytes()))==L)
        reject('output hold blocks GC',lambda:db.execute("UPDATE physical_file SET state='deleting' WHERE hash=?",(h2,)));reject('wrong fence',lambda:publish(db,root,'job',h2,'wrong'),'STALE');reject('expiry',lambda:publish(db,root,'job',h2,'f-job',END),'STALE')
        reject('after pointer failure',lambda:publish(db,root,'job',h2,'f-job',fail=True),'INJECTED');check('atomic rollback',one(db,"SELECT generation,active_manifest_id FROM dataset WHERE id='d'")== (1,'m1') and one(db,"SELECT count(*) FROM manifest")==(1,) and one(db,"SELECT count(*) FROM outbox")==(1,) and one(db,"SELECT state FROM maintenance_publication WHERE id='job'")==('running',) and one(db,"SELECT count(*) FROM physical_retention_hold WHERE owner_id='job' AND state='active'")== (2,) and source_state(db)==base)
        bad=output(db,root,'job',[dict(ROWS[0],value='9'),ROWS[1]]);reject('changed row',lambda:publish(db,root,'job',bad,'f-job'),'INTEGRITY_FAILURE')
        result=publish(db,root,'job',h2,'f-job');check('new current',one(db,"SELECT generation,active_manifest_id FROM dataset WHERE id='d'")== (2,'m-job'));check('sealed receipt',replay(db,root,'job',p)==('REPLAY',result));check('source invariant',source_state(db)==base);check('hold release',one(db,"SELECT count(*) FROM physical_retention_hold WHERE owner_id='job' AND state='active'")== (0,));check('old snapshot',one(db,"SELECT manifest_id FROM physical_snapshot_member WHERE snapshot_id='snap'")==('m1',) and logical(verify_bytes(db,root,'m1'))==L)
        reject('stale parent',lambda:publish(db,root,'stale',h2,'f-stale'),'CONFLICT');reject('terminal immutable',lambda:db.execute("UPDATE maintenance_publication SET state='aborted' WHERE id='job'"));reject('history immutable',lambda:db.execute("DELETE FROM maintenance_publication WHERE id='job'"));check('different digest',replay(db,root,'job',{**p,'policy_snapshot_hash':'changed'})==('CONFLICT',None));check('foreign replay',replay(db,root,'job',p,'foreign')==('FORBIDDEN',None))
        db.execute('BEGIN IMMEDIATE');db.execute("UPDATE maintenance_publication SET state='aborted' WHERE id='stale'");db.execute("UPDATE physical_retention_hold SET state='released' WHERE owner_id='stale'");db.commit()
        p2=plan('next','m-job',2);begin(db,'next',p2,h2);h3=output(db,root,'next',ROWS);publish(db,root,'next',h3,'f-next');check('original replay not latest',replay(db,root,'job',p)==('REPLAY',result) and one(db,"SELECT generation FROM dataset WHERE id='d'")== (3,));check('no duplicate event',one(db,"SELECT count(*) FROM outbox WHERE event_type='catalog.compacted'")== (2,));check('source invariant later',source_state(db)==base)
        retire=lambda:db.execute("UPDATE manifest_storage_state SET state='retired',generation=3 WHERE manifest_id='m1'")
        reject('active pin blocks retirement',retire,'pinned manifest cannot retire');reject('old pin blocks GC',lambda:db.execute("UPDATE physical_file SET state='deleting' WHERE hash=?",(h1,)));check('old bytes retained',(root/h1).exists())
        db.execute("INSERT INTO physical_read_guard VALUES('guard','pin','boot','active')");db.execute("UPDATE physical_snapshot_lease SET state='expired' WHERE pin_id='pin'");reject('guard blocks retirement after expiry',retire,'pinned manifest cannot retire')
        db.execute("UPDATE physical_read_guard SET state='released' WHERE guard_id='guard'");retire();check('retired replay unavailable',replay(db,root,'job',p)==('UNAVAILABLE',None))
        db.execute("UPDATE rights_state SET status='revoked',generation=2 WHERE source_id='s' AND dataset_key='k'");check('revocation denies replay',replay(db,root,'next',p2)==('RIGHTS_DENIED',None));check('rights before conflict',replay(db,root,'next',{**p2,'policy_snapshot_hash':'changed'})==('RIGHTS_DENIED',None));check('rights before retired status',replay(db,root,'job',p)==('RIGHTS_DENIED',None));check('FK integrity',one(db,'PRAGMA integrity_check')==('ok',) and not db.execute('PRAGMA foreign_key_check').fetchall());db.close()
    print(json.dumps({'sqlite':sqlite3.sqlite_version,'passed':len(checks),'checks':checks,'migration6_sha256':sha(ms[5].encode()),'fingerprint6':six,'script_blob':blob(Path(__file__).read_bytes())},indent=2))
if __name__=='__main__':main()
