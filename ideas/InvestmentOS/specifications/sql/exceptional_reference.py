"""Isolated design oracle; reduced synthetic tables, not production adapter."""
import sqlite3, tempfile, hashlib, json
from pathlib import Path
M=9007199254740991
D=('calls','bytes','runtime_ms','cost_minor','tokens')
# Reduced compatible columns only; full migration/ancestry/auth guards not tested.
BASE='''CREATE TABLE auth_grant(id TEXT PRIMARY KEY,state TEXT NOT NULL) STRICT;
CREATE TABLE budget_receipt(id TEXT PRIMARY KEY,reservation_id TEXT NOT NULL,receipt_kind TEXT NOT NULL,payload_hash TEXT NOT NULL,UNIQUE(reservation_id,receipt_kind)) STRICT;
CREATE TABLE budget_reservation_dim(reservation_id TEXT NOT NULL,dimension TEXT NOT NULL,actual INTEGER NOT NULL,PRIMARY KEY(reservation_id,dimension)) STRICT;
CREATE TABLE budget_late_propagation(receipt_id TEXT NOT NULL,ancestor_grant_id TEXT NOT NULL,dimension TEXT NOT NULL,excess INTEGER NOT NULL,PRIMARY KEY(receipt_id,ancestor_grant_id,dimension)) STRICT;
CREATE TABLE budget_grant_dim(grant_id TEXT NOT NULL,dimension TEXT NOT NULL,charged INTEGER NOT NULL CHECK(charged BETWEEN 0 AND 9007199254740991),PRIMARY KEY(grant_id,dimension)) STRICT;
CREATE TABLE outbox(event_id TEXT PRIMARY KEY) STRICT;'''
SQL=Path(__file__).with_name('budget-exceptional-guards.sql').read_text()
def seed(db,overflow=False):
    db.executescript(BASE+SQL)
    for g,st in [('child','closed'),('parent','closed'),('root','active')]:
        db.execute('INSERT INTO auth_grant VALUES(?,?)',(g,st))
        db.execute("INSERT INTO budget_accounting_state VALUES(?,'valid',1,NULL,NULL)",(g,))
        for d in D:
            n=M-1 if overflow and g=='parent' and d=='calls' else (8 if d=='calls' else 0)
            db.execute('INSERT INTO budget_grant_dim VALUES(?,?,?)',(g,d,n))
    for d in D: db.execute('INSERT INTO budget_reservation_dim VALUES(?,?,?)',('r',d,8 if d=='calls' else 0))
    db.execute("INSERT INTO budget_receipt VALUES('terminal','r','terminal','terminal-hash')")
def late(db,measured,edges,fail=False):
    # Trusted measurement/chain assumed; only accounting transaction verified.
    h=hashlib.sha256(json.dumps(measured,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    db.execute('BEGIN IMMEDIATE')
    try:
        prev=db.execute("SELECT payload_hash FROM budget_receipt WHERE reservation_id='r' AND receipt_kind='late_measured'").fetchone()
        if prev:
            db.rollback();return 'REPLAY' if prev[0]==h else 'CONFLICT'
        db.execute("INSERT INTO budget_receipt VALUES('late','r','late_measured',?)",(h,))
        delta={}
        for d in D:
            t=db.execute('SELECT actual FROM budget_reservation_dim WHERE reservation_id=? AND dimension=?',('r',d)).fetchone()[0]
            delta[d]=max(0,measured[d]-t)
            db.execute('INSERT INTO budget_late_dim VALUES(?,?,?,?)',('late',d,measured[d],delta[d]))
        carry=True
        for i,g in enumerate(('child','parent','root')):
            if i and edges[i-1]!='closed': carry=False
            if not any(delta.values()): continue
            state=db.execute('SELECT status FROM budget_accounting_state WHERE grant_id=?',(g,)).fetchone()[0]
            invalid=state=='invalid'
            for d,e in delta.items():
                if not carry or e==0: continue
                if i: db.execute('INSERT INTO budget_late_propagation VALUES(?,?,?,?)',('late',g,d,e))
                old=db.execute('SELECT charged FROM budget_grant_dim WHERE grant_id=? AND dimension=?',(g,d)).fetchone()[0]
                # Fixture starts valid. Once invalid, future totals require immutable-history audit.
                assert state!='invalid'
                total=old+e
                if total>M:
                    db.execute('INSERT INTO budget_overflow_evidence VALUES(?,?,?,?)',('late',g,d,str(total)))
                    invalid=True
                else: db.execute('UPDATE budget_grant_dim SET charged=? WHERE grant_id=? AND dimension=?',(total,g,d))
            db.execute('UPDATE budget_accounting_state SET status=?,generation=generation+1,reason_code=?,last_receipt_id=? WHERE grant_id=?',('invalid' if invalid else 'blocked','OVERFLOW' if invalid else 'OVERRUN','late',g))
            db.execute("UPDATE auth_grant SET state='suspended' WHERE id=? AND state='active'",(g,))
        db.execute("INSERT INTO outbox VALUES('late')")
        if fail: raise RuntimeError('injected')
        db.commit();return 'COMMITTED'
    except BaseException: db.rollback();raise
def main():
    checks=[]
    def check(k,v): assert v,k;checks.append(k)
    with tempfile.TemporaryDirectory() as td:
        for i,(edges,ov) in enumerate([(('closed','closed'),False),(('held','closed'),False),(('closed','closed'),True)]):
            db=sqlite3.connect(Path(td)/f'{i}.sqlite',isolation_level=None)
            db.execute('PRAGMA foreign_keys=ON');db.execute('PRAGMA journal_mode=WAL');db.execute('PRAGMA synchronous=FULL')
            seed(db,ov);measured={d:11 if d=='calls' else 0 for d in D}
            try: late(db,measured,edges,True)
            except RuntimeError: pass
            check(f'{i}-rollback',db.execute("SELECT count(*) FROM budget_receipt WHERE id='late'").fetchone()==(0,) and db.execute('SELECT count(*) FROM outbox').fetchone()==(0,) and db.execute("SELECT charged FROM budget_grant_dim WHERE grant_id='child' AND dimension='calls'").fetchone()==(8,))
            check(f'{i}-commit',late(db,measured,edges)=='COMMITTED')
            check(f'{i}-dimensions',db.execute('SELECT count(*) FROM budget_late_dim').fetchone()==(5,))
            check(f'{i}-replay',late(db,measured,edges)=='REPLAY' and db.execute('SELECT count(*) FROM outbox').fetchone()==(1,))
            check(f'{i}-conflict',late(db,{**measured,'calls':12},edges)=='CONFLICT')
            check(f'{i}-propagation',db.execute('SELECT count(*) FROM budget_late_propagation').fetchone()==((0 if edges[0]=='held' else 2),))
            check(f'{i}-closed',db.execute("SELECT state FROM auth_grant WHERE id='child'").fetchone()==('closed',))
            check(f'{i}-overflow',db.execute("SELECT status FROM budget_accounting_state WHERE grant_id='parent'").fetchone()==(('invalid' if ov else 'blocked'),))
            check(f'{i}-exact-evidence',db.execute('SELECT exact_total FROM budget_overflow_evidence').fetchall()==([('9007199254740993',)] if ov else []))
            check(f'{i}-integrity',db.execute('PRAGMA integrity_check').fetchone()==('ok',) and not db.execute('PRAGMA foreign_key_check').fetchall())
            db.close()
    print(sqlite3.sqlite_version, f'{len(checks)}/{len(checks)}',checks)
if __name__=='__main__': main()
