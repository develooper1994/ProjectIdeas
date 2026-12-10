"""Design-only typed config resolver; no provider, credential, or authority access."""
import hashlib
import json
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT=Path(__file__).resolve().parent.parent
CONTRACTS=ROOT/'contracts/v1'
if not CONTRACTS.exists(): CONTRACTS=ROOT.parent/'contracts/v1'
REG=json.loads((CONTRACTS/'config-registry.json').read_bytes())
SCHEMA=json.loads((CONTRACTS/'config.schema.json').read_bytes())
ENTRIES={e['key']:e for e in REG['entries']}

def canonical(v):
    return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()
def digest(v): return hashlib.sha256(canonical(v)).hexdigest()
def strict_load(s):
    def pairs(items):
        d={}
        for k,v in items:
            if k in d: raise ValueError('DUPLICATE')
            d[k]=v
        return d
    return json.loads(s,object_pairs_hook=pairs)
def valid(data):
    if not Draft202012Validator(SCHEMA).is_valid(data):raise ValueError('INVALID_ARGUMENT')
    if any(ENTRIES[k]['type']=='integer' and type(v) is not int for k,v in data.items()):raise ValueError('INVALID_ARGUMENT')
def resolve(operator,task,scope='synthetic',generation=1):
    valid(operator);valid(task)
    if type(generation) is not int or not 1<=generation<=9007199254740991:raise ValueError('INVALID_ARGUMENT')
    if any(ENTRIES[k]['change']!='task' for k in task):raise ValueError('FORBIDDEN')
    values={};provenance={}
    for k,e in ENTRIES.items():
        v=operator.get(k,e['default']);winner='operator' if k in operator else 'default'
        if k in task:
            if task[k]>v:raise ValueError('FORBIDDEN')
            v=task[k];winner='task'
        values[k]=v;provenance[k]={'winner':winner,'operator':k in operator,'task':k in task}
    if values['source.paid_enabled'] and not values['source.live_enabled']:raise ValueError('INVALID_ARGUMENT')
    assert Draft202012Validator(SCHEMA['$defs']['EffectiveValues']).is_valid(values)
    body={'schema_version':'1.0.0','registry_hash':digest(REG),'scope_hash':scope,'base_generation':generation,'operator_hash':digest(operator),'task_hash':digest(task),'values':values,'provenance':provenance}
    return {**body,'content_hash':digest(body)}

def main():
    Draft202012Validator.check_schema(SCHEMA)
    checks=[]
    def check(n,v):assert v,n;checks.append(n)
    def reject(n,fn,want):
        try:fn()
        except ValueError as e:check(n,str(e)==want)
        else:raise AssertionError(n)
    base=resolve({},{});check('all keys',len(base['values'])==24);check('offline defaults',not base['values']['source.live_enabled'] and not base['values']['source.paid_enabled']);check('stable hash',base==resolve({},{}))
    check('task narrows',resolve({'storage.page_size':500},{'storage.page_size':100})['values']['storage.page_size']==100)
    reject('task cannot widen',lambda:resolve({'storage.page_size':500},{'storage.page_size':501}),'FORBIDDEN')
    reject('unknown key',lambda:resolve({'unknown':1},{}),'INVALID_ARGUMENT')
    reject('negative',lambda:resolve({'source.deadline_ms':-1},{}),'INVALID_ARGUMENT')
    reject('float integer lexical',lambda:resolve({'storage.page_size':10.0},{}),'INVALID_ARGUMENT')
    reject('bool integer',lambda:resolve({'storage.page_size':True},{}),'INVALID_ARGUMENT')
    reject('oversize',lambda:resolve({'storage.page_size':1001},{}),'INVALID_ARGUMENT')
    reject('alternate engine',lambda:resolve({'storage.metadata.backend':'postgres'},{}),'INVALID_ARGUMENT')
    reject('task enables live',lambda:resolve({}, {'source.live_enabled':True}),'FORBIDDEN')
    reject('task boot key',lambda:resolve({}, {'storage.writer_queue':64}),'FORBIDDEN')
    reject('telemetry',lambda:resolve({'edge.telemetry_enabled':True},{}),'INVALID_ARGUMENT')
    reject('paid without live',lambda:resolve({'source.paid_enabled':True},{}),'INVALID_ARGUMENT')
    check('operator opt-in not a grant',resolve({'source.paid_enabled':True,'source.live_enabled':True},{})['values']['source.paid_enabled'] is True)
    reject('reserve minimum',lambda:resolve({'storage.emergency_min_bytes':0},{}),'INVALID_ARGUMENT')
    reject('scrub maximum age',lambda:resolve({'storage.scrub_max_age_seconds':604801},{}),'INVALID_ARGUMENT')
    reject('generation bounds',lambda:resolve({}, {},generation=0),'INVALID_ARGUMENT')
    reject('duplicate key',lambda:strict_load('{"storage.page_size":5,"storage.page_size":6}'),'DUPLICATE')
    check('scope bound',base['content_hash']!=resolve({}, {},scope='other')['content_hash'])
    check('generation bound',base['content_hash']!=resolve({}, {},generation=2)['content_hash'])
    check('provenance bound',base['content_hash']!=resolve({'storage.page_size':1000},{})['content_hash'])
    check('input order stable',resolve({'source.live_enabled':True,'storage.page_size':500},{})==resolve({'storage.page_size':500,'source.live_enabled':True},{}))
    check('explicit explanation',resolve({}, {'storage.page_size':5})['provenance']['storage.page_size']=={'winner':'task','operator':False,'task':True})
    print(f'{len(checks)}/{len(checks)} config cases; Draft 2020-12 schema verified; default hash {base["content_hash"]}')
if __name__=='__main__':main()
