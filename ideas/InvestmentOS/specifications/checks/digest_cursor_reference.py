"""Synthetic design oracle: ASCII/safe-integer JCS subset, no production credentials."""
import base64
import hashlib
import hmac
import json
import sqlite3
import sys
import tempfile
import threading
from pathlib import Path
from queue import Queue

root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
fixture = root/'p1-pit.json'
if not fixture.exists(): fixture = root/'fixtures/design/p1-pit.json'
raw=fixture.read_bytes()
assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()=='f102ad095be48249cdd6a4bbcda5b0204e88c886'
rows=json.loads(raw)['rows']
checks=[]
def check(name,ok):
    assert ok,name
    checks.append(name)
def unique(pairs):
    out={}
    for k,v in pairs:
        if k in out: raise ValueError('duplicate')
        out[k]=v
    return out
def canonical(x):
    # Only fixture ASCII strings, booleans, null, safe integers, objects and arrays.
    def verify(v):
        if isinstance(v,str): assert v.isascii()
        elif type(v) is int: assert abs(v)<=2**53-1
        elif isinstance(v,dict):
            for k,w in v.items(): verify(k);verify(w)
        elif isinstance(v,list):
            for w in v:verify(w)
        else:assert v is None or isinstance(v,bool)
    verify(x)
    return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def digest(b):return hashlib.sha256(b).hexdigest()
def row_hash(r):return digest(canonical({k:v for k,v in r.items() if k!='content_hash'}))
def logical(rs):
    seen={}
    for r in rs:
        if row_hash(r)!=r['content_hash']:raise ValueError('row hash')
        key=r['revision_id'];b=canonical(r)
        if key in seen and seen[key]!=b:raise ValueError('revision conflict')
        seen[key]=b
    return digest(b''.join(seen[k]+b'\n' for k in sorted(seen)))
def rejects(name,fn):
    try:fn()
    except (ValueError,AssertionError):check(name,True)
    else:check(name,False)
for i,r in enumerate(rows):check('row-'+str(i),row_hash(r)==r['content_hash'])
a=logical(rows)
check('order-independent',a==logical(rows[::-1]))
check('identical-ingest-dedup',a==logical(rows+[rows[0]]))
check('empty',logical([])==digest(b''))
changed={**rows[0],'decimal_value':'999'}
rejects('tamper',lambda:logical([changed]))
changed['content_hash']=row_hash(changed)
rejects('divergent-revision',lambda:logical(rows+[changed]))

# Fixed synthetic key only. This oracle never touches real credentials or endpoints.
key=b'fixture-key-not-for-use-in-production'
def enc(b):return base64.urlsafe_b64encode(b).decode().rstrip('=')
def dec(s):
    if not s or not all(c.isascii() and (c.isalnum() or c in '-_') for c in s):raise ValueError('encoding')
    b=base64.urlsafe_b64decode(s+'='*((-len(s))%4))
    if enc(b)!=s:raise ValueError('noncanonical encoding')
    return b
def sign_bytes(b):
    p=enc(b);return p+'.'+enc(hmac.digest(key,b'investmentos-page-v1.'+p.encode(),'sha256'))
def sign(c):return sign_bytes(canonical(c))
q=json.loads(raw)['cases'][0]['query']
u=lambda i:f'00000000-0000-4000-8000-{i:012d}'
c={'schema_version':'1.0.0','key_id':'fixture','scope_hash':digest(canonical(q['scope'])),'principal_id':u(3),'snapshot_id':q['snapshot_id'],'snapshot_hash':'a'*64,'pin_id':u(104),'query_hash':digest(canonical({**q,'cursor':None})),'policy_version':1,'rights_epoch':1,'last_key':{k:rows[0][k] for k in ('series_id','valid_from','source_id','revision_id')},'issued_at':'2026-01-01T00:00:00.000000Z','expires_at':'2026-01-01T00:15:00.000000Z'}
def verify(token,current,now,authorized=True):
    try:
        if len(token)>8192 or not token.isascii():raise ValueError('length')
        p,s=token.split('.')
        raw=dec(p);mac=dec(s)
        obj=json.loads(raw,object_pairs_hook=unique)
        if obj.get('key_id')!='fixture' or not hmac.compare_digest(mac,hmac.digest(key,b'investmentos-page-v1.'+p.encode(),'sha256')):raise ValueError('mac')
        if set(obj)!=set(c) or raw!=canonical(obj):raise ValueError('claims')
    except (ValueError,AssertionError,AttributeError):return 'INVALID_ARGUMENT'
    if obj['principal_id']!=current['principal_id'] or obj['scope_hash']!=current['scope_hash']:return 'FORBIDDEN'
    if not authorized or obj['rights_epoch']!=current['rights_epoch']:return 'RIGHTS_DENIED'
    if not obj['issued_at']<=now<obj['expires_at'] or obj['policy_version']!=current['policy_version']:return 'STALE'
    if any(obj[k]!=current[k] for k in ('snapshot_id','snapshot_hash','pin_id','query_hash')):return 'CONFLICT'
    return 'OK'
t=sign(c);now=c['issued_at']
check('valid-cursor',verify(t,c,now)=='OK')
check('tampered-mac',verify(t[:-1]+('A' if t[-1]!='A' else 'B'),c,now)=='INVALID_ARGUMENT')
check('oversized',verify('A'*8193,c,now)=='INVALID_ARGUMENT')
check('duplicate-claim',verify(sign_bytes(canonical(c)[:-1]+b',"key_id":"fixture"}'),c,now)=='INVALID_ARGUMENT')
check('noncanonical-json',verify(sign_bytes(json.dumps(c).encode()),c,now)=='INVALID_ARGUMENT')
check('unknown-claim',verify(sign({**c,'extra':True}),c,now)=='INVALID_ARGUMENT')
check('expired',verify(t,c,c['expires_at'])=='STALE')
for field,value,err in [('principal_id',u(9),'FORBIDDEN'),('scope_hash','b'*64,'FORBIDDEN'),('rights_epoch',2,'RIGHTS_DENIED'),('policy_version',2,'STALE'),('snapshot_id',u(9),'CONFLICT'),('snapshot_hash','b'*64,'CONFLICT'),('pin_id',u(9),'CONFLICT'),('query_hash','b'*64,'CONFLICT')]:check('binding-'+field,verify(t,{**c,field:value},now)==err)
check('current-denial',verify(t,c,now,False)=='RIGHTS_DENIED')
order=lambda r:tuple(r[k] for k in ('series_id','valid_from','source_id','revision_id'))
sorted_rows=sorted(rows,key=order)
check('keyset-no-skip-or-repeat',sorted_rows[:1]+[r for r in sorted_rows if order(r)>order(sorted_rows[0])]==sorted_rows)

# Actual two-thread output-fence linearization with reduced metadata model.
# Queue handoff, not socket delivery. Full production races are a separate gate.
with tempfile.TemporaryDirectory() as d:
    path=Path(d)/'epoch.db'
    with sqlite3.connect(path) as db:
        db.execute('CREATE TABLE authority(epoch INTEGER, allowed INTEGER)')
        db.execute('INSERT INTO authority VALUES(1,1)')
    for revoke_first in (True,False):
        with sqlite3.connect(path) as db:db.execute('UPDATE authority SET epoch=1, allowed=1')
        fence=threading.Lock();first=threading.Event();second=threading.Event();out=Queue(maxsize=2);errors=Queue()
        def worker(revoke):
            try:
                earlier=revoke==revoke_first
                if not earlier:assert first.wait(5)
                with fence,sqlite3.connect(path) as db:
                    if revoke:
                        db.execute('UPDATE authority SET epoch=2,allowed=0');db.commit();out.put_nowait('REVOKED')
                    else:
                        e,allow=db.execute('SELECT epoch,allowed FROM authority').fetchone()
                        out.put_nowait('OUTPUT' if e==1 and allow else 'DENIED')
                if earlier:first.set()
                else:second.set()
            except BaseException as e:errors.put(e);first.set();second.set()
        ts=[threading.Thread(target=worker,args=(x,)) for x in (True,False)]
        for th in ts:th.start()
        assert second.wait(5)
        for th in ts:th.join(5);assert not th.is_alive()
        assert errors.empty(),list(errors.queue)
        check('revoke-first' if revoke_first else 'output-first',list(out.queue)==(['REVOKED','DENIED'] if revoke_first else ['OUTPUT','REVOKED']))
print(json.dumps({'checks':checks,'passed':len(checks),'logical_digest':a,'sqlite':sqlite3.sqlite_version},indent=2))
