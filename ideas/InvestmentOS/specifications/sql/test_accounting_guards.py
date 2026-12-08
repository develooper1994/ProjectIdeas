"""Design-only regression checks on exact reference budget schema."""
import sqlite3
from budget_cross_row_reference import ROOT, DIMS, T2, audit, canonical, database, sha

c = database()
c.executescript((ROOT / 'p0-budget-accounting-guards.sql').read_text())
checks = []

def reject(name, sql, args=()):
    c.execute('BEGIN IMMEDIATE')
    try:
        c.execute(sql, args)
        c.commit()
    except sqlite3.IntegrityError:
        c.rollback()
        checks.append(name)
    else:
        raise AssertionError(name)
    assert not audit(c), audit(c)

reject('immutable-cap', "UPDATE budget_grant_dim SET cap=39 WHERE grant_id='child' AND dimension='calls'")
reject('no-grant-dim-delete', "DELETE FROM budget_grant_dim WHERE grant_id='child' AND dimension='calls'")
reject('immutable-reserved', "UPDATE budget_reservation_dim SET reserved=9 WHERE reservation_id='hold' AND dimension='calls'")
reject('no-reservation-dim-delete', "DELETE FROM budget_reservation_dim WHERE reservation_id='hold' AND dimension='calls'")
reject('immutable-terminal-actual', "UPDATE budget_reservation_dim SET actual=6 WHERE reservation_id='settled' AND dimension='calls'")
reject('no-terminal-actual-reset', "UPDATE budget_reservation_dim SET actual=NULL WHERE reservation_id='settled' AND dimension='calls'")
reject('incomplete-terminal', "UPDATE budget_reservation SET state='released',terminal_hash='x',usage_basis='none' WHERE id='hold'")
reject('premature-receipt', "INSERT INTO budget_receipt VALUES('early','hold','terminal','x','{}',?)", (T2,))
reject('late-on-measured', "INSERT INTO budget_receipt VALUES('late','settled','late_measured','x','{}',?)", (T2,))
reject('late-on-held', "INSERT INTO budget_receipt VALUES('late','hold','late_measured','x','{}',?)", (T2,))
# Positive path: actual dimensions, state, receipt, projection updated in one transaction.
c.execute('BEGIN IMMEDIATE')
c.execute("UPDATE budget_reservation_dim SET actual=0 WHERE reservation_id='hold'")
payload = {'reservation_id':'hold','state':'released','usage_basis':'none','actual':{d:0 for d in DIMS}}
h = sha(payload)
c.execute("UPDATE budget_reservation SET state='released',terminal_hash=?,usage_basis='none' WHERE id='hold'",(h,))
try:
    c.execute('INSERT INTO budget_receipt VALUES(?,?,?,?,?,?)',('wrong','hold','terminal','wrong',canonical(payload),T2))
except sqlite3.IntegrityError:
    checks.append('receipt-hash-mismatch')
else:
    raise AssertionError('receipt-hash-mismatch')
c.execute('INSERT INTO budget_receipt VALUES(?,?,?,?,?,?)',('release','hold','terminal',h,canonical(payload),T2))
c.execute("UPDATE budget_grant_dim SET held=0 WHERE grant_id='child'")
assert not audit(c), audit(c)
c.commit()
checks.append('atomic-release')
assert c.execute('PRAGMA integrity_check').fetchone()[0] == 'ok'
assert not c.execute('PRAGMA foreign_key_check').fetchall()
print(f'SQLite {sqlite3.sqlite_version}: {len(checks)}/{len(checks)} checks passed; integrity/FK clean')
print('\n'.join(checks))
c.close()
