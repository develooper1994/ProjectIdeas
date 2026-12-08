"""Design-only SQLite migration oracle; not InvestmentOS application code."""
import hashlib
import sqlite3
import tempfile
from pathlib import Path

HISTORY = "CREATE TABLE schema_migration(version INTEGER PRIMARY KEY CHECK(version>0),checksum TEXT NOT NULL,applied_at TEXT NOT NULL) STRICT;"
M1 = HISTORY + "\nCREATE TABLE sample(id INTEGER PRIMARY KEY, value TEXT NOT NULL) STRICT;\n"
M2 = "CREATE TABLE sample_event(id INTEGER PRIMARY KEY, sample_id INTEGER NOT NULL REFERENCES sample(id)) STRICT;\n"
STAMP = "2026-01-01T00:00:00.000000Z"

def digest(sql):
    return hashlib.sha256(sql.encode('utf-8')).hexdigest()

def apply(db, migrations, *, backup_verified=False):
    # Only trusted, packaged DDL statements; never provider/user SQL.
    if db.in_transaction or db.execute('PRAGMA foreign_keys').fetchone()[0] != 1:
        raise ValueError('CONNECTION_STATE')
    db.execute('BEGIN IMMEDIATE')
    try:
        tables = {x[0] for x in db.execute("SELECT name FROM sqlite_schema WHERE type='table' AND name NOT LIKE 'sqlite_%'")}
        if 'schema_migration' not in tables:
            if tables:
                raise ValueError('UNKNOWN_SCHEMA')
            history = []
        else:
            history = db.execute('SELECT version,checksum FROM schema_migration ORDER BY version').fetchall()
            if not history or [x[0] for x in history] != list(range(1,len(history)+1)):
                raise ValueError('HISTORY_GAP')
            if len(history) > len(migrations):
                raise ValueError('NEWER_SCHEMA')
            if any(h != digest(migrations[v-1]) for v,h in history):
                raise ValueError('CHECKSUM_MISMATCH')
        if len(history) == len(migrations):
            db.commit()
            return 0
        if history and not backup_verified:
            raise ValueError('BACKUP_REQUIRED')
        # One atomic transaction for all pending local migrations.
        for v in range(len(history)+1,len(migrations)+1):
            sql=migrations[v-1]
            buf=''
            for char in sql:
                buf+=char
                if char==';' and sqlite3.complete_statement(buf):
                    db.execute(buf)
                    buf=''
            if buf.strip():
                raise ValueError('INCOMPLETE_SQL')
            db.execute('INSERT INTO schema_migration VALUES(?,?,?)',(v,digest(sql),STAMP))
        if db.execute('PRAGMA foreign_key_check').fetchall():
            raise ValueError('FK_FAILURE')
        db.commit()
        return len(migrations)-len(history)
    except BaseException:
        db.rollback()
        raise

def main():
    with tempfile.TemporaryDirectory() as td:
        db=sqlite3.connect(Path(td)/'meta.sqlite',isolation_level=None)
        db.execute('PRAGMA foreign_keys=ON')
        db.execute('PRAGMA journal_mode=WAL')
        db.execute('PRAGMA synchronous=FULL')
        results=[]
        def check(name, condition):
            assert condition,name
            results.append(name)
        def rejects(name, fn, expected):
            try: fn()
            except (ValueError, sqlite3.Error) as e:
                assert expected in str(e),(name,str(e))
                results.append(name)
            else: raise AssertionError(name)
        check('fresh',apply(db,[M1])==1)
        check('repeat',apply(db,[M1])==0)
        db.execute("INSERT INTO sample VALUES(1,'original')")
        rejects('checksum',lambda:apply(db,[M1+'\n']),'CHECKSUM_MISMATCH')
        rejects('newer',lambda:apply(db,[]),'NEWER_SCHEMA')
        rejects('backup-required',lambda:apply(db,[M1,M2]),'BACKUP_REQUIRED')
        bad=M2+"INSERT INTO sample_event VALUES(1,999);\n"
        rejects('failed-upgrade',lambda:apply(db,[M1,bad],backup_verified=True),'FOREIGN KEY')
        check('rollback-ddl-and-history',db.execute("SELECT count(*) FROM sqlite_schema WHERE name='sample_event'").fetchone()[0]==0 and db.execute('SELECT count(*) FROM schema_migration').fetchone()[0]==1)
        check('original-preserved',db.execute('SELECT value FROM sample').fetchone()==('original',))
        backup=sqlite3.connect(Path(td)/'backup.sqlite')
        db.backup(backup)
        check('backup-integrity',backup.execute('PRAGMA integrity_check').fetchone()==('ok',))
        check('upgrade',apply(db,[M1,M2],backup_verified=True)==1)
        check('upgrade-repeat',apply(db,[M1,M2])==0)
        check('foreign-keys',db.execute('PRAGMA foreign_key_check').fetchall()==[])
        check('integrity',db.execute('PRAGMA integrity_check').fetchone()==('ok',))
        check('backup-old-version',backup.execute('SELECT max(version) FROM schema_migration').fetchone()==(1,))
        other=sqlite3.connect(':memory:',isolation_level=None)
        other.execute('PRAGMA foreign_keys=ON')
        other.execute('CREATE TABLE rogue(id INTEGER)')
        rejects('unknown-schema',lambda:apply(other,[M1]),'UNKNOWN_SCHEMA')
        other.close(); backup.close(); db.close()
        print(f'SQLite {sqlite3.sqlite_version}: {len(results)}/{len(results)} checks passed: '+', '.join(results))

if __name__=='__main__': main()
