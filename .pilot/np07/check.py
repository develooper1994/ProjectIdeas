import hashlib,json,os,pathlib,subprocess,tomllib
root=pathlib.Path(os.environ['RUNNER_TEMP'])/'investmentos-np07'
root.mkdir()
git=root/'git';git.mkdir()
repo='https://github.com/develooper1994/ProjectIdeas.git'
probes=json.loads('[{"name":"np03","commit":"a8ec0006f57b2b0f24a8a487ef102ccfe400c376","manifest":".pilot/np03-stress/Cargo.toml","manifest_blob":"2bf1c6cf7c76f2c4e58ed2bb262d827599de0524","lock_blob":"4ace5f12b78572bd76937748e17af7e1fa50c675","lock_sha256":"6598dc95d246a911796242f8c5f263cf1c0f10e82e30b514f87a66da5a0f72d5"},{"name":"np04","commit":"4750494768b7960e8d358d29e01b7fffed998a0c","manifest":".pilot/np04/Cargo.toml","manifest_blob":"27782c50aaa6957264f2b7ecfef24201b01ddbeb","lock_blob":"3134bf329f97dcf979d025c9543a616b72d1ba66","lock_sha256":"d93820c646f04711cc2887cb8d159c355f66883e21a59a51c43458e40bb0b375"},{"name":"np04-logical","commit":"ae7ad4ae6331ace7d63a341dad46807cd9fac409","manifest":".pilot/np04-logical/Cargo.toml","manifest_blob":"f0772d0a3041754f75cd38a1f03a193aa70c3ec9","lock_blob":"8c6b47dc1c40f9c6292cf4e04ee41603569d0fa9","lock_sha256":"6bf1e9c7a95be98330020db44f0570c2eecd5879e2a96e09eceacf703721dc51"},{"name":"np05","commit":"4894270255ef00ae8cc9531ce11d6aa0a9d58263","manifest":".pilot/np05/Cargo.toml","manifest_blob":"e0272a0bab56e510afbc0510cc9352621310f9b0","lock_blob":"9eb6b34a0efd92e2902444f15b9055e1c6a36a5b","lock_sha256":"324ea3f9e6f550919ccf45d5dc1253569c9074843cac050a2fbe0083aaf7e8d1"}]')
review='4f2465cfa9278dddf60682e314480241237b832a'
def run(args,cwd=None):
    subprocess.run(args,cwd=cwd,check=True)
def out(args,cwd=None):
    return subprocess.check_output(args,cwd=cwd)
def get(ref,path,blob):
    data=out(['git','show',ref+':'+path],git)
    assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==blob
    return data
run(['git','init'],git)
for ref in [review]+[x['commit'] for x in probes]:
    run(['git','fetch','--depth=1',repo,ref],git)
    assert out(['git','rev-parse','FETCH_HEAD'],git).decode().strip()==ref
for p in probes:
    d=root/p['name'];(d/'src').mkdir(parents=True)
    (d/'Cargo.toml').write_bytes(get(p['commit'],p['manifest'],p['manifest_blob']))
    lock=get(review,'ideas/InvestmentOS/research/evidence/'+p['name']+'-Cargo.lock',p['lock_blob'])
    assert hashlib.sha256(lock).hexdigest()==p['lock_sha256']
    (d/'Cargo.lock').write_bytes(lock)
    (d/'src'/'main.rs').write_text('fn main() {}\n')
    print('NP07_LOCK_VERIFIED',p['name'],p['lock_sha256'],flush=True)
if os.environ['NP07_MODE']=='inventory':
    inventory=[]
    for p in probes:
        d=root/p['name']
        run(['cargo','fetch','--locked'],d)
        data=json.loads(out(['cargo','metadata','--locked','--offline','--format-version','1'],d))
        tree=out(['cargo','tree','--locked','--offline','-e','features'],d)
        lock=tomllib.loads((d/'Cargo.lock').read_text())
        lm={(x['name'],x['version'],x.get('source')):x for x in lock['package']}
        nodes={x['id']:x for x in data['resolve']['nodes']}
        pkgs=[]
        for v in data['packages']:
            key=(v['name'],v['version'],v['source'])
            l=lm[key]
            if v['source'] is not None:
                assert v['source']=='registry+https://github.com/rust-lang/crates.io-index'
                assert len(l['checksum'])==64
            node=nodes.get(v['id'],{})
            pkgs.append({'name':v['name'],'version':v['version'],'source':v['source'],'checksum':l.get('checksum'),'license':v.get('license'),'license_file':pathlib.Path(v['license_file']).name if v.get('license_file') else None,'features':sorted(node.get('features',[])),'dependency_ids':sorted(node.get('dependencies',[]))})
        pkgs.sort(key=lambda p:(p['name'],p['version'],p['source'] or ''))
        omitted=[{'name':k[0],'version':k[1],'source':k[2],'checksum':v.get('checksum')} for k,v in lm.items() if k not in {(x['name'],x['version'],x['source']) for x in pkgs}]
        # Strip absolute local paths from Cargo dependency IDs.
        for x in pkgs:
            x['dependency_ids']=[i if not i.startswith('path+') else 'local-probe' for i in x['dependency_ids']]
        assert hashlib.sha256((d/'Cargo.lock').read_bytes()).hexdigest()==p['lock_sha256']
        record={'probe':p['name'],'lock_sha256':p['lock_sha256'],'packages':pkgs,'lock_only':omitted,'feature_tree_sha256':hashlib.sha256(tree).hexdigest()}
        inventory.append(record)
        print('NP07_INVENTORY',p['name'],len(pkgs),len(omitted),flush=True)
        # Individual bounded log records permit exact evidence extraction without artifact credentials.
        for x in pkgs: print('NP07_PACKAGE',p['name'],json.dumps(x,sort_keys=True,separators=(',',':')),flush=True)
        for x in omitted: print('NP07_LOCK_ONLY',p['name'],json.dumps(x,sort_keys=True,separators=(',',':')),flush=True)
        print('NP07_FEATURE_TREE_SHA256',p['name'],record['feature_tree_sha256'],flush=True)
    payload=json.dumps(inventory,sort_keys=True,separators=(',',':')).encode()
    (root/'inventory.json').write_bytes(payload)
    print('NP07_INVENTORY_SHA256',hashlib.sha256(payload).hexdigest(),flush=True)
    print('NP07_INVENTORY_COMPLETE',flush=True)
elif os.environ['NP07_MODE']=='audit':
    db=root/'advisory-db'
    run(['git','clone','--depth','1','https://github.com/RustSec/advisory-db.git',str(db)])
    print('NP07_ADVISORY_DB',out(['git','show','-s','--format=%H %cI','HEAD'],db).decode().strip(),flush=True)
    run(['cargo','audit','--version'])
    statuses=[]
    for p in probes:
        d=root/p['name']
        run(['cargo','fetch','--locked'],d)
        result=subprocess.run(['cargo','audit','--file',str(d/'Cargo.lock'),'--db',str(db),'--no-fetch','--json','--deny','warnings'],cwd=root,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        print('NP07_AUDIT_STDERR',p['name'],result.stderr.decode(errors='replace'),flush=True)
        print('NP07_AUDIT_EXIT',p['name'],result.returncode,flush=True)
        report=json.loads(result.stdout)
        print('NP07_AUDIT_REPORT',p['name'],json.dumps(report,sort_keys=True,separators=(',',':')),flush=True)
        statuses.append(result.returncode)
    print('NP07_AUDIT_STATUS',json.dumps(statuses),flush=True)
    assert all(x==0 for x in statuses),'audit findings or tool failure; review required'
    print('NP07_RUSTSEC_CHECK_PASS',flush=True)
else: raise AssertionError('unknown mode')
