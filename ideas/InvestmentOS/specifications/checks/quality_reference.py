"""Pure synthetic quality decision oracle. No actual source, authority or product runtime."""
import re
from copy import deepcopy
from fractions import Fraction
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

def number(value):
    if not isinstance(value, str) or len(value) > 31 or value == '-0' or not re.fullmatch(
            r'-?(?:0|[1-9][0-9]*)(?:[.][0-9]{0,17}[1-9])?', value):
        raise ValueError
    if len(value.lstrip('-').replace('.', '').lstrip('0')) > 28:
        raise ValueError
    return Fraction(value)


def roots(rows):
    # Each reviewed edge joins a publisher or upstream dependency to its cluster.
    # Even a wrapper without independence credit can establish shared provenance.
    groups = []
    for r in rows:
        group = set(r.get('origins', ()))
        if r.get('root_origin_id'):
            group.add(r['root_origin_id'])
        if r['cluster']:
            group.add(r['cluster'])
        for old in groups.copy():
            if group & old:
                group.update(old)
                groups.remove(old)
        groups.append(group)
    credited = {r['cluster'] for r in rows if r['cluster'] and r['independence_verified'] is True}
    return sum(bool(group & credited) for group in groups)


def timely(window):
    # Synthetic integer offsets in a common time unit from one UTC epoch. Calendar and reference
    # age are still independent upstream checks represented by fresh.
    mode, earliest, latest, received, cutoff, maximum, private = window
    if not all(type(t) is int for t in (earliest, latest, cutoff)) or earliest > latest or latest > cutoff:
        return False
    if mode == 'PUBLIC_RECONSTRUCTED':
        return True
    return (mode == 'LOCAL_KNOWN' and type(received) is int and received <= cutoff
            and type(maximum) is int and maximum > 0 and (received >= earliest or private is True)
            and max(0, received - earliest) <= maximum)


# Use exact rational comparisons, never binary float or averaging.
def grade(c):
    if c['authorized'] is not True: return ('DENIED', None)
    if c['integrity'] is not True: return ('UNAVAILABLE', None)
    if c['structural'] is not True: return ('REJECT', None)
    if c['policy'] is not True or c['pit'] is not True: return ('ABSTAIN', None)
    if len(c['rows']) > 32 or c.get('required_grade') not in ('V1', 'V2'):
        return ('ABSTAIN', None)
    try:
        abs_tol, rel_tol = map(number, (c['absolute'], c['relative']))
    except ValueError:
        return ('ABSTAIN', None)
    if abs_tol < 0 or not 0 <= rel_tol <= 1:
        return ('ABSTAIN', None)
    ids = [r['id'] for r in c['rows']]
    if len(set(ids)) != len(ids):
        return ('ABSTAIN', None)
    if any(type(r['priority']) is not int or r['priority'] < 1 for r in c['rows']):
        return ('ABSTAIN', None)
    if any(type(r['eligible']) is not bool for r in c['rows']):
        return ('REJECT', None)
    rows = [r for r in c['rows'] if r['eligible'] is True]
    if not rows: return ('ABSTAIN', None)
    if c.get('required_sources') is None:
        return ('ABSTAIN', None)
    if not set(c['required_sources']).issubset(r['id'] for r in rows):
        return ('V0', None)
    if any((r['unit'], r['context']) != c['scope'] for r in rows):
        return ('V0', None)
    if any('window' in r and not timely(r['window']) for r in rows):
        return ('V0', None)
    if c['fresh'] is not True or c['coverage'] is not True or c['unresolved'] is not False or any(r['domain'] is not True for r in rows):
        return ('V0', None)
    # Every comparable material observation participates; no cherry picking.
    try:
        values = {r['id']: number(r['value']) for r in rows}
    except ValueError:
        return ('REJECT', None)
    for i, a in enumerate(rows):
        for b in rows[i+1:]:
            x, y = values[a['id']], values[b['id']]
            if abs(x-y) > max(abs_tol, rel_tol*max(abs(x),abs(y))):
                return ('V0', None)
    ranked = sorted(rows, key=lambda r: (r['priority'], r['id']))
    # Ties in configured source precedence cannot choose a different numerical value.
    if any(r['priority']==ranked[0]['priority'] and values[r['id']] != values[ranked[0]['id']] for r in ranked[1:]):
        return ('V0', None)
    chosen=ranked[0]
    # Only independently attested original clusters count. Unknown independence is not evidence.
    exception = (c['exception'] is True and chosen['id'] == c['authority_id']
                 and c['exception_current'] is True)
    achieved = 'V2' if roots(rows) >= 2 or exception else 'V1'
    return achieved, chosen['id'] if achieved >= c['required_grade'] else None

def row(i, v, cluster, priority, **kw):
    return dict(unit='index',context='monthly',id=i,value=v,cluster=cluster,priority=priority,domain=True,eligible=True,independence_verified=True,**kw)
BASE=dict(scope=('index','monthly'),required_grade="V1",required_sources=(),authorized=True,integrity=True,structural=True,policy=True,pit=True,fresh=True,coverage=True,unresolved=False,absolute='0.1',relative='0',exception=False,authority_id='a',exception_current=False,rows=[row('a','100','root-a',1),row('b','100.1','root-b',2)])
def withrow(i,**patch):
    r=deepcopy(BASE['rows']);r[i].update(patch);return r
CASES=[
('two roots',{},('V2','a')),
('copy same root',{'rows':withrow(1,cluster='root-a')},('V1','a')),
('unknown independence',{'rows':withrow(1,independence_verified=False)},('V1','a')),
('material disagreement',{'rows':withrow(1,value='100.1001')},('V0',None)),
('zero tolerance equal',{'absolute':'0','rows':withrow(1,value='100')},('V2','a')),
('relative tolerance',{'absolute':'0','relative':'0.01','rows':withrow(1,value='101')},('V2','a')),
('relative beyond',{'absolute':'0','relative':'0.01','rows':withrow(1,value='102')},('V0',None)),
('rights denied',{'authorized':False},('DENIED',None)),
('corrupt file',{'integrity':False},('UNAVAILABLE',None)),
('structural reject',{'structural':False},('REJECT',None)),
('missing policy',{'policy':False},('ABSTAIN',None)),
('future leak',{'pit':False},('ABSTAIN',None)),
('stale',{'fresh':False},('V0',None)),
('coverage hole',{'coverage':False},('V0',None)),
('unresolved revision',{'unresolved':True},('V0',None)),
('domain violation',{'rows':withrow(1,domain=False)},('V0',None)),
('one eligible source',{'rows':withrow(1,eligible=False)},('V1','a')),
('no eligible source',{'rows':[]},('ABSTAIN',None)),
('approved authority',{'rows':withrow(1,eligible=False),'exception':True,'exception_current':True},('V2','a')),
('expired authority',{'rows':withrow(1,eligible=False),'exception':True,'exception_current':False},('V1','a')),
('wrong authority',{'rows':withrow(1,eligible=False),'exception':True,'exception_current':True,'authority_id':'b'},('V1','a')),
('authority cannot override disagreement',{'rows':withrow(1,value='102'),'exception':True,'exception_current':True},('V0',None)),
('all pairs not anchor only',{'rows':[row('a','100','root-a',1),row('b','99.9','root-b',2),row('c','100.1','root-c',3)]},('V0',None)),
('ambiguous precedence',{'rows':withrow(1,priority=1)},('V0',None)),
('third tied value differs',{'rows':[row('a','100','root-a',1),row('b','100','root-b',1),row('c','100.1','root-c',1)]},('V0',None)),
('equal precedence equal value',{'rows':withrow(1,priority=1,value='100')},('V2','a')),
('signed values',{'rows':[row('a','-0.1','root-a',1),row('b','0','root-b',2)]},('V2','a')),
]
def candidates(n):
    return [row(str(i), '100', str(i), 1) for i in range(n)]


CASES.extend([
    ('untyped authorization', dict(authorized='false'), ('DENIED', None)),
    ('untyped PIT', dict(pit=1), ('ABSTAIN', None)),
    ('untyped domain', dict(rows=withrow(1, domain='false')), ('V0', None)),
    ('untyped eligibility', dict(rows=withrow(1, eligible=None)), ('REJECT', None)),
    ('untyped conflict', dict(unresolved=None), ('V0', None)),
    ('untyped exception', dict(exception='false', exception_current=True,
                               rows=withrow(1, eligible=False)), ('V1','a')),
    ('unit mismatch', dict(rows=withrow(1, unit='USD')), ('V0', None)),
    ('context mismatch', dict(rows=withrow(1, context='annual')), ('V0', None)),
    ('invalid priority', dict(rows=withrow(1, priority=0)), ('ABSTAIN', None)),
    ('full group', dict(rows=candidates(32)), ('V2', '0')),
    ('oversize group', dict(rows=candidates(33)), ('ABSTAIN', None)),
    ('limit before filter', dict(rows=candidates(32) + [dict(BASE['rows'][0], eligible=False)]), ('ABSTAIN', None)),
    ('duplicate identity', dict(rows=withrow(1, id='a')), ('ABSTAIN', None)),
    ('missing required', dict(required_sources={'a','b'}, rows=withrow(1, eligible=False),
                              exception=True, exception_current=True), ('V0', None)),
    ('absent required', dict(required_sources={'c'}), ('V0', None)),
    ('grade gap', dict(required_grade='V2', rows=withrow(1, eligible=False)), ('V1', None)),
    ('grade met', dict(required_grade='V2'), ('V2', 'a')),
    ('unknown grade', dict(required_grade='V3'), ('ABSTAIN', None)),
    ('common origin overrides labels', dict(rows=[dict(r, root_origin_id='publisher')
        for r in BASE['rows']]), ('V1','a')),
    ('same publisher', dict(rows=withrow(1, origins=['root-a'])), ('V1', 'a')),
    ('bridge', dict(rows=BASE['rows'] + [row('c','100','third',3,origins=['root-b','root-a'])]), ('V1','a')),
    ('unverified bridge', dict(rows=BASE['rows'] + [dict(row('c','100','third',3,
        origins=['root-b','root-a']), independence_verified=False)]), ('V1','a')),
    ('float input', dict(rows=withrow(1, value=100.1)), ('REJECT', None)),
    ('excess digits', dict(rows=withrow(1, value='1'*29)), ('REJECT', None)),
    ('excess scale', dict(rows=withrow(1, value='0.'+'0'*18+'1')), ('REJECT', None)),
    ('negative tolerance', dict(absolute='-1'), ('ABSTAIN', None)),
    ('excess tolerance', dict(relative='1.1'), ('ABSTAIN', None)),
    ('noncanonical tolerance', dict(relative='0.10'), ('ABSTAIN', None)),
    ('invalid tolerance', dict(absolute='NaN'), ('ABSTAIN', None)),
    ('float tolerance', dict(absolute=0.1), ('ABSTAIN', None)),
])
for name, window, passes in [
    ('lag upper exceeds', ('LOCAL_KNOWN', 1,10,11,12,3,False), False),
    ('lag exact', ('LOCAL_KNOWN', 1,10,11,12,10,False), True),
    ('early', ('LOCAL_KNOWN', 1,10,0,12,3,False), False),
    ('private early', ('LOCAL_KNOWN', 1,10,0,12,3,True), True),
    ('late receipt', ('LOCAL_KNOWN', 1,10,11,10,12,False), False),
    ('unknown bounds', ('LOCAL_KNOWN', None,10,11,12,3,False), False),
    ('inverted bounds', ('LOCAL_KNOWN', 11,10,11,12,3,False), False),
    ('public delayed capture', ('PUBLIC_RECONSTRUCTED', 1,10,99,10,3,False), True),
    ('public future', ('PUBLIC_RECONSTRUCTED', 1,10,99,9,3,False), False),
]:
    CASES.append((name, dict(rows=withrow(0, window=window)), ('V2','a') if passes else ('V0',None)))

def calendar_cases():
    # Last representable microsecond of a civil day, including both DST shifts.
    zone = ZoneInfo('America/New_York')
    tick = timedelta(microseconds=1)
    for month, day, hours in [(3, 8, 23), (11, 1, 25)]:
        start = datetime(2026, month, day, tzinfo=zone)
        duration = (start + timedelta(days=1)).astimezone(timezone.utc) - start.astimezone(timezone.utc)
        latest = (duration - tick) // tick
        expected = hours * 3600 * 1000000 - 1
        for delta in (-1, 0):
            window = ('PUBLIC_RECONSTRUCTED', 0, latest, None, expected + delta, None, False)
            yield (f'{hours}h day cutoff {delta}', dict(rows=withrow(0, window=window)),
                   ('V0', None) if delta else ('V2', 'a'))


if __name__=='__main__':
    CASES.extend(calendar_cases())
    for name, patch, expected in CASES:
        c={**deepcopy(BASE),**deepcopy(patch)}
        assert grade(c)==expected,(name,grade(c),expected)
        c['rows'].reverse();assert grade(c)==expected,(name,'permutation')
        print(name,'PASS')
    print(f'{len(CASES)}/{len(CASES)} cases, both input orders')
