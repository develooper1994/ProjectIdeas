"""Design-only SQLite oracle, symbolic authority and ASCII canonical fixtures."""
from migration_fingerprint_reference import load,apply,open_db,T,blob,sha,fingerprint
from group_publication_reference import seed,request,event,guard,one,NOW
from pathlib import Path
import json, sqlite3, tempfile, uuid
P=Path(__file__).parent
NS=uuid.UUID('9afce3f2-7322-5ef1-8509-7d4d5933af70')
def canon(v):return json.dumps(v,ensure_ascii=True,sort_keys=True,separators=(',',':'))
def digest(v):return sha(canon(v).encode())
def identity(scope,key):return str(uuid.uuid5(NS,canon(['group-publication-v1',scope,key])))
def descriptor(members=('a','b')):
    return {'schema_version':'1.0.0','scope_hash':'scope','request_key':'group-1','policy_snapshot_hash':'policy','members':[{'dataset_id':d,'request_key':d,'request_hash':'hash-'+d,'expected_generation':0,'expected_parent_id':None,'manifest_id':'m-'+d,'manifest_hash':'desc-'+d,'logical_digest':'logical-'+d} for d in sorted(members)]}
def create(db,desc,fail=False):
    gid=identity(desc['scope_hash'],desc['request_key']);h=digest(desc);rows=[]
    db.execute('BEGIN IMMEDIATE')
    try:
        event(db,gid);db.execute('INSERT INTO publication_group VALUES(?,?,?,?,?,?)',(gid,'scope',h,gid,len(desc['members']),NOW))
        for a in desc['members']:
            d=a['dataset_id'];r='receipt-'+d;m=a['manifest_id'];e='e-'+d
            assert guard(db,d,'f-'+d,NOW)=='OK'
            db.execute("INSERT INTO manifest VALUES(?,?,NULL,NULL,1,?,?,?,'published')",(m,d,a['logical_digest'],a['manifest_hash'],NOW))
            db.execute('UPDATE dataset SET active_manifest_id=?,generation=1 WHERE id=? AND generation=0',(m,d))
            proof={'id':'proof-'+d,'stream_id':d,'epoch':1,'lo_tick':0,'hi_tick':1,'coverage':'complete','profile_hash':'synthetic','expected_keys_hash':'expected','verified_keys_hash':'expected','evidence_refs':['synthetic']}
            checkpoint={'stream_id':d,'epoch':1,'generation':2,'watermark_tick':1}
            body={'schema_version':'1.0.0','receipt_id':r,'request_key':d,'request_hash':a['request_hash'],'scope_hash':'scope','group_id':gid,'event_id':e,'manifest_id':m,'status':'committed','accepted_count':1,'rejected_count':0,'diagnostics':[],'source_watermark':digest(checkpoint),'checkpoints':[checkpoint],'proofs':[proof],'committed_at':NOW}
            bh=digest(body);event(db,e)
            db.execute('INSERT INTO ingest_receipt VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)',(r,d,'scope',a['request_hash'],'committed',m,gid,e,1,0,'[]',bh,NOW))
            db.execute('INSERT INTO coverage_proof VALUES(?,?,?,?,?,?,?,?)',(proof['id'],d,1,r,0,1,'complete',digest(proof)))
            db.execute('UPDATE coverage_projection SET watermark_tick=1,generation=2 WHERE stream_id=?',(d,))
            db.execute('INSERT INTO ingest_receipt_seal VALUES(?,?,?)',(r,canon(body),bh));rows.append({'receipt_id':r,'receipt_hash':bh,'manifest_id':m,'dataset_id':d})
        result={'schema_version':'1.0.0','group_id':gid,'request_hash':h,'event_id':gid,'committed_at':NOW,'members':rows}
        db.execute('INSERT INTO publication_group_seal VALUES(?,?,?,?,?)',(gid,canon(desc),h,canon(result),digest(result)))
        for a in desc['members']:
            d=a['dataset_id'];db.execute("UPDATE ingest_request SET state='committed',result_ref=?,lease_until=NULL,fence=NULL WHERE key=?",('receipt-'+d,d))
        if fail:raise ValueError('INJECTED')
        db.commit();return gid
    except BaseException:db.rollback();raise
def replay(db,desc,scope='scope'):
    # Stable read snapshot; production must also coordinate rights revocation and output fence.
    if scope!=desc['scope_hash']:return 'FORBIDDEN',None
    gid=identity(scope,desc['request_key']);db.execute('BEGIN')
    try:
        row=one(db,'SELECT g.request_hash,g.member_count,s.request_json,s.request_hash,s.result_json,s.result_hash FROM publication_group g LEFT JOIN publication_group_seal s ON s.group_id=g.id WHERE g.id=? AND g.scope_hash=?',(gid,scope))
        if not row:return 'NOT_FOUND',None
        if not row[2]:return 'INTEGRITY_FAILURE',None
        # Check every member's current rights before exposing any result or detailed diagnostics.
        members=db.execute('SELECT r.request_key,r.id,r.receipt_hash,r.manifest_id,m.dataset_id,m.generation,m.parent_id,m.descriptor_hash,m.logical_digest,s.body_json,s.body_hash FROM ingest_receipt r JOIN manifest m ON m.id=r.manifest_id LEFT JOIN ingest_receipt_seal s ON s.receipt_id=r.id WHERE r.group_id=? ORDER BY m.dataset_id',(gid,)).fetchall()
        if len(members)!=row[1]:return 'INTEGRITY_FAILURE',None
        for k,*_ in members:
            if guard(db,k,'unused',NOW)!='REPLAY':return 'RIGHTS_DENIED',None
        if digest(desc)!=row[0]:return 'CONFLICT',None
        if sha(row[2].encode())!=row[3] or row[0]!=row[3] or row[2]!=canon(desc) or sha(row[4].encode())!=row[5]:return 'INTEGRITY_FAILURE',None
        result=json.loads(row[4]);expected=[]
        if len(desc['members'])!=len(members):return 'INTEGRITY_FAILURE',None
        for a,member in zip(desc['members'],members):
            k,r,bh,m,d,gen,parent,dh,ld,body,seal=member
            if (k,m,d,gen,parent,dh,ld)!=(a['request_key'],a['manifest_id'],a['dataset_id'],a['expected_generation']+1,a['expected_parent_id'],a['manifest_hash'],a['logical_digest']):return 'INTEGRITY_FAILURE',None
            if not body or bh!=seal or sha(body.encode())!=bh:return 'INTEGRITY_FAILURE',None
            saved=json.loads(body)
            if (saved['receipt_id'],saved['group_id'],saved['manifest_id'],saved['request_hash'])!=(r,gid,m,a['request_hash']):return 'INTEGRITY_FAILURE',None
            proof_rows=db.execute('SELECT id,evidence_hash FROM coverage_proof WHERE receipt_id=? ORDER BY id',(r,)).fetchall()
            if proof_rows!=[(p['id'],digest(p)) for p in saved['proofs']]:return 'INTEGRITY_FAILURE',None
            expected.append({'receipt_id':r,'receipt_hash':bh,'manifest_id':m,'dataset_id':d})
        if result['members']!=expected or result['request_hash']!=row[0] or result['group_id']!=gid:return 'INTEGRITY_FAILURE',None
        return 'REPLAY',{**result,'replayed':True}
    finally:db.rollback()
def main():
    checks=[]
    def check(k,v):assert v,k;checks.append(k)
    def reject(k,db,q,args=()):
        try:db.execute(q,args)
        except sqlite3.IntegrityError:checks.append(k)
        else:raise AssertionError(k)
    def counts(db):return tuple(one(db,'SELECT count(*) FROM '+t)[0] for t in ('publication_group','publication_group_seal','ingest_receipt','ingest_receipt_seal','coverage_proof','manifest','outbox'))
    with tempfile.TemporaryDirectory() as td:
        m=load()+[(P/'p1-publication-seals.sql').read_text()];db=open_db(Path(td)/'seals.sqlite');apply(db,m);seed(db);desc=descriptor()
        check('39-tables',one(db,"SELECT count(*) FROM sqlite_schema WHERE type='table' AND name NOT LIKE 'sqlite_%'")== (39,))
        check('stable-order',digest(descriptor(('b','a')))==digest(desc))
        try:create(db,desc,True)
        except ValueError as e:check('injected',str(e)=='INJECTED')
        else:raise AssertionError('injected')
        check('rollback',counts(db)==(0,0,0,0,0,0,0))
        gid=create(db,desc);check('commit',counts(db)==(1,1,2,2,2,2,3))
        check('replay',replay(db,desc)[0]=='REPLAY');check('no-side-effects',counts(db)==(1,1,2,2,2,2,3))
        check('wrong-scope',replay(db,desc,'foreign')==('FORBIDDEN',None))
        check('changed-policy',replay(db,{**desc,'policy_snapshot_hash':'changed'})==('CONFLICT',None))
        check('changed-member',replay(db,{**desc,'members':[dict(desc['members'][0],manifest_hash='changed'),desc['members'][1]]})==('CONFLICT',None))
        check('stable-result',replay(db,desc)[1]=={**json.loads(one(db,'SELECT result_json FROM publication_group_seal WHERE group_id=?',(gid,))[0]),'replayed':True})
        reject('immutable-receipt',db,"UPDATE ingest_receipt_seal SET body_json='{}'")
        reject('immutable-group',db,"DELETE FROM publication_group_seal")
        reject('late-proof',db,"INSERT INTO coverage_proof VALUES('new','a',1,'receipt-a',1,2,'complete','h')")
        # Advance current pointer with unrelated later observation; replay remains original.
        db.execute("INSERT INTO manifest VALUES('new-m','a','m-a',1,2,'new-logical','new-desc',?,'published')",(NOW,));db.execute("UPDATE dataset SET generation=2,active_manifest_id='new-m' WHERE id='a'")
        check('no-latest-substitution',replay(db,desc)[1]['members'][0]['manifest_id']=='m-a')
        db.execute("UPDATE rights_state SET status='revoked',generation=2 WHERE dataset_key='b'")
        check('one-revoked-denies-all',replay(db,desc)==('RIGHTS_DENIED',None))
        check('revoked-before-conflict',replay(db,{**desc,'policy_snapshot_hash':'changed'})==('RIGHTS_DENIED',None))
        db.execute("UPDATE rights_state SET status='active',generation=3 WHERE dataset_key='b'")
        # Test corruption by deliberately removing the defensive trigger in this disposable DB.
        db.execute('DROP TRIGGER receipt_seal_no_update');db.execute("UPDATE ingest_receipt_seal SET body_json='{}' WHERE receipt_id='receipt-b'")
        check('one-corrupt-denies-all',replay(db,desc)==('INTEGRITY_FAILURE',None));check('no-republish',counts(db)==(1,1,2,2,2,3,3))
        check('sqlite-integrity',one(db,'PRAGMA integrity_check')==('ok',) and not db.execute('PRAGMA foreign_key_check').fetchall());db.close()
        db=open_db(Path(td)/'negative.sqlite');apply(db,m);seed(db)
        event(db,'x');db.execute("INSERT INTO ingest_receipt VALUES('rx','a','scope','hash-a','empty',NULL,NULL,'x',0,0,'[{}]',?,?)",('a'*64,NOW))
        reject('missing-seal',db,"UPDATE ingest_request SET state='committed',result_ref='rx',lease_until=NULL,fence=NULL WHERE key='a'")
        reject('wrong-seal-hash',db,"INSERT INTO ingest_receipt_seal VALUES('rx','{}',?)",('b'*64,))
        event(db,'g');db.execute("INSERT INTO publication_group VALUES('g','scope',?,'g',2,?)",('a'*64,NOW))
        reject('incomplete-group',db,"INSERT INTO publication_group_seal VALUES('g','{}',?,'{}',?)",('a'*64,'b'*64))
        reject('direct-terminal',db,"INSERT INTO ingest_request VALUES('bad','scope','hash','s',1,'a',1,1,'committed','rx',1,NULL,NULL,NULL)")
        check('negative-integrity',one(db,'PRAGMA integrity_check')==('ok',) and not db.execute('PRAGMA foreign_key_check').fetchall());print('migration4',sha(m[3].encode()),'fingerprint',fingerprint(db));db.close()
    print(sqlite3.sqlite_version,len(checks),checks);print('SQL blob',blob((P/'p1-publication-seals.sql').read_bytes()),'script blob',blob(Path(__file__).read_bytes()))
if __name__=='__main__':main()
