"""Design-only edge case supplement to full_exceptional_reference.py."""
import sqlite3, tempfile
from pathlib import Path
from full_exceptional_reference import M, D, init, seed, late, exact, one, blob

def normal_close_eligible(db,g):
    # Only exceptional-accounting precondition, not general close authority.
    status=one(db,'SELECT status FROM budget_accounting_state WHERE grant_id=?',(g,))[0]
    return status!='invalid' and all(exact(db,g,d)<=M for d in D)

def main():
    checks=[]
    def check(k,v):assert v,k;checks.append(k)
    with tempfile.TemporaryDirectory() as td:
        db=sqlite3.connect(Path(td)/'overflow-held.sqlite',isolation_level=None);init(db);seed(db,[M-2,1],False)
        check('late-overflow',late(db,'r0',M,'f-r0')=='COMMITTED')
        check('overflow-close-denied',not normal_close_eligible(db,'child'))
        check('allocation-still-held',one(db,"SELECT state FROM budget_reservation WHERE id='a2'")==('reserved',) and one(db,"SELECT held FROM budget_grant_dim WHERE grant_id='parent' AND dimension='calls'")== (M,))
        check('ancestors-unposted',exact(db,'parent','calls')==0 and exact(db,'root','calls')==0 and one(db,'SELECT count(*) FROM budget_late_propagation')==(0,))
        check('ancestors-blocked',db.execute("SELECT grant_id,status FROM budget_accounting_state ORDER BY grant_id").fetchall()==[('child','invalid'),('parent','blocked'),('root','blocked')])
        check('overflow-held-integrity',one(db,'PRAGMA integrity_check')==('ok',) and not db.execute('PRAGMA foreign_key_check').fetchall());db.close()
        db=sqlite3.connect(Path(td)/'lower.sqlite',isolation_level=None);init(db);seed(db,[4,4],True)
        check('lower-late',late(db,'r0',2,'f-r0')=='COMMITTED')
        check('lower-no-release',all(exact(db,g,'calls')==8 for g in ('child','parent','root')))
        check('lower-evidence',one(db,"SELECT measured,excess FROM budget_late_dim WHERE receipt_id='l-r0' AND dimension='calls'")== (2,0))
        check('lower-no-block',one(db,"SELECT count(*) FROM budget_accounting_state WHERE status<>'valid'")==(0,))
        check('lower-no-propagation',one(db,'SELECT count(*) FROM budget_late_propagation')==(0,))
        check('lower-integrity',one(db,'PRAGMA integrity_check')==('ok',) and not db.execute('PRAGMA foreign_key_check').fetchall());db.close()
    print(sqlite3.sqlite_version, f'{len(checks)}/{len(checks)}',checks,blob(Path(__file__).read_bytes()))
if __name__=='__main__':main()
