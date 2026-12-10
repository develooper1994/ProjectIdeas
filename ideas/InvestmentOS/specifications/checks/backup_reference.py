"""Reduced-catalog backup/restore oracle, synthetic files only, no production authority."""
import hashlib
import json
import shutil
import sqlite3
import tempfile
from pathlib import Path

def sha(b): return hashlib.sha256(b).hexdigest()
def canon(o): return json.dumps(o,sort_keys=True,separators=(',',':')).encode()
def install(root,b):
    h=sha(b);(root/h).write_bytes(b);return h
def verified(path,h): return path.is_file() and not path.is_symlink() and sha(path.read_bytes())==h
def check_db(db):
    assert db.execute('PRAGMA integrity_check').fetchone()==('ok',)
    assert not db.execute('PRAGMA foreign_key_check').fetchall()
def capture(db,target):
    # Test assumes exclusive writer coordination during this entire function.
    db.execute('BEGIN IMMEDIATE')
    files=[r[0] for r in db.execute('SELECT hash FROM manifest ORDER BY hash')]
    for h in files:db.execute('INSERT INTO hold VALUES(?,1)',(h,))
    db.commit()
    b=sqlite3.connect(target/'catalog.sqlite');db.backup(b);check_db(b);b.close()
    return files

def seal(source,target,files):
    (target/'files').mkdir()
    for h in files:
        assert verified(source/h,h)
        shutil.copyfile(source/h,target/'files'/h)
    m={'schema_version':'1.0.0','catalog_hash':sha((target/'catalog.sqlite').read_bytes()),'files':files}
    (target/'manifest.json').write_bytes(canon(m))
    (target/'complete').write_text(sha(canon(m)))

def restore(target,staging,authorized=True):
    # No activation; current authority reconciliation is an external prerequisite.
    if not authorized:raise ValueError('RIGHTS_DENIED')
    if not (target/'complete').is_file():raise ValueError('INCOMPLETE')
    raw=(target/'manifest.json').read_bytes();m=json.loads(raw)
    if (target/'complete').read_text()!=sha(raw) or canon(m)!=raw:raise ValueError('MANIFEST')
    if not verified(target/'catalog.sqlite',m['catalog_hash']):raise ValueError('CATALOG')
    files=m['files']
    if files!=sorted(set(files)) or any(len(h)!=64 or any(c not in '0123456789abcdef' for c in h) for h in files):raise ValueError('INVENTORY')
    if not (target/'files').is_dir() or sorted(p.name for p in (target/'files').iterdir())!=files:raise ValueError('INVENTORY')
    for h in files:
        if not verified(target/'files'/h,h):raise ValueError('FILE')
    staging.mkdir();shutil.copyfile(target/'catalog.sqlite',staging/'catalog.sqlite')
    db=sqlite3.connect(staging/'catalog.sqlite');check_db(db)
    if [r[0] for r in db.execute('SELECT hash FROM manifest ORDER BY hash')]!=files:raise ValueError('REFERENCES')
    for h in files:shutil.copyfile(target/'files'/h,staging/h)
    generation=db.execute('SELECT generation FROM pointer').fetchone()[0];db.close()
    return generation

def main():
    checks=[]
    def check(n,b):assert b,n;checks.append(n)
    def rejected(n,fn,expected):
        try:fn()
        except ValueError as e:check(n,str(e)==expected)
        else:raise AssertionError(n)
    with tempfile.TemporaryDirectory() as td:
        p=Path(td);live=p/'live';live.mkdir();target=p/'backup';target.mkdir()
        db=sqlite3.connect(live/'catalog.sqlite',isolation_level=None)
        db.execute('PRAGMA foreign_keys=ON');db.execute('PRAGMA journal_mode=WAL');db.execute('PRAGMA synchronous=FULL')
        db.executescript('CREATE TABLE manifest(generation INTEGER PRIMARY KEY,hash TEXT NOT NULL UNIQUE);CREATE TABLE pointer(generation INTEGER REFERENCES manifest(generation));CREATE TABLE hold(hash TEXT PRIMARY KEY REFERENCES manifest(hash),active INTEGER);')
        h=install(live,b'first');db.execute('INSERT INTO manifest VALUES(1,?)',(h,));db.execute('INSERT INTO pointer VALUES(1)')
        files=capture(db,target);check('captured exact hold',files==[h] and db.execute('SELECT hash FROM hold WHERE active=1').fetchall()==[(h,)])
        newer=install(live,b'newer');db.execute('BEGIN IMMEDIATE');db.execute('INSERT INTO manifest VALUES(2,?)',(newer,));db.execute('UPDATE pointer SET generation=2');db.commit()
        rejected('incomplete backup',lambda:restore(target,p/'bad0'),'INCOMPLETE')
        seal(live,target,files);check('backup cut excludes later write',restore(target,p/'restored')==1)
        check('live unaffected',db.execute('SELECT generation FROM pointer').fetchone()==(2,) and (live/newer).exists())
        rejected('revoked restore',lambda:restore(target,p/'bad1',False),'RIGHTS_DENIED')
        missing=target/'files'/h;missing.unlink();rejected('missing file',lambda:restore(target,p/'bad2'),'INVENTORY')
        missing.write_bytes(b'corrupt');rejected('corrupt file',lambda:restore(target,p/'bad3'),'FILE');missing.write_bytes(b'first')
        (target/'files'/'extra').write_bytes(b'extra');rejected('extra file',lambda:restore(target,p/'bad4'),'INVENTORY');(target/'files'/'extra').unlink()
        original=(target/'manifest.json').read_bytes();(target/'manifest.json').write_bytes(b'{}');rejected('changed descriptor',lambda:restore(target,p/'bad5'),'MANIFEST');(target/'manifest.json').write_bytes(original)
        catalog=(target/'catalog.sqlite');original=catalog.read_bytes();catalog.write_bytes(b'invalid');rejected('corrupt catalog',lambda:restore(target,p/'bad6'),'CATALOG');catalog.write_bytes(original)
        check('verified retry',restore(target,p/'restored2')==1)
        db.execute('UPDATE hold SET active=0');check('hold terminal',db.execute('SELECT active FROM hold').fetchone()==(0,));db.close()
    print(f'{len(checks)}/{len(checks)} reduced backup checks, SQLite {sqlite3.sqlite_version}',checks)
if __name__=='__main__':main()
