"""Isolated design oracle. Never opens an InvestmentOS or user database."""
import hashlib, json, sqlite3, tempfile
from pathlib import Path
P=Path(__file__).parent
FILES=[('p1-metadata-schema.sql','f24b5c1105900475f3ce0114d4c9d7b196b0cffb'),('p0-budget-schema.sql','a3e51dd9727a49601d5686fe87eec3759ad1b1fb'),('p0-budget-guards.sql','415e9269e827e25d98d4f2ef5764e978939c0a4c'),('p0-budget-accounting-guards.sql','0e5e683d183c55cb41f517c46c9746f64b39e3f2'),('budget-exceptional-guards.sql','0cdf8c15321ee6e39103d8b5bb8c1f0c2433bf4f'),('p1-publication-schema.sql','5e9d218e73a67b71f64ad231ec2d62979dda5faa')]
T='2026-12-09T00:00:00.000000Z'
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def load():
    s=[]
    for n,h in FILES:
        raw=(P/n).read_bytes();assert blob(raw)==h,n
        text=raw.decode('utf-8')
        if n=='p0-budget-schema.sql':
            prefix='PRAGMA foreign_keys = ON;\nBEGIN IMMEDIATE;\n'
            assert text.count(prefix)==1 and text.endswith('COMMIT;\n')
            text=text.replace(prefix,'',1)[:-8]
        s.append(text)
    return [s[0],''.join(s[1:5]),s[5]]
def fingerprint(db):
    # Do not normalize DDL whitespace or omit autoindexes. Engine-profile-specific.
    rows=db.execute("SELECT type,name,tbl_name,sql FROM main.sqlite_schema WHERE name NOT IN ('sqlite_stat1','sqlite_stat4') ORDER BY type COLLATE BINARY,name COLLATE BINARY,tbl_name COLLATE BINARY").fetchall()
    return sha(json.dumps(rows,ensure_ascii=False,separators=(',',':')).encode('utf-8'))
def open_db(path):
    db=sqlite3.connect(path,isolation_level=None)
    db.execute('PRAGMA foreign_keys=ON');db.execute('PRAGMA journal_mode=WAL');db.execute('PRAGMA synchronous=FULL');return db
def statements(db,s):
    buf=''
    for ch in s:
        buf+=ch
        if ch==';' and sqlite3.complete_statement(buf):db.execute(buf);buf=''
    assert not buf.strip()
def apply(db,migrations,expected_prefixes=None,fail_at=None):
    db.execute('BEGIN IMMEDIATE')
    try:
        tables=db.execute("SELECT name FROM main.sqlite_schema WHERE type='table' AND name NOT LIKE 'sqlite_%'").fetchall()
        history=db.execute('SELECT version,checksum FROM schema_migration ORDER BY version').fetchall() if ('schema_migration',) in tables else []
        if not history and tables:raise ValueError('UNKNOWN_SCHEMA')
        if [v for v,_ in history]!=list(range(1,len(history)+1)):raise ValueError('HISTORY_GAP')
        if len(history)>len(migrations):raise ValueError('NEWER_SCHEMA')
        if any(h!=sha(migrations[v-1].encode()) for v,h in history):raise ValueError('CHECKSUM')
        if expected_prefixes is not None and history and fingerprint(db)!=expected_prefixes[len(history)-1]:raise ValueError('SCHEMA_DRIFT')
        for v in range(len(history)+1,len(migrations)+1):
            statements(db,migrations[v-1]);db.execute('INSERT INTO schema_migration VALUES(?,?,?)',(v,sha(migrations[v-1].encode()),T))
            if fail_at==v:raise RuntimeError('injected')
            if expected_prefixes is not None and fingerprint(db)!=expected_prefixes[v-1]:raise ValueError('SCHEMA_DRIFT')
        assert not db.execute('PRAGMA foreign_key_check').fetchall();db.commit();return len(migrations)-len(history)
    except BaseException:db.rollback();raise

def main():
    m=load();checks=[]
    def check(k,v):assert v,k;checks.append(k)
    def rejected(k,fn,expected):
        try:fn()
        except (RuntimeError,ValueError) as e:assert str(e)==expected,(k,e);checks.append(k)
        else:raise AssertionError(k)
    with tempfile.TemporaryDirectory() as td:
        td=Path(td);prefixes=[]
        for i in range(1,4):
            db=open_db(td/f'prefix{i}.sqlite');check(f'prefix-{i}',apply(db,m[:i])==i);prefixes.append(fingerprint(db));db.close()
        db=open_db(td/'all.sqlite');check('full-fresh',apply(db,m,prefixes)==3)
        check('37-tables',db.execute("SELECT count(*) FROM sqlite_schema WHERE type='table' AND name NOT LIKE 'sqlite_%'").fetchone()==(37,))
        check('full-repeat',apply(db,m,prefixes)==0)
        check('full-fingerprint',fingerprint(db)==prefixes[-1])
        check('full-history',db.execute('SELECT version,checksum FROM schema_migration ORDER BY version').fetchall()==[(i+1,sha(x.encode())) for i,x in enumerate(m)])
        check('integrity',db.execute('PRAGMA integrity_check').fetchone()==('ok',));check('fk',not db.execute('PRAGMA foreign_key_check').fetchall())
        db.execute('ANALYZE');check('analyze-stable',fingerprint(db)==prefixes[-1])
        db.execute('CREATE INDEX unexpected_idx ON source(status)');rejected('extra-index',lambda:apply(db,m,prefixes),'SCHEMA_DRIFT');db.execute('DROP INDEX unexpected_idx')
        db.execute('DROP TRIGGER ingest_receipt_no_delete');rejected('missing-trigger',lambda:apply(db,m,prefixes),'SCHEMA_DRIFT');db.close()
        db=open_db(td/'upgrade.sqlite');apply(db,m[:1],prefixes)
        db.execute("INSERT INTO source VALUES('s','root',NULL,'candidate')")
        bak=open_db(td/'backup.sqlite');db.backup(bak)
        check('backup-prefix',fingerprint(bak)==prefixes[0] and bak.execute('SELECT id FROM source').fetchall()==[('s',)])
        rejected('upgrade-failure',lambda:apply(db,m,prefixes,fail_at=3),'injected')
        check('rollback-schema',fingerprint(db)==prefixes[0]);check('rollback-history',db.execute('SELECT version FROM schema_migration').fetchall()==[(1,)]);check('rollback-data',db.execute('SELECT id FROM source').fetchall()==[('s',)])
        check('upgrade-success',apply(db,m,prefixes)==2);check('upgrade-parity',fingerprint(db)==prefixes[-1]);check('upgrade-data',db.execute('SELECT id FROM source').fetchall()==[('s',)])
        rejected('checksum-mismatch',lambda:apply(db,[m[0]+'\n',*m[1:]],prefixes),'CHECKSUM');rejected('newer-schema',lambda:apply(db,m[:2],prefixes),'NEWER_SCHEMA')
        restored=open_db(td/'restore.sqlite');bak.backup(restored);check('restore-prefix',fingerprint(restored)==prefixes[0] and restored.execute('PRAGMA integrity_check').fetchone()==('ok',));check('restore-upgrade',apply(restored,m,prefixes)==2 and fingerprint(restored)==prefixes[-1]);restored.close();bak.close();db.close()
        fresh=open_db(td/'fail.sqlite');rejected('fresh-failure',lambda:apply(fresh,m,prefixes,fail_at=3),'injected');check('fresh-rollback-empty',fresh.execute("SELECT count(*) FROM sqlite_schema WHERE name NOT LIKE 'sqlite_%'").fetchone()==(0,));fresh.close()
    report={'engine':sqlite3.sqlite_version,'source_blobs':dict(FILES),'migration_sha256':[sha(x.encode()) for x in m],'schema_fingerprints':prefixes,'passed':len(checks),'checks':checks,'script_blob':blob(Path(__file__).read_bytes())}
    print(json.dumps(report,indent=2))
if __name__=='__main__':main()
