"""Design-only exact-schema SQLite reference; synthetic data, no product code."""
import hashlib, json, sqlite3, tempfile
from pathlib import Path
P=Path(__file__).parent
M=9007199254740991
D=('calls','bytes','runtime_ms','cost_minor','tokens')
T=lambda n:f'2026-01-01T00:00:{n:02d}.000000Z'
FILES={
'p1-metadata-schema.sql':'f24b5c1105900475f3ce0114d4c9d7b196b0cffb',
'p0-budget-schema.sql':'a3e51dd9727a49601d5686fe87eec3759ad1b1fb',
'p0-budget-guards.sql':'415e9269e827e25d98d4f2ef5764e978939c0a4c',
'p0-budget-accounting-guards.sql':'0e5e683d183c55cb41f517c46c9746f64b39e3f2',
'budget-exceptional-guards.sql':'0cdf8c15321ee6e39103d8b5bb8c1f0c2433bf4f'}
def canon(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=True)
def hashstr(v):return hashlib.sha256(v.encode()).hexdigest()
def blob(v):return hashlib.sha1(b'blob '+str(len(v)).encode()+b'\0'+v).hexdigest()
def one(db,q,args=()):return db.execute(q,args).fetchone()
def vec(n):return {d:n if d=='calls' else 0 for d in D}
def init(db):
    scripts=[]
    for name,h in FILES.items():
        raw=(P/name).read_bytes();assert blob(raw)==h,name
        sql=raw.decode()
        if name=='p0-budget-schema.sql':
            sql=sql.replace('PRAGMA foreign_keys = ON;\nBEGIN IMMEDIATE;\n','',1)
            assert sql.endswith('COMMIT;\n');sql=sql[:-8]
        scripts.append(sql)
    db.execute('PRAGMA foreign_keys=ON');db.execute('PRAGMA journal_mode=WAL');db.execute('PRAGMA synchronous=FULL')
    db.execute('BEGIN IMMEDIATE')
    try:
        for i,s in enumerate((scripts[0],''.join(scripts[1:])),1):
            buf=''
            for ch in s:
                buf+=ch
                if ch==';' and sqlite3.complete_statement(buf):db.execute(buf);buf=''
            assert not buf.strip()
            db.execute('INSERT INTO schema_migration VALUES(?,?,?)',(i,hashstr(s),T(0)))
        assert not db.execute('PRAGMA foreign_key_check').fetchall();db.commit()
    except BaseException:db.rollback();raise
    return [hashstr(scripts[0]),hashstr(''.join(scripts[1:]))]
def grant(db,g,cap,depth=0,edge=None):
    db.execute('INSERT INTO auth_principal VALUES(?,?,?,?,?,?)',(g+'p','collector','t',None,'active',T(0)))
    db.execute('INSERT INTO auth_grant VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',(g,g+'p',None,'t',None,'internal','collect','source','s','policy',T(0),T(59),None,edge,depth,'active','USD'))
    db.execute('INSERT INTO budget_grant_clock VALUES(?,?)',(g,T(0)))
    db.execute("INSERT INTO budget_accounting_state VALUES(?,'valid',1,NULL,NULL)",(g,))
    for d,n in vec(cap).items():db.execute('INSERT INTO budget_grant_dim VALUES(?,?,?,?,?)',(g,d,n,0,0))
def reserve(db,g,r,n,kind='effect'):
    desc=canon({'grant':g,'request':r,'kind':kind,'amount':vec(n),'policy':'policy'})
    h=hashstr(desc)
    db.execute('INSERT INTO budget_reservation VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',(r,g,r,h,kind,'reserved',T(0),T(59),0,None,None,None))
    db.execute('INSERT INTO budget_operation_binding VALUES(?,?,?)',(r,h,desc))
    for d,v in vec(n).items():
        db.execute('INSERT INTO budget_reservation_dim VALUES(?,?,?,NULL)',(r,d,v))
        db.execute('UPDATE budget_grant_dim SET held=held+? WHERE grant_id=? AND dimension=?',(v,g,d))
def chain(db,g):
    rows=[];seen=set()
    while g is not None:
        assert g not in seen and len(rows)<=8,'bad chain';seen.add(g)
        row=one(db,'SELECT a.id,a.state,a.depth,a.parent_allocation_id,a.billing_currency,a.policy_hash,a.issued_at,a.expires_at,a.revoked_at,p.state,c.last_transition_at,s.status FROM auth_grant a JOIN auth_principal p ON p.id=a.principal_id JOIN budget_grant_clock c ON c.grant_id=a.id JOIN budget_accounting_state s ON s.grant_id=a.id WHERE a.id=?',(g,));assert row,'missing chain'
        edge=one(db,'SELECT grant_id,state,kind FROM budget_reservation WHERE id=?',(row[3],)) if row[3] else None
        assert (row[2]==0)==(edge is None),'depth'
        if edge:
            assert edge[2]=='allocation' and one(db,'SELECT depth,billing_currency,policy_hash FROM auth_grant WHERE id=?',(edge[0],))==(row[2]-1,row[4],row[5]),'edge'
            assert db.execute('SELECT dimension,cap FROM budget_grant_dim WHERE grant_id=? ORDER BY dimension',(g,)).fetchall()==db.execute('SELECT dimension,reserved FROM budget_reservation_dim WHERE reservation_id=? ORDER BY dimension',(row[3],)).fetchall(),'allocation'
        rows.append((row,edge));g=edge[0] if edge else None
    return rows
def live(db,g,now):
    return all(r[1]=='active' and r[8] is None and r[9]=='active' and r[11]=='valid' and r[6]<=now<r[7] and r[10]<=now and (not e or e[1]=='reserved') for r,e in chain(db,g))
def dispatch(db,g,r,now):
    if not live(db,g,now):return False
    db.execute('UPDATE budget_grant_clock SET last_transition_at=? WHERE grant_id=?',(now,g))
    return db.execute("UPDATE budget_reservation SET dispatch_started=1,dispatch_fence=? WHERE id=? AND grant_id=? AND state='reserved' AND dispatch_started=0 AND expires_at>?",('f-'+r,r,g,now)).rowcount==1
def terminal(db,g,r,n,state,basis):
    payload=canon(vec(n));h=hashstr(payload)
    for d,v in vec(n).items():
        reserved=one(db,'SELECT reserved FROM budget_reservation_dim WHERE reservation_id=? AND dimension=?',(r,d))[0]
        db.execute('UPDATE budget_reservation_dim SET actual=? WHERE reservation_id=? AND dimension=?',(v,r,d))
        db.execute('UPDATE budget_grant_dim SET held=held-?,charged=charged+? WHERE grant_id=? AND dimension=?',(reserved,v,g,d))
    db.execute('UPDATE budget_reservation SET state=?,usage_basis=?,terminal_hash=? WHERE id=?',(state,basis,h,r))
    db.execute('INSERT INTO budget_receipt VALUES(?,?,?,?,?,?)',('t-'+r,r,'terminal',h,payload,T(59)))
def seed(db,amounts,closed):
    cap=M if sum(amounts)>100 else 100
    db.execute('BEGIN IMMEDIATE')
    grant(db,'root',cap);reserve(db,'root','a1',cap,'allocation');grant(db,'parent',cap,1,'a1')
    reserve(db,'parent','a2',cap,'allocation');grant(db,'child',cap,2,'a2')
    for i,n in enumerate(amounts):reserve(db,'child',f'r{i}',n);assert dispatch(db,'child',f'r{i}',T(1))
    for i,n in enumerate(amounts):terminal(db,'child',f'r{i}',n,'expired','conservative_expiry')
    if closed:
        db.execute("UPDATE auth_grant SET state='closed' WHERE id='child'");terminal(db,'parent','a2',sum(amounts),'settled','aggregate_child')
        db.execute("UPDATE auth_grant SET state='closed' WHERE id='parent'");terminal(db,'root','a1',sum(amounts),'settled','aggregate_child')
    db.commit()
def exact(db,g,d):
    # Scan small synthetic history in Python integers; never SQLite SUM.
    a=db.execute('SELECT x.actual FROM budget_reservation_dim x JOIN budget_reservation r ON r.id=x.reservation_id WHERE r.grant_id=? AND r.state<>\'reserved\' AND x.dimension=?',(g,d)).fetchall()
    b=db.execute('SELECT x.excess FROM budget_late_dim x JOIN budget_receipt p ON p.id=x.receipt_id JOIN budget_reservation r ON r.id=p.reservation_id WHERE r.grant_id=? AND x.dimension=?',(g,d)).fetchall()
    c=db.execute('SELECT excess FROM budget_late_propagation WHERE ancestor_grant_id=? AND dimension=?',(g,d)).fetchall()
    return sum(x[0] for x in a+b+c)
def late(db,r,measured,fence,fail=False):
    db.execute('BEGIN IMMEDIATE')
    try:
        rr=one(db,'SELECT grant_id,state,dispatch_fence,usage_basis FROM budget_reservation WHERE id=?',(r,))
        if not rr or rr[1:]!=('expired',fence,'conservative_expiry'):db.rollback();return 'FORBIDDEN'
        g=rr[0];rows=chain(db,g);v=vec(measured);payload=canon({'reservation':r,'fence':fence,'usage':v});h=hashstr(payload);rid='l-'+r
        prior=one(db,"SELECT payload_hash FROM budget_receipt WHERE reservation_id=? AND receipt_kind='late_measured'",(r,))
        if prior:db.rollback();return 'REPLAY' if prior[0]==h else 'CONFLICT'
        db.execute('INSERT INTO budget_receipt VALUES(?,?,?,?,?,?)',(rid,r,'late_measured',h,payload,T(59)))
        delta={}
        for d,n in v.items():
            t=one(db,'SELECT actual FROM budget_reservation_dim WHERE reservation_id=? AND dimension=?',(r,d))[0]
            delta[d]=max(0,n-t);db.execute('INSERT INTO budget_late_dim VALUES(?,?,?,?)',(rid,d,n,delta[d]))
        if any(delta.values()):
            carry=True
            for i,(a,e) in enumerate(rows):
                gid=a[0];invalid=a[11]=='invalid'
                for d,n in delta.items():
                    if carry and i and n:db.execute('INSERT INTO budget_late_propagation VALUES(?,?,?,?)',(rid,gid,d,n))
                    if carry and n:
                        total=exact(db,gid,d)
                        if total>M:
                            invalid=True;db.execute('INSERT INTO budget_overflow_evidence VALUES(?,?,?,?)',(rid,gid,d,str(total)))
                        elif not invalid:db.execute('UPDATE budget_grant_dim SET charged=? WHERE grant_id=? AND dimension=?',(total,gid,d))
                db.execute('UPDATE budget_accounting_state SET status=?,generation=generation+1,reason_code=?,last_receipt_id=? WHERE grant_id=?',('invalid' if invalid else 'blocked','OVERFLOW' if invalid else 'OVERRUN',rid,gid))
                db.execute("UPDATE auth_grant SET state='suspended' WHERE id=? AND state='active'",(gid,))
                if e and e[1]=='reserved':carry=False
            db.execute('INSERT INTO budget_incident VALUES(?,?,?,?,?,?)',('incident-'+r,r,'late_overrun',h,'synthetic',T(59)))
        db.execute('INSERT INTO outbox VALUES(?,?,?,?,?,?,?,?,NULL)',(rid,g,rid,'budget.late','1.0.0',rid,rid,T(59)))
        if fail:raise RuntimeError('injected')
        db.commit();return 'COMMITTED'
    except BaseException:db.rollback();raise
def main():
    tests=[]
    def check(name,v):assert v,name;tests.append(name)
    def reject(db,name,q):
        db.execute('BEGIN IMMEDIATE')
        try:db.execute(q);db.commit()
        except sqlite3.IntegrityError:db.rollback();tests.append(name)
        else:raise AssertionError(name)
    with tempfile.TemporaryDirectory() as td:
        for i,(amounts,closed) in enumerate([([4,4],True),([4,4],False),([M-2,1],True)]):
            db=sqlite3.connect(Path(td)/f'{i}.sqlite',isolation_level=None);hashes=init(db);seed(db,amounts,closed)
            check(f'{i}-migration',one(db,'SELECT count(*) FROM schema_migration')==(2,) and one(db,"SELECT count(*) FROM sqlite_schema WHERE type='table' AND name NOT LIKE 'sqlite_%'")==(31,))
            check(f'{i}-chain',len(chain(db,'child'))==3)
            n=amounts[0]+(2 if i==2 else 3)
            check(f'{i}-wrong-fence',late(db,'r0',n,'wrong')=='FORBIDDEN')
            try:late(db,'r0',n,'f-r0',True)
            except RuntimeError:pass
            check(f'{i}-rollback',one(db,"SELECT count(*) FROM budget_receipt WHERE id='l-r0'")==(0,) and one(db,'SELECT count(*) FROM outbox')==(0,) and exact(db,'child','calls')==sum(amounts))
            check(f'{i}-late',late(db,'r0',n,'f-r0')=='COMMITTED')
            check(f'{i}-replay',late(db,'r0',n,'f-r0')=='REPLAY' and one(db,'SELECT count(*) FROM outbox')==(1,))
            check(f'{i}-conflict',late(db,'r0',n-1,'f-r0')=='CONFLICT')
            check(f'{i}-exact-own',exact(db,'child','calls')==sum(amounts)+n-amounts[0])
            check(f'{i}-propagation',db.execute('SELECT ancestor_grant_id,excess FROM budget_late_propagation ORDER BY ancestor_grant_id').fetchall()==([('parent',n-amounts[0]),('root',n-amounts[0])] if closed else []))
            check(f'{i}-dimensions',one(db,'SELECT count(*) FROM budget_late_dim')==(5,))
            check(f'{i}-all-blocked',one(db,"SELECT count(*) FROM budget_accounting_state WHERE status<>'valid'")==(3,) and not live(db,'child',T(2)))
            check(f'{i}-closed-preserved',one(db,"SELECT state FROM auth_grant WHERE id='child'")== (('closed' if closed else 'suspended'),))
            check(f'{i}-original-terminal',one(db,"SELECT actual FROM budget_reservation_dim WHERE reservation_id='r0' AND dimension='calls'")== (amounts[0],))
            reject(db,f'{i}-immutable-late',"UPDATE budget_late_dim SET measured=0 WHERE receipt_id='l-r0'")
            reject(db,f'{i}-state-reset',"UPDATE budget_accounting_state SET status='valid',reason_code=NULL,generation=generation+1 WHERE grant_id='child'")
            if i==2:
                check('overflow-first',one(db,"SELECT exact_total FROM budget_overflow_evidence WHERE receipt_id='l-r0' AND grant_id='child' AND dimension='calls'")==('9007199254740992',))
                check('overflow-second',late(db,'r1',4,'f-r1')=='COMMITTED')
                check('overflow-exact-all',all(exact(db,g,'calls')==M+4 for g in ('child','parent','root')))
                check('overflow-evidence-second',one(db,"SELECT exact_total FROM budget_overflow_evidence WHERE receipt_id='l-r1' AND grant_id='child' AND dimension='calls'")==('9007199254740995',))
                check('overflow-projection-invalid',one(db,"SELECT count(*) FROM budget_accounting_state WHERE status='invalid'")==(3,))
                reject(db,'overflow-immutable',"DELETE FROM budget_overflow_evidence WHERE receipt_id='l-r0'")
            check(f'{i}-integrity',one(db,'PRAGMA integrity_check')==('ok',) and not db.execute('PRAGMA foreign_key_check').fetchall());db.close()
        db=sqlite3.connect(Path(td)/'auth.sqlite',isolation_level=None);init(db);seed(db,[4,4],False)
        check('live-chain',live(db,'child',T(2)))
        db.execute("UPDATE auth_principal SET state='revoked' WHERE id='rootp'");check('revoked-ancestor',not live(db,'child',T(2)))
        db.execute("UPDATE auth_principal SET state='active' WHERE id='rootp'");db.execute("UPDATE budget_grant_clock SET last_transition_at=? WHERE grant_id='root'",(T(3),));check('ancestor-clock-regression',not live(db,'child',T(2)))
        check('exact-grant-expiry',not live(db,'child',T(59)));db.close()
    print('SQLite',sqlite3.sqlite_version,'checks',len(tests),tests);print('migration SHA256',hashes);print('script blob',blob(Path(__file__).read_bytes()))
if __name__=='__main__':main()
