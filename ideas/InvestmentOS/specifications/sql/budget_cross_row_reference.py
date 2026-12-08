"""Design-only invariant oracle. Not a product implementation or migration."""
import hashlib
import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).parent
DIMS = ('calls', 'bytes', 'runtime_ms', 'cost_minor', 'tokens')
MAX = 9007199254740991
T0 = '2026-12-08T00:00:00.000000Z'
T1 = '2026-12-08T00:00:01.000000Z'
T2 = '2026-12-08T00:00:02.000000Z'
T3 = '2026-12-08T00:05:00.000000Z'


def blob(path):
    b = path.read_bytes()
    return hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()


def canonical(x):
    # ASCII and integer subset only; production requires RFC 8785 dependency validation.
    return json.dumps(x, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def sha(x):
    return hashlib.sha256(canonical(x).encode()).hexdigest()


def audit(c):
    """Detect structural/accounting defects inside a writer transaction.
    Scope: ordinary non-overflow, no-late-receipt fixture. Unsupported cases fail closed.
    """
    grants = {r['id']: r for r in c.execute('SELECT * FROM auth_grant')}
    reservations = {r['id']: r for r in c.execute('SELECT * FROM budget_reservation')}
    errors = set()
    if c.execute("SELECT 1 FROM budget_receipt WHERE receipt_kind='late_measured'").fetchone():
        errors.add('UNSUPPORTED_LATE')
    if c.execute('SELECT 1 FROM budget_late_propagation').fetchone():
        errors.add('UNSUPPORTED_LATE')
    if c.execute("SELECT 1 FROM budget_incident WHERE incident_kind='numeric_overflow'").fetchone():
        errors.add('UNSUPPORTED_OVERFLOW')
    gd = {g: {} for g in grants}
    rd = {r: {} for r in reservations}
    for row in c.execute('SELECT * FROM budget_grant_dim'):
        gd[row['grant_id']][row['dimension']] = row
    for row in c.execute('SELECT * FROM budget_reservation_dim'):
        rd[row['reservation_id']][row['dimension']] = row
    for g, row in grants.items():
        if set(gd[g]) != set(DIMS): errors.add('GRANT_DIMENSIONS')
        clock = c.execute('SELECT last_transition_at FROM budget_grant_clock WHERE grant_id=?', (g,)).fetchone()
        if clock is None or clock[0] < row['issued_at']: errors.add('GRANT_CLOCK')
        p = row['parent_allocation_id']
        if p is not None:
            edge = reservations[p]
            parent = grants[edge['grant_id']]
            if edge['kind'] != 'allocation' or row['depth'] != parent['depth'] + 1:
                errors.add('PARENT_EDGE')
            for d in set(gd[g]) & set(rd[p]):
                if gd[g][d]['cap'] != rd[p][d]['reserved']: errors.add('CHILD_CAP')
            if row['state'] == 'closed':
                if edge['state'] not in ('settled', 'expired') or edge['usage_basis'] != 'aggregate_child':
                    errors.add('CLOSED_CHILD_EDGE')
                elif any(rd[p][d]['actual'] != gd[g][d]['charged'] for d in set(gd[g]) & set(rd[p])):
                    errors.add('CHILD_CHARGE')
            elif edge['state'] != 'reserved': errors.add('LIVE_CHILD_EDGE')
        own = [r for r in reservations.values() if r['grant_id'] == g]
        if row['state'] == 'closed' and any(r['state'] == 'reserved' for r in own):
            errors.add('CLOSED_GRANT_HOLD')
        for d, projection in gd[g].items():
            # Python integers deliberately do not wrap or overflow on aggregation.
            held = sum(rd[r['id']][d]['reserved'] for r in own if r['state'] == 'reserved' and d in rd[r['id']])
            charged = sum(rd[r['id']][d]['actual'] or 0 for r in own if r['state'] != 'reserved' and d in rd[r['id']])
            if held != projection['held']: errors.add('HELD_MISMATCH')
            if charged > MAX: errors.add('UNSUPPORTED_OVERFLOW')
            elif charged != projection['charged']: errors.add('CHARGED_MISMATCH')
            if held + charged > projection['cap'] and row['state'] == 'active': errors.add('ACTIVE_OVER_CAP')
    for rid, row in reservations.items():
        dims = rd[rid]
        if set(dims) != set(DIMS): errors.add('RESERVATION_DIMENSIONS')
        binding = c.execute('SELECT * FROM budget_operation_binding WHERE reservation_id=?', (rid,)).fetchone()
        if binding is None or binding['descriptor_hash'] != row['request_hash']:
            errors.add('BINDING_MISSING')
        elif sha(json.loads(binding['descriptor_json'])) != row['request_hash']:
            errors.add('BINDING_DIGEST')
        if row['expires_at'] > grants[row['grant_id']]['expires_at']: errors.add('RESERVATION_DEADLINE')
        receipt = c.execute("SELECT * FROM budget_receipt WHERE reservation_id=? AND receipt_kind='terminal'", (rid,)).fetchone()
        if row['state'] == 'reserved':
            if receipt is not None or any(x['actual'] is not None for x in dims.values()): errors.add('PREMATURE_RECEIPT_OR_USAGE')
        else:
            if receipt is None: errors.add('TERMINAL_RECEIPT_MISSING')
            else:
                payload = json.loads(receipt['payload_json'])
                actual = {d: x['actual'] for d, x in dims.items()}
                expected = {'reservation_id': rid, 'state': row['state'], 'usage_basis': row['usage_basis'], 'actual': actual}
                if payload != expected or sha(payload) != receipt['payload_hash'] or receipt['payload_hash'] != row['terminal_hash']:
                    errors.add('TERMINAL_RECEIPT_MISMATCH')
            if any(x['actual'] is None for x in dims.values()): errors.add('TERMINAL_ACTUAL_MISSING')
            if row['usage_basis'] == 'none' and any(x['actual'] != 0 for x in dims.values()): errors.add('NONZERO_UNUSED')
            if row['usage_basis'] == 'conservative_expiry' and any(x['actual'] != x['reserved'] for x in dims.values()): errors.add('EXPIRY_CHARGE')
            if row['kind'] == 'effect' and row['state'] == 'settled' and (not row['dispatch_started'] or row['usage_basis'] != 'measured'):
                errors.add('UNMEASURED_SETTLEMENT')
            if row['kind'] == 'effect' and row['state'] == 'expired' and row['usage_basis'] != ('conservative_expiry' if row['dispatch_started'] else 'none'):
                errors.add('EXPIRY_BASIS')
    return errors


def database():
    assert blob(ROOT / 'p0-budget-schema.sql') == 'a3e51dd9727a49601d5686fe87eec3759ad1b1fb'
    assert blob(ROOT / 'p0-budget-guards.sql') == '415e9269e827e25d98d4f2ef5764e978939c0a4c'
    c = sqlite3.connect(':memory:', isolation_level=None)
    c.row_factory = sqlite3.Row
    c.executescript((ROOT / 'p0-budget-schema.sql').read_text())
    c.executescript((ROOT / 'p0-budget-guards.sql').read_text())
    c.execute('BEGIN IMMEDIATE')
    c.execute('INSERT INTO auth_principal VALUES(?,?,?,?,?,?)', ('p','collector','t',None,'active',T0))
    def grant(g, parent, depth, cap, held, charged):
        c.execute('INSERT INTO auth_grant VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)', (g,'p',None,'t',None,'internal','collect','source','s','policy',T0 if parent is None else T1,T3,None,parent,depth,'active','USD'))
        c.execute('INSERT INTO budget_grant_clock VALUES(?,?)', (g,T1))
        c.executemany('INSERT INTO budget_grant_dim VALUES(?,?,?,?,?)', [(g,d,cap,held,charged) for d in DIMS])
    def reserve(r,g,kind,amount):
        desc={'reservation':r,'grant':g,'kind':kind,'budget':{d:amount for d in DIMS}}
        h=sha(desc)
        c.execute('INSERT INTO budget_reservation VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',(r,g,r,h,kind,'reserved',T1,T3,0,None,None,None))
        c.execute('INSERT INTO budget_operation_binding VALUES(?,?,?)',(r,h,canonical(desc)))
        c.executemany('INSERT INTO budget_reservation_dim VALUES(?,?,?,?)',[(r,d,amount,None) for d in DIMS])
    grant('root',None,0,100,40,0)
    reserve('alloc','root','allocation',40)
    grant('child','alloc',1,40,10,5)
    reserve('hold','child','effect',10)
    reserve('settled','child','effect',8)
    c.execute("UPDATE budget_reservation SET dispatch_started=1,dispatch_fence='f' WHERE id='settled'")
    actual={d:5 for d in DIMS}
    payload={'reservation_id':'settled','state':'settled','usage_basis':'measured','actual':actual}
    h=sha(payload)
    c.execute("UPDATE budget_reservation_dim SET actual=5 WHERE reservation_id='settled'")
    c.execute("UPDATE budget_reservation SET state='settled',terminal_hash=?,usage_basis='measured' WHERE id='settled'",(h,))
    c.execute('INSERT INTO budget_receipt VALUES(?,?,?,?,?,?)',('receipt','settled','terminal',h,canonical(payload),T2))
    assert not audit(c), audit(c)
    c.commit()
    return c


def main():
    c=database()
    cases=[
        ('missing-grant-dim', "DELETE FROM budget_grant_dim WHERE grant_id='child' AND dimension='calls'", 'GRANT_DIMENSIONS'),
        ('missing-reservation-dim', "DELETE FROM budget_reservation_dim WHERE reservation_id='hold' AND dimension='calls'", 'RESERVATION_DIMENSIONS'),
        ('wrong-held', "UPDATE budget_grant_dim SET held=9 WHERE grant_id='child' AND dimension='calls'", 'HELD_MISMATCH'),
        ('wrong-charged', "UPDATE budget_grant_dim SET charged=4 WHERE grant_id='child' AND dimension='calls'", 'CHARGED_MISMATCH'),
        ('child-cap', "UPDATE budget_grant_dim SET cap=39 WHERE grant_id='child' AND dimension='calls'", 'CHILD_CAP'),
        ('active-over-cap', "UPDATE budget_grant_dim SET cap=12 WHERE grant_id='child' AND dimension='calls'", 'ACTIVE_OVER_CAP'),
        ('premature-actual', "UPDATE budget_reservation_dim SET actual=1 WHERE reservation_id='hold' AND dimension='calls'", 'PREMATURE_RECEIPT_OR_USAGE'),
        ('terminal-actual-missing', "UPDATE budget_reservation_dim SET actual=NULL WHERE reservation_id='settled' AND dimension='calls'", 'TERMINAL_ACTUAL_MISSING'),
        ('terminal-actual-changed', "UPDATE budget_reservation_dim SET actual=6 WHERE reservation_id='settled' AND dimension='calls'", 'TERMINAL_RECEIPT_MISMATCH'),
        ('terminal-without-receipt', "UPDATE budget_reservation SET state='released',terminal_hash='none',usage_basis='none' WHERE id='hold'", 'TERMINAL_RECEIPT_MISSING'),
        ('closed-with-hold', "UPDATE auth_grant SET state='closed' WHERE id='child'", 'CLOSED_GRANT_HOLD'),
        ('closed-child-parent-held', "UPDATE auth_grant SET state='closed' WHERE id='child'", 'CLOSED_CHILD_EDGE'),
        ('live-child-parent-closed', "UPDATE budget_reservation SET state='released',terminal_hash='none',usage_basis='none' WHERE id='alloc'", 'LIVE_CHILD_EDGE'),
        ('premature-receipt', "INSERT INTO budget_receipt VALUES('early','hold','terminal','x','{}','2026-12-08T00:00:02.000000Z')", 'PREMATURE_RECEIPT_OR_USAGE'),
        ('unsupported-late', "INSERT INTO budget_receipt VALUES('late','settled','late_measured','x','{}','2026-12-08T00:00:02.000000Z')", 'UNSUPPORTED_LATE'),
        ('unsupported-overflow', "INSERT INTO budget_incident VALUES('incident','settled','numeric_overflow','x','overflow','2026-12-08T00:00:02.000000Z')", 'UNSUPPORTED_OVERFLOW'),
    ]
    passed=[]
    for name, sql, expected in cases:
        c.execute('BEGIN IMMEDIATE')
        try:
            c.execute(sql)
            assert expected in audit(c), (name,audit(c))
            passed.append(name)
        finally: c.rollback()
        assert not audit(c), (name,'rollback',audit(c))
    assert c.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
    assert not c.execute('PRAGMA foreign_key_check').fetchall()
    assert not audit(c)
    print(f'SQLite {sqlite3.sqlite_version}: {len(passed)}/{len(cases)} injected defects detected; valid baseline and rollback after every case verified; integrity and FK clean')
    for name in passed: print(name)
    c.close()

if __name__ == '__main__': main()
