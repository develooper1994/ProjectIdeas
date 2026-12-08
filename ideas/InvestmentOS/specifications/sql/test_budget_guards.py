import sqlite3, hashlib, json
from pathlib import Path
p=Path(__file__).parent
base=(p/'p0-budget-schema.sql').read_bytes()
assert hashlib.sha1(b'blob '+str(len(base)).encode()+b'\0'+base).hexdigest()=='a3e51dd9727a49601d5686fe87eec3759ad1b1fb'
# No production migration: isolated reference schema plus additive DDL.
c=sqlite3.connect(':memory:',isolation_level=None)
c.executescript(base.decode())
c.executescript('BEGIN IMMEDIATE;\n'+(p/'p0-budget-guards.sql').read_text()+'COMMIT;')
checks=[]
def check(name,v):
    assert v,name; checks.append(name)
def reject(name,sql,args=()):
    c.execute('BEGIN IMMEDIATE')
    try:
        c.execute(sql,args)
        c.commit()
    except sqlite3.IntegrityError:
        c.rollback(); checks.append(name)
    else: raise AssertionError(name)
t0='2026-12-08T00:00:00.000000Z'; t1='2026-12-08T00:00:01.000000Z'; t2='2026-12-08T00:00:02.000000Z'; t3='2026-12-08T00:00:03.000000Z'
c.execute('INSERT INTO auth_principal VALUES(?,?,?,?,?,?)',('p','collector','t',None,'active',t0))
c.execute('INSERT INTO auth_grant VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',('g','p',None,'t',None,'internal','collect','source','s','policy',t0,t3,None,None,0,'active','USD'))
descriptor=json.dumps({'action':'collect','source':'s'},sort_keys=True,separators=(',',':'))
h=hashlib.sha256(descriptor.encode()).hexdigest()
res=('r','g','request',h,'effect','reserved',t1,t2,0,None,None,None)
c.execute('INSERT INTO budget_reservation VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',res)
reject('unbound-dispatch',"UPDATE budget_reservation SET dispatch_started=1,dispatch_fence='f' WHERE id='r'")
reject('wrong-descriptor-hash','INSERT INTO budget_operation_binding VALUES(?,?,?)',('r','b'*64,descriptor))
reject('non-object-descriptor','INSERT INTO budget_operation_binding VALUES(?,?,?)',('r',h,'[]'))
c.execute('INSERT INTO budget_operation_binding VALUES(?,?,?)',('r',h,descriptor))
reject('binding-update',"UPDATE budget_operation_binding SET descriptor_json='{}' WHERE reservation_id='r'")
reject('binding-delete',"DELETE FROM budget_operation_binding WHERE reservation_id='r'")
reject('missing-clock',"UPDATE budget_reservation SET dispatch_started=1,dispatch_fence='f' WHERE id='r'")
reject('initial-clock-regression','INSERT INTO budget_grant_clock VALUES(?,?)',('g','2026-12-07T00:00:00.000000Z'))
c.execute('INSERT INTO budget_grant_clock VALUES(?,?)',('g',t0))
reject('clock-before-reservation',"UPDATE budget_reservation SET dispatch_started=1,dispatch_fence='f' WHERE id='r'")
c.execute('UPDATE budget_grant_clock SET last_transition_at=? WHERE grant_id=?',(t1,'g'))
reject('clock-regression','UPDATE budget_grant_clock SET last_transition_at=? WHERE grant_id=?',(t0,'g'))
reject('clock-delete',"DELETE FROM budget_grant_clock WHERE grant_id='g'")
c.execute("UPDATE budget_reservation SET dispatch_started=1,dispatch_fence='f' WHERE id='r'")
check('bound-dispatch',c.execute("SELECT dispatch_started,dispatch_fence FROM budget_reservation WHERE id='r'").fetchone()==(1,'f'))
reject('fence-replace',"UPDATE budget_reservation SET dispatch_fence='f2' WHERE id='r'")
reject('dispatch-reset',"UPDATE budget_reservation SET dispatch_started=0,dispatch_fence=NULL WHERE id='r'")
reject('request-mutate',"UPDATE budget_reservation SET request_hash='changed' WHERE id='r'")
c.execute("UPDATE budget_reservation SET state='settled',terminal_hash='receipt',usage_basis='measured' WHERE id='r'")
reject('terminal-mutate',"UPDATE budget_reservation SET terminal_hash='other' WHERE id='r'")
reject('reservation-delete',"DELETE FROM budget_reservation WHERE id='r'")
res2=('r2','g','request2',h,'effect','reserved',t1,t2,0,None,None,None)
c.execute('INSERT INTO budget_reservation VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',res2)
c.execute('INSERT INTO budget_operation_binding VALUES(?,?,?)',('r2',h,descriptor))
c.execute('UPDATE budget_grant_clock SET last_transition_at=? WHERE grant_id=?',(t2,'g'))
reject('exact-expiry',"UPDATE budget_reservation SET dispatch_started=1,dispatch_fence='f' WHERE id='r2'")
reject('invalid-initial-reservation','INSERT INTO budget_reservation VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',('r3','g','request3',h,'effect','reserved',t1,t2,1,'f',None,None))
check('integrity',c.execute('PRAGMA integrity_check').fetchall()==[('ok',)])
check('foreign-keys',c.execute('PRAGMA foreign_key_check').fetchall()==[])
print(sqlite3.sqlite_version, len(checks), checks)
for file in ('p0-budget-guards.sql','test_budget_guards.py'):
    b=(p/file).read_bytes();print(file,len(b),hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(),hashlib.sha256(b).hexdigest())
