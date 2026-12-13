"""Offline Draft 2020-12 design verification. No source calls or runtime approval."""
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path
from importlib.metadata import version
from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]
inputs = {
    'p0.schema.json': '0b84533409c50c7c36600a8794370b708ddf03f7',
    'p1.schema.json': 'c4762655689071ddb0776539cf99b90abf9663cc',
    'provider-parameters.schema.json': 'b2c34659650ff964f0b495b98de5c30436e54901',
    'p0-capability.json': 'a06d76382616cb7f747ca0b8d0aa9c63da22efa6',
    'p1-pit.json': 'f102ad095be48249cdd6a4bbcda5b0204e88c886',
    'p1-result-types.json': 'a86b0d91eeda40a6463495313f3eebc2bdbeca43',
    'p1-collector-export.json': '99e89ded114c0f33242518fa77c54e560dde8151',
    'provider-parameters.json': 'e7c8275e0199127504330f5b03d319f3a363d92b',
}
data = {}
for name, expected in inputs.items():
    path = root / name
    if not path.is_file():
        path = root / ('contracts/v1' if name.endswith('.schema.json') else 'fixtures/design') / name
    raw = path.read_bytes()
    actual = hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest()
    assert actual == expected, (name, actual, expected)
    data[name] = json.loads(raw)
schemas = {k: v for k, v in data.items() if k.endswith('.schema.json')}
registry = Registry().with_resources((s['$id'], Resource.from_contents(s)) for s in schemas.values())
checker = FormatChecker()
# jsonschema registers date-time and uri only when optional validators are installed.
# Fail with the prerequisite instead of a bare AssertionError deep inside walk().
missing = sorted({'date', 'date-time', 'uri', 'uuid'} - set(checker.checkers))
if missing:
    sys.exit(f'missing jsonschema format checkers {missing}; '
             'install the format extra, e.g. pip install "jsonschema[format-nongpl]"')
counts ={'meta': 0, 'refs': 0, 'structural': 0, 'semantic': 0}

def walk(value, schema):
    if isinstance(value, dict):
        if '$ref' in value:
            registry.resolver(schema['$id']).lookup(value['$ref'])
            counts['refs'] += 1
        if isinstance(value.get('format'), str):
            assert value['format'] in checker.checkers, value['format']
        for child in value.values():
            walk(child, schema)
    elif isinstance(value, list):
        for child in value:
            walk(child, schema)

for schema in schemas.values():
    Draft202012Validator.check_schema(schema)
    counts['meta'] += 1
    walk(schema, schema)


def validate(label, target, obj, expected=True, schema='p1.schema.json'):
    uri = schemas[schema]['$id'] + ('#/$defs/' + target if target else '')
    v = Draft202012Validator({'$ref': uri}, registry=registry, format_checker=checker)
    errors = list(v.iter_errors(obj))
    assert (not errors) == expected, (label, expected, [e.message for e in errors])
    counts['structural'] += 1


def semantic(label, condition):
    assert condition, label
    counts['semantic'] += 1

for name in ('p1-result-types.json', 'p1-collector-export.json'):
    f = data[name]
    for c in f['cases']:
        validate(c['id'], c['target'], {**f['bases'][c['target']], **c['patch']}, c['valid'])
provider = data['provider-parameters.json']
for c in provider['cases']:
    validate(c['id'], None, {**provider['bases'][c['base']], **c['patch']}, c['valid'], 'provider-parameters.schema.json')
pit = data['p1-pit.json']
for target, values in [('Observation', pit['rows']), ('RightsPolicy', pit['rights']), ('QuerySpec', [c['query'] for c in pit['cases']])]:
    for i, obj in enumerate(values):
        validate(f'{target}-{i}', target, obj)
for c in pit['negative_cases']:
    if c['id'] in ('NEG-01', 'NEG-02', 'NEG-03', 'NEG-04'):
        base = pit['rows'][0] if c['target'] == 'Observation' else pit['cases'][0]['query']
        validate(c['id'], c['target'], {**base, **c['mutation']}, False)
    elif c['id'] == 'NEG-05':
        q = {**pit['cases'][0]['query'], **c['mutation']}
        semantic(c['id'], q['valid_from'] >= q['valid_to'])
    else:
        semantic(c['id'], pit['rights'][0]['operations'][c['operation']] != 'ALLOW' and c['expected'] == 'RIGHTS_DENIED')
p0 = data['p0-capability.json']
for c in p0['cases']:
    g = {**p0['grant'], **c['grant_patch']}
    r = {**p0['request'], **c['request_patch']}
    validate(c['id']+'-grant', 'CapabilityGrant', g, schema='p0.schema.json')
    validate(c['id']+'-request', 'CapabilityRequest', r, schema='p0.schema.json')
    if any(g[k] != r[k] for k in ('grant_id', 'principal_id', 'task_id', 'scope', 'action', 'resource')) or g['policy_snapshot_hash'] != r['effective_policy_hash'] or not g['issued_at'] <= r['now'] < g['expires_at'] or (g['revoked_at'] is not None and g['revoked_at'] <= r['now']):
        result = 'FORBIDDEN'
    elif c['rights'] != 'ALLOW':
        result = 'RIGHTS_DENIED'
    elif any(r['requested_budget'][k] > g['budget'][k] for k in g['budget']):
        result = 'BUDGET_EXHAUSTED'
    else:
        result = 'ALLOW'
    semantic(c['id'], result == c['expected'])

# Exact arithmetic only; these are semantic reference predicates, not runtime evidence.
for c in data['p1-result-types.json']['semantic_cases']:
    if c['id'] == 'SPLIT-01':
        ratio = Fraction(c['new']) / Fraction(c['old'])
        q, p = Fraction(c['before_qty']), Fraction(c['before_price'])
        semantic(c['id'], q*ratio == Fraction(c['after_qty']) and p/ratio == Fraction(c['after_price']) and q*p == Fraction(c['value_before']) == Fraction(c['value_after']))
    elif c['id'].startswith('SPLIT'):
        semantic(c['id'], min(Fraction(c['new']), Fraction(c['old'])) <= 0 and c['expected'] == 'INVALID_ARGUMENT')
    elif c['id'] == 'DIV-01':
        semantic(c['id'], Fraction(c['quantity'])*Fraction(c['cash_per_unit']) == Fraction(c['expected_cash']))
    elif c['id'] == 'UNIT-01':
        semantic(c['id'], (Fraction(c['value'])*10**c['scale']).denominator != 1 and c['expected'] == 'INVALID_ARGUMENT')
    elif c['id'] == 'PAGE-01':
        semantic(c['id'], not c['snapshot_matches'] and c['expected'] == 'CONFLICT')
    elif c['id'] == 'PAGE-02':
        semantic(c['id'], c['rights_revoked'] and c['expected'] == 'RIGHTS_DENIED')

# New physical and group wire definitions, and the actual external provider reference.
u = lambda i: f'00000000-0000-4000-8000-{i:012d}'
h = 'a'*64
t = '2026-01-01T00:00:00.000000Z'
t2 = '2026-01-01T00:15:00.000000Z'
v = {'schema_version': '1.0.0'}
scope = p0['grant']['scope']
member = {'dataset_id':u(101),'manifest_id':u(102),'generation':1,'manifest_hash':h,'logical_digest':h}
snap = {**v,'id':u(103),'generation_vector':[member],'created_at':t,'scope':scope,'content_hash':h}
lease = {**v,'pin_id':u(104),'snapshot_id':u(103),'owner_id':u(3),'scope':scope,'created_at':t,'expires_at':t2,'state':'active'}
file = {**v,'hash':h,'byte_count':100,'row_count':1,'physical_schema_hash':h,'partition_year':2026,'partition_month':1,'family':'observations','schema_major':1,'codec':'parquet_zstd','min_valid_from':t,'max_valid_to':t2}
claims = {**v,'key_id':'fixture','scope_hash':h,'principal_id':u(3),'snapshot_id':u(103),'snapshot_hash':h,'pin_id':u(104),'query_hash':h,'policy_version':1,'rights_epoch':1,'last_key':{'series_id':u(105),'valid_from':t,'source_id':u(5),'revision_id':u(106)},'issued_at':t,'expires_at':t2}
mref = data['p1-result-types.json']['bases']['IngestReceipt']['manifest_ref']
group = {**v,'request_key':'fixture','request_hash':h,'manifest_refs':[mref,{**mref,'id':u(109),'dataset_id':u(110)}],'event_id':u(111),'committed_at':t,'replayed':False}
request = {'source_id':u(5),'dataset_key':'synthetic','parameters':provider['bases']['fixture'],'cursor':None,'idempotency_key':'fixture','expected_schema_major':1,'policy_snapshot_hash':h}
for target, obj, patch in [('SnapshotMember',member,{'generation':0}),('SnapshotSet',snap,{'generation_vector':[]}),('SnapshotLease',lease,{'state':'unknown'}),('PhysicalFileRef',file,{'partition_month':13}),('PageCursorClaims',claims,{'rights_epoch':0}),('GroupPublicationReceipt',group,{'manifest_refs':[mref]}),('IngestRequest',request,{'parameters':{'kind':'arbitrary'}})]:
    validate(target+'-positive',target,obj)
    validate(target+'-negative',target,{**obj,**patch},False)
print(json.dumps({'engine':version('jsonschema'),'referencing':version('referencing'),'definitions':sum(len(s['$defs']) for s in schemas.values()),'counts':counts,'inputs':inputs},indent=2))
