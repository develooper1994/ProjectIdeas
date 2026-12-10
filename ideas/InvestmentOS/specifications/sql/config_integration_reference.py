"""Exact seven-prefix design oracle; synthetic authority and byte files, not product code."""
import json, sqlite3, sys, tempfile, uuid
from pathlib import Path
from maintenance_integration_reference import load, apply, fp, open_db, seed, source_state, blob, sha, one, T, NOW, END
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'checks'))
from config_reference import resolve, digest, canonical
NS=uuid.UUID('9afce3f2-7322-5ef1-8509-7d4d5933af70')
SCOPE=digest({'tenant_id':'synthetic-owner','user_id':None,'classification':'internal'})
TASK=digest({'tenant_id':'synthetic-owner','user_id':'synthetic-task','classification':'internal'})
SIX='2f85868751eb7fa9162cd535e42c4d51ae0b2d27a1c6fa9151c7dcb4393a914e'
SEVEN='61eeb986619ac714f1472402a485fdc604b17288cb31749f67bf5600656604c2'
DDL='537e3430699aa489e764d87a80dfdf5ea1066d2f'
def ident(v):return str(uuid.uuid5(NS,canonical(v).decode()))
def current(db):return one(db,'SELECT generation,root_hash,event_id FROM config_current WHERE singleton=1')
def epoch(db):return one(db,'SELECT epoch FROM physical_rights_epoch WHERE singleton=1')[0]
def store(db,s,kind,base=None):
    db.execute('INSERT INTO config_snapshot VALUES(?,?,?,?,?,?,?)',(s['content_hash'],kind,s['base_generation'],base,s['scope_hash'],canonical(s).decode(),NOW))
def read(db,h,scope):
    r=one(db,'SELECT kind,base_generation,base_root_hash,scope_hash,body_json FROM config_snapshot WHERE hash=?',(h,))
    if not r or r[3]!=scope:raise ValueError('FORBIDDEN')
    kind,g,base,_,raw=r;s=json.loads(raw)
    if s['content_hash']!=h or canonical(s).decode()!=raw or digest({k:v for k,v in s.items() if k!='content_hash'})!=h:raise ValueError('INTEGRITY_FAILURE')
    root=s if kind=='root' else read(db,base,SCOPE)
    operator={k:root['values'][k] for k,p in root['provenance'].items() if p['operator']}
    task={k:s['values'][k] for k,p in s['provenance'].items() if p['task']}
    if root['base_generation']!=g or s!=resolve(operator,task,scope,g,base) or (kind=='root' and task):raise ValueError('INTEGRITY_FAILURE')
    return s

def activate(db,expected,operator,fail=False):
    db.execute('BEGIN IMMEDIATE')
    try:
        cur=current(db);old=epoch(db)
        if (cur[:2] if cur else (0,None))!=expected:raise ValueError('CONFLICT')
        g=expected[0]+1;s=resolve(operator,{},SCOPE,g)
        if cur:
            before=read(db,cur[1],SCOPE)
            if (before['operator_hash'],before['registry_hash'])==(s['operator_hash'],s['registry_hash']):db.rollback();return (*cur,old)
        h=s['content_hash'];e=ident(['config-activated-v1',h]);store(db,s,'root')
        db.execute("INSERT INTO outbox VALUES(?,?,?,'config.activated','1.0.0',?,?,?,NULL)",(e,ident(['local-config-v1',SCOPE]),h,h,e,NOW))
        if cur:assert db.execute('UPDATE config_current SET generation=?,root_hash=?,event_id=? WHERE singleton=1 AND generation=? AND root_hash=?',(g,h,e,*expected)).rowcount==1
        else:db.execute('INSERT INTO config_current VALUES(1,?,?,?)',(g,h,e))
        assert epoch(db)==old+1 and read(db,h,SCOPE)==s
        if fail:raise ValueError('INJECTED')
        db.commit();return (g,h,e,old+1)
    except BaseException:db.rollback();raise

def pin(db,root_hash,task,scope=TASK):
    db.execute('BEGIN IMMEDIATE')
    try:
        cur=current(db)
        if not cur or cur[1]!=root_hash:raise ValueError('CONFLICT')
        root=read(db,root_hash,SCOPE);op={k:root['values'][k] for k,p in root['provenance'].items() if p['operator']};s=resolve(op,task,scope,cur[0],root_hash);h=s['content_hash']
        if one(db,'SELECT hash FROM config_snapshot WHERE hash=?',(h,)):
            assert read(db,h,scope)==s
        else:store(db,s,'task',root_hash)
        db.commit();return s
    except BaseException:db.rollback();raise

def binding(db,s,scope=TASK):
    g,root,_=current(db)
    r=one(db,'SELECT base_generation,base_root_hash FROM config_snapshot WHERE hash=?',(s['content_hash'],))
    if r!=(g,root):raise ValueError('STALE')
    if read(db,s['content_hash'],scope)!=s:raise ValueError('INTEGRITY_FAILURE')
    return digest(dict(schema_version='1.0.0',config_hash=s['content_hash'],root_hash=root,root_generation=g,scope_hash=scope,rights_epoch=epoch(db),authority_policy_hash=digest('synthetic-authority'),risk_policy_hash=None,ips_policy_hash=None))

def main():
    ms=load();raw=(P/'p1-config-snapshots.sql').read_bytes();assert blob(raw)==DDL;ms.append(raw.decode());checks=[]
    def check(n,v):assert v,n;checks.append(n)
    def reject(n,f,want=None):
        try:f()
        except (ValueError,sqlite3.IntegrityError) as e:check(n,want is None or str(e)==want)
        else:raise AssertionError(n)
    with tempfile.TemporaryDirectory() as td:
        root=Path(td);fresh=open_db(root/'fresh.sqlite');check('fresh seven',apply(fresh,ms)==7);seven=fp(fresh);check('55 tables',one(fresh,"SELECT count(*) FROM sqlite_schema WHERE type='table' AND name NOT LIKE 'sqlite_%'")== (55,));check('no automatic config grant',current(fresh) is None);fresh.close()
        db=open_db(root/'upgrade.sqlite');check('six exact prefixes',apply(db,ms[:6])==6 and fp(db)==SIX);seed(db,root);base=source_state(db);e0=epoch(db);reject('migration rollback',lambda:apply(db,ms,7),'INJECTED');check('six preserved',fp(db)==SIX and one(db,'SELECT max(version) FROM schema_migration')==(6,) and source_state(db)==base and epoch(db)==e0)
        check('upgrade parity',apply(db,ms)==1 and fp(db)==seven);check('no-op migration',apply(db,ms)==0 and fp(db)==seven);check('source unchanged on upgrade',source_state(db)==base);check('epoch unchanged on migration',epoch(db)==e0)
        reject('initial stale',lambda:activate(db,(1,'wrong'),{}),'CONFLICT');g,a,event,e=activate(db,(0,None),{});check('offline root activation',g==1 and not read(db,a,SCOPE)['values']['source.live_enabled']);check('epoch exactly one',e==e0+1);check('event bound',one(db,'SELECT event_type,payload_ref FROM outbox WHERE event_id=?',(event,))==('config.activated',a))
        check('no-op activation',activate(db,(g,a),{})==(g,a,event,e) and one(db,"SELECT count(*) FROM outbox WHERE event_type='config.activated'")== (1,))
        s=pin(db,a,{'storage.page_size':100});h=s['content_hash'];policy=binding(db,s);check('task snapshot no epoch',epoch(db)==e and s['values']['storage.page_size']==100);check('task replay',pin(db,a,{'storage.page_size':100})==s and one(db,"SELECT count(*) FROM config_snapshot WHERE kind='task'")== (1,));same=pin(db,a,{},SCOPE);check('same scope empty task distinct',same['content_hash']!=a and same['kind']=='task' and read(db,same['content_hash'],SCOPE)==same)
        reject('cross scope',lambda:read(db,h,SCOPE),'FORBIDDEN');reject('task cannot activate paid',lambda:pin(db,a,{'source.paid_enabled':True}),'FORBIDDEN')
        reject('activation rollback',lambda:activate(db,(g,a),{'storage.page_size':500},True),'INJECTED');check('rollback epoch root event',current(db)==(g,a,event) and epoch(db)==e and one(db,"SELECT count(*) FROM config_snapshot WHERE kind='root'")== (1,) and one(db,"SELECT count(*) FROM outbox WHERE event_type='config.activated'")== (1,))
        g2,b,event2,e2=activate(db,(g,a),{'storage.page_size':500});check('root next',g2==2 and e2==e+1);check('old root immutable history',read(db,a,SCOPE)['values']['storage.page_size']==1000 and read(db,h,TASK)==s)
        reject('old task cannot dispatch or output',lambda:binding(db,s),'STALE');reject('stale root cannot admit task',lambda:pin(db,a,{}),'CONFLICT');reject('stale activation',lambda:activate(db,(g,a),{}),'CONFLICT');reject('operator ceiling',lambda:pin(db,b,{'storage.page_size':501}),'FORBIDDEN')
        s2=pin(db,b,{'storage.page_size':100});check('new policy distinct',binding(db,s2)!=policy and s2['content_hash']!=h);check('no orphan roots',one(db,"SELECT count(*) FROM config_snapshot WHERE kind='root'")== (2,) and one(db,"SELECT count(*) FROM outbox WHERE event_type='config.activated'")== (2,));check('source invariant',source_state(db)==base)
        reject('history mutation',lambda:db.execute("UPDATE config_snapshot SET body_json='{}' WHERE hash=?",(a,)));check('fingerprint stable',fp(db)==seven);check('FK integrity',one(db,'PRAGMA integrity_check')==('ok',) and not db.execute('PRAGMA foreign_key_check').fetchall());db.close()
    if SEVEN!='UNPINNED':assert seven==SEVEN
    print(json.dumps({'sqlite':sqlite3.sqlite_version,'passed':len(checks),'checks':checks,'migration7_sha256':sha(raw),'fingerprint7':seven,'script_blob':blob(Path(__file__).read_bytes())},indent=2))
if __name__=='__main__':main()
