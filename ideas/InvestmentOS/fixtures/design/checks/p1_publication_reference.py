"""Design-only transaction guard oracle, synthetic projected tables, not product code."""
import sqlite3
import tempfile
from pathlib import Path

DDL = """
CREATE TABLE source(id TEXT PRIMARY KEY, version INTEGER NOT NULL, active INTEGER NOT NULL) STRICT;
CREATE TABLE rights(source_id TEXT PRIMARY KEY REFERENCES source(id), generation INTEGER NOT NULL, active INTEGER NOT NULL, expires INTEGER NOT NULL) STRICT;
CREATE TABLE activation(source_id TEXT PRIMARY KEY REFERENCES source(id), generation INTEGER NOT NULL, active INTEGER NOT NULL) STRICT;
CREATE TABLE dataset(id TEXT PRIMARY KEY, scope TEXT NOT NULL, generation INTEGER NOT NULL, manifest TEXT NOT NULL) STRICT;
CREATE TABLE request(id TEXT PRIMARY KEY, digest TEXT NOT NULL, source_id TEXT NOT NULL REFERENCES source(id), source_version INTEGER NOT NULL, rights_generation INTEGER NOT NULL, activation_generation INTEGER NOT NULL, scope TEXT NOT NULL, fence TEXT NOT NULL, lease_until INTEGER NOT NULL, state TEXT NOT NULL, receipt TEXT) STRICT;
CREATE TABLE manifest(id TEXT PRIMARY KEY, dataset_id TEXT NOT NULL REFERENCES dataset(id), generation INTEGER NOT NULL, UNIQUE(dataset_id,generation)) STRICT;
CREATE TABLE receipt(id TEXT PRIMARY KEY, request_id TEXT NOT NULL UNIQUE REFERENCES request(id), manifest_id TEXT NOT NULL REFERENCES manifest(id), accepted INTEGER NOT NULL CHECK(accepted>0)) STRICT;
CREATE TABLE outbox(id TEXT PRIMARY KEY, request_id TEXT NOT NULL UNIQUE REFERENCES request(id)) STRICT;
CREATE TABLE coverage(id TEXT PRIMARY KEY REFERENCES request(id), start INTEGER NOT NULL, end INTEGER NOT NULL CHECK(end>start), complete INTEGER NOT NULL CHECK(complete IN (0,1))) STRICT;
"""

def init(db):
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript(DDL)
    db.executescript("""
    INSERT INTO source VALUES('s',1,1);
    INSERT INTO rights VALUES('s',1,1,100);
    INSERT INTO activation VALUES('s',1,1);
    INSERT INTO dataset VALUES('d','scope',0,'none');
    INSERT INTO request VALUES('r','digest','s',1,1,1,'scope','fence',100,'running',NULL);
    """)

def publish(db, *, now=50, fence='fence', digest='digest', scope='scope', generation=0,
            staged_ok=True, operation_allowed=True, fail_at=None, complete=True):
    db.execute('BEGIN IMMEDIATE')
    try:
        r=db.execute('SELECT * FROM request WHERE id=?',('r',)).fetchone()
        if r is None or r[1]!=digest or r[6]!=scope:
            raise ValueError('CONFLICT')
        src=db.execute('SELECT version,active FROM source WHERE id=?',(r[2],)).fetchone()
        rights=db.execute('SELECT generation,active,expires FROM rights WHERE source_id=?',(r[2],)).fetchone()
        act=db.execute('SELECT generation,active FROM activation WHERE source_id=?',(r[2],)).fetchone()
        if not operation_allowed or not rights or not rights[1] or now>=rights[2]:
            raise ValueError('RIGHTS_DENIED')
        if r[9]=='committed':
            db.commit()
            return r[10]
        if r[9]!='running' or r[7]!=fence or now>=r[8]:
            raise ValueError('STALE')
        if not src or src!=(r[3],1) or not act or act!=(r[5],1) or rights[0]!=r[4]:
            raise ValueError('STALE')
        if not staged_ok:
            raise ValueError('INTEGRITY_FAILURE')
        db.execute('INSERT INTO manifest VALUES(?,?,?)',('m','d',generation+1))
        n=db.execute('UPDATE dataset SET generation=?,manifest=? WHERE id=? AND generation=? AND scope=?',(generation+1,'m','d',generation,scope)).rowcount
        if n!=1: raise ValueError('CONFLICT')
        db.execute('INSERT INTO receipt VALUES(?,?,?,?)',('receipt','r','m',1))
        db.execute('INSERT INTO coverage VALUES(?,?,?,?)',('r',0,10,int(complete)))
        db.execute('INSERT INTO outbox VALUES(?,?)',('event','r'))
        if fail_at=='before_commit': raise ValueError('INJECTED')
        n=db.execute("UPDATE request SET state='committed',receipt=? WHERE id=? AND state='running' AND fence=?",('receipt','r',fence)).rowcount
        if n!=1: raise ValueError('STALE')
        db.commit()
        return 'receipt'
    except BaseException:
        db.rollback()
        raise

def main():
    cases=[('bad-fence',{}, {'fence':'old'},'STALE'),('expired-lease',{}, {'now':100,'operation_allowed':True},'RIGHTS_DENIED'),('lease-only-expired',{'rights':'UPDATE rights SET expires=200'},{'now':100},'STALE'),('changed-request',{}, {'digest':'changed'},'CONFLICT'),('wrong-scope',{}, {'scope':'other'},'CONFLICT'),('revoked',{'rights':'UPDATE rights SET active=0'}, {},'RIGHTS_DENIED'),('rights-generation',{'rights':'UPDATE rights SET generation=2'}, {},'STALE'),('source-version',{'source':'UPDATE source SET version=2'}, {},'STALE'),('activation-generation',{'activation':'UPDATE activation SET generation=2'}, {},'STALE'),('source-disabled',{'source':'UPDATE source SET active=0'}, {},'STALE'),('activation-suspended',{'activation':'UPDATE activation SET active=0'}, {},'STALE'),('operation-denied',{}, {'operation_allowed':False},'RIGHTS_DENIED'),('bad-staged-file',{}, {'staged_ok':False},'INTEGRITY_FAILURE'),('stale-generation',{}, {'generation':3},'CONFLICT'),('pre-commit-failure',{}, {'fail_at':'before_commit'},'INJECTED')]
    passed=[]
    with tempfile.TemporaryDirectory() as td:
        for i,(name,updates,kwargs,expected) in enumerate(cases):
            db=sqlite3.connect(Path(td)/f'{i}.sqlite',isolation_level=None)
            init(db)
            for sql in updates.values(): db.execute(sql)
            try: publish(db,**kwargs)
            except ValueError as exc: assert str(exc)==expected,(name,str(exc),expected)
            else: raise AssertionError(name)
            assert db.execute('SELECT generation,manifest FROM dataset').fetchone()==(0,'none'),name
            for table in ('manifest','receipt','coverage','outbox'):
                assert db.execute(f'SELECT count(*) FROM {table}').fetchone()==(0,),name
            assert db.execute('SELECT state FROM request').fetchone()==('running',),name
            passed.append(name);db.close()
        db=sqlite3.connect(Path(td)/'success.sqlite',isolation_level=None);init(db)
        assert publish(db)=='receipt';passed.append('publication')
        assert publish(db,fence='old')=='receipt';passed.append('lost-ack-replay')
        assert db.execute('SELECT count(*) FROM outbox').fetchone()==(1,);passed.append('one-outbox')
        db.execute('UPDATE rights SET active=0')
        try: publish(db)
        except ValueError as exc: assert str(exc)=='RIGHTS_DENIED';passed.append('revoked-replay')
        else: raise AssertionError('revoked-replay')
        assert db.execute('PRAGMA integrity_check').fetchone()==('ok',) and db.execute('PRAGMA foreign_key_check').fetchall()==[];passed.append('integrity')
        db.close()
        db=sqlite3.connect(Path(td)/'partial.sqlite',isolation_level=None);init(db)
        assert publish(db,complete=False)=='receipt' and db.execute('SELECT complete FROM coverage').fetchone()==(0,);passed.append('partial-not-complete')
        db.close()
    print(f'SQLite {sqlite3.sqlite_version}: {len(passed)}/{len(passed)} checks passed: '+', '.join(passed))

if __name__=='__main__': main()
