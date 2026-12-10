"""Pure synthetic quality decision oracle. No actual source, authority or product runtime."""
from copy import deepcopy
from fractions import Fraction

# Use exact rational comparisons, never binary float or averaging.
def grade(c):
    if not c['authorized']: return ('DENIED', None)
    if not c['integrity']: return ('UNAVAILABLE', None)
    if not c['structural']: return ('REJECT', None)
    if not c['policy'] or not c['pit']: return ('ABSTAIN', None)
    rows = [r for r in c['rows'] if r['eligible']]
    if not rows: return ('ABSTAIN', None)
    if not c['fresh'] or not c['coverage'] or c['unresolved'] or any(not r['domain'] for r in rows):
        return ('V0', None)
    # Every comparable material observation participates; no cherry picking.
    abs_tol, rel_tol = map(Fraction, (c['absolute'], c['relative']))
    for i, a in enumerate(rows):
        for b in rows[i+1:]:
            x, y = map(Fraction, (a['value'], b['value']))
            if abs(x-y) > max(abs_tol, rel_tol*max(abs(x),abs(y))):
                return ('V0', None)
    ranked = sorted(rows, key=lambda r: (r['priority'], r['id']))
    # Ties in configured source precedence cannot choose a different numerical value.
    if any(r['priority']==ranked[0]['priority'] and Fraction(r['value'])!=Fraction(ranked[0]['value']) for r in ranked[1:]):
        return ('V0', None)
    chosen=ranked[0]
    # Only independently attested original clusters count. Unknown independence is not evidence.
    independent={r['cluster'] for r in rows if r['independence_verified'] and r['cluster'] is not None}
    exception=c['exception'] and chosen['id']==c['authority_id'] and c['exception_current']
    return ('V2' if len(independent)>=2 or exception else 'V1',chosen['id'])

def row(i, v, cluster, priority, **kw):
    return dict(id=i,value=v,cluster=cluster,priority=priority,domain=True,eligible=True,independence_verified=True,**kw)
BASE=dict(authorized=True,integrity=True,structural=True,policy=True,pit=True,fresh=True,coverage=True,unresolved=False,absolute='0.1',relative='0',exception=False,authority_id='a',exception_current=False,rows=[row('a','100','root-a',1),row('b','100.1','root-b',2)])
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
if __name__=='__main__':
    for name, patch, expected in CASES:
        c={**deepcopy(BASE),**deepcopy(patch)}
        assert grade(c)==expected,(name,grade(c),expected)
        c['rows'].reverse();assert grade(c)==expected,(name,'permutation')
        print(name,'PASS')
    print(f'{len(CASES)}/{len(CASES)} cases, both input orders')
