"""Synthetic exact-schema transaction oracle; no production adapter or real sources."""
from migration_fingerprint_reference import load,apply,open_db,T,blob
from pathlib import Path
import tempfile,sqlite3,json
NOW='2026-12-09T00:00:10.000000Z'; END='2026-12-09T00:00:30.000000Z'
def one(db,q,args=()):return db.execute(q,args).fetchone()
def seed(db):
    db.execute('BEGIN IMMEDIATE')
    db.execute("INSERT INTO source VALUES('s','root',NULL,'candidate')")
    db.execute("INSERT INTO source_version VALUES('s',1,'{}','h',?)",(T,))
    db.execute("UPDATE source SET active_version=1,status='approved' WHERE id='s'")
    for k in ('a','b'):
        db.execute("INSERT INTO rights_version VALUES(?, 's',?,1,'https://test.invalid','h',?,?,'{}')",('r'+k,k,T,END))
        db.execute("INSERT INTO rights_state VALUES('s',?,?,'active',1)",(k,'r'+k))
        db.execute("INSERT INTO dataset_binding VALUES('s',1,?,?,'h','h','{}','enabled')",(k,'r'+k))
        db.execute("INSERT INTO source_dataset_state VALUES('s',?,1,'active',1)",(k,))
        db.execute("INSERT INTO dataset VALUES(?,'observations','scope',NULL,0)",(k,))
        db.execute("INSERT INTO coverage_stream VALUES(?,'scope','s',?,'selector','calendar','policy')",(k,k))
        db.execute('INSERT INTO coverage_epoch VALUES(?,1,0,1,1,1,?)',(k,T))
        db.execute('INSERT INTO coverage_projection VALUES(?,1,0,0,1)',(k,))
        request(db,k,k)
    db.commit()
def request(db,k,d):
    db.execute("INSERT INTO ingest_request VALUES(?, 'scope',?,'s',1,?,1,1,'running',NULL,1,?,?,NULL)",(k,'hash-'+k,d,END,'f-'+k))
def event(db,e):db.execute("INSERT INTO outbox VALUES(?,?,?,'publication','1.0.0',?,?,?,NULL)",(e,e,e,e,e,NOW))
def guard(db,k,fence,now,scope='scope',request_hash=None):
    q=one(db,"SELECT q.scope_hash,q.request_hash,q.state,q.result_ref,q.fence,q.lease_until,q.source_version,q.rights_generation,q.activation_generation,s.active_version,s.status,x.status,x.generation,y.status,y.generation,v.expires_at,b.rights_id,x.rights_id,b.intent,y.source_version FROM ingest_request q JOIN source s ON s.id=q.source_id JOIN rights_state x ON x.source_id=q.source_id AND x.dataset_key=q.dataset_key JOIN rights_version v ON v.id=x.rights_id JOIN source_dataset_state y ON y.source_id=q.source_id AND y.dataset_key=q.dataset_key JOIN dataset_binding b ON b.source_id=q.source_id AND b.source_version=q.source_version AND b.dataset_key=q.dataset_key WHERE q.key=?",(k,))
    if not q or q[0]!=scope:return 'FORBIDDEN'
    if q[1]!=(request_hash or 'hash-'+k):return 'CONFLICT'
    if q[11]!='active' or now>=q[15] or q[16]!=q[17]:return 'RIGHTS_DENIED'
    if q[2] in ('committed','quarantined'):
        return 'REPLAY' if one(db,'SELECT id FROM ingest_receipt WHERE id=? AND request_key=?',(q[3],k)) else 'INTEGRITY_FAILURE'
    if q[2]!='running' or q[4]!=fence or now>=q[5] or q[6]!=q[9] or q[7]!=q[12] or q[8]!=q[14] or q[10]!='approved' or q[13]!='active' or q[18]!='enabled' or q[19]!=q[6]:return 'STALE'
    return 'OK'
def watermark(db,d,epoch):
    o=one(db,'SELECT origin_tick FROM coverage_epoch WHERE stream_id=? AND epoch=?',(d,epoch))[0]
    for lo,hi in db.execute("SELECT lo_tick,hi_tick FROM coverage_proof WHERE stream_id=? AND epoch=? AND coverage='complete' ORDER BY lo_tick,hi_tick",(d,epoch)):
        if lo>o:break
        o=max(o,hi)
    return o
def publish(db,members,expected,statuses=None,epoch=1,fail=False):
    # Staging bytes/rights operation predicates assumed prevalidated, not tested here.
    db.execute('BEGIN IMMEDIATE')
    try:
        for k,d in members:
            v=guard(db,k,'f-'+k,NOW)
            if v!='OK':db.rollback();return v
        if len({d for _,d in members})!=len(members):raise ValueError('DUPLICATE')
        group='g-'+members[0][0] if len(members)>1 else None
        if group:
            event(db,group);db.execute('INSERT INTO publication_group VALUES(?,?,?,?,?,?)',(group,'scope','ghash',group,len(members),NOW))
        for k,d in members:
            st=(statuses or {}).get(k,'committed');m=None
            if st in ('committed','partial'):
                current=one(db,'SELECT generation,active_manifest_id FROM dataset WHERE id=?',(d,))
                if current[0]!=expected[d]:raise ValueError('CAS')
                m='m-'+k;db.execute("INSERT INTO manifest VALUES(?,?,?,?,?,'logical','desc',?,'published')",(m,d,current[1],current[0] or None,current[0]+1,NOW))
                if db.execute('UPDATE dataset SET generation=?,active_manifest_id=? WHERE id=? AND generation=?',(current[0]+1,m,d,expected[d])).rowcount!=1:raise ValueError('CAS')
            e='e-'+k;event(db,e);rid='receipt-'+k;diag=[] if st=='committed' else [{'code':'SYNTHETIC'}]
            db.execute('INSERT INTO ingest_receipt VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)',(rid,k,'scope','hash-'+k,st,m,group,e,int(m is not None),int(st=='quarantined'),json.dumps(diag),'receipt-hash',NOW))
            if st!='quarantined':
                if one(db,'SELECT epoch FROM coverage_projection WHERE stream_id=?',(d,))!=(epoch,):raise ValueError('STALE_EPOCH')
                db.execute('INSERT INTO coverage_proof VALUES(?,?,?,?,?,?,?,?)',('proof-'+k,d,epoch,rid,0,1,'partial' if st=='partial' else 'complete','evidence'))
                db.execute('UPDATE coverage_projection SET watermark_tick=?,generation=generation+1 WHERE stream_id=?',(watermark(db,d,epoch),d))
            if db.execute("UPDATE ingest_request SET state=?,result_ref=?,lease_until=NULL,fence=NULL WHERE key=? AND state='running' AND fence=? AND lease_until>?",('quarantined' if st=='quarantined' else 'committed',rid,k,'f-'+k,NOW)).rowcount!=1:raise ValueError('STALE')
        if group and one(db,'SELECT count(*) FROM ingest_receipt WHERE group_id=?',(group,))!=(len(members),):raise ValueError('GROUP_COUNT')
        if fail:raise ValueError('INJECTED')
        db.commit();return 'OK'
    except BaseException:db.rollback();raise
def main():
    checks=[]
    def check(k,v):assert v,k;checks.append(k)
    def rejection(k,fn,want):
        try:fn()
        except ValueError as e:check(k,str(e)==want)
        else:raise AssertionError(k)
    def counts(db):return tuple(one(db,'SELECT count(*) FROM '+t)[0] for t in ('manifest','ingest_receipt','publication_group','coverage_proof','outbox'))
    with tempfile.TemporaryDirectory() as td:
        db=open_db(Path(td)/'g.sqlite');apply(db,load());seed(db)
        check('wrong-scope',guard(db,'a','f-a',NOW,'other')=='FORBIDDEN');check('hash-mismatch',guard(db,'a','f-a',NOW,request_hash='other')=='CONFLICT');check('wrong-fence',guard(db,'a','wrong',NOW)=='STALE')
        check('expiry',guard(db,'a','f-a',END)=='RIGHTS_DENIED')
        rejection('stale-second-member',lambda:publish(db,[('a','a'),('b','b')],{'a':0,'b':1}),'CAS')
        check('group-rollback-counts',counts(db)==(0,0,0,0,0));check('group-rollback-pointers',db.execute('SELECT generation,active_manifest_id FROM dataset ORDER BY id').fetchall()==[(0,None),(0,None)])
        check('group-rollback-coverage',db.execute('SELECT watermark_tick FROM coverage_projection ORDER BY stream_id').fetchall()==[(0,),(0,)])
        rejection('inject-before-commit',lambda:publish(db,[('a','a'),('b','b')],{'a':0,'b':0},fail=True),'INJECTED');check('inject-rollback',counts(db)==(0,0,0,0,0))
        check('group-commit',publish(db,[('a','a'),('b','b')],{'a':0,'b':0})=='OK');check('group-counts',counts(db)==(2,2,1,2,3));check('group-pointers',db.execute('SELECT generation FROM dataset ORDER BY id').fetchall()==[(1,),(1,)])
        check('group-coverage',db.execute('SELECT watermark_tick FROM coverage_projection ORDER BY stream_id').fetchall()==[(1,),(1,)])
        check('replay',guard(db,'a','irrelevant',NOW)=='REPLAY' and counts(db)==(2,2,1,2,3))
        db.execute("UPDATE rights_state SET status='revoked',generation=2 WHERE dataset_key='a'");check('revoked-replay',guard(db,'a','irrelevant',NOW)=='RIGHTS_DENIED')
        request(db,'empty','b');check('empty',publish(db,[('empty','b')],{}, {'empty':'empty'})=='OK');check('empty-no-manifest',counts(db)==(2,3,1,3,4) and one(db,"SELECT generation FROM dataset WHERE id='b'")== (1,))
        request(db,'quar','b');check('quarantine',publish(db,[('quar','b')],{}, {'quar':'quarantined'})=='OK');check('quarantine-no-coverage',counts(db)==(2,4,1,3,5))
        request(db,'partial','b');check('partial',publish(db,[('partial','b')],{'b':1},{'partial':'partial'})=='OK');check('partial-no-advance',one(db,"SELECT watermark_tick FROM coverage_projection WHERE stream_id='b'")== (1,))
        request(db,'stale','b');rejection('stale-epoch',lambda:publish(db,[('stale','b')],{'b':2},epoch=2),'STALE_EPOCH');check('epoch-rollback',one(db,"SELECT generation FROM dataset WHERE id='b'")== (2,) and counts(db)==(3,5,1,4,6))
        check('integrity',one(db,'PRAGMA integrity_check')==('ok',) and not db.execute('PRAGMA foreign_key_check').fetchall());db.close()
    print(sqlite3.sqlite_version,len(checks),checks,blob(Path(__file__).read_bytes()))
if __name__=='__main__':main()
