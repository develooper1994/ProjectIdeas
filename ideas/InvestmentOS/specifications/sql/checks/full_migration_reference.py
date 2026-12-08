"""Design-only migration verification; never executes untrusted migration text."""
import hashlib
import sqlite3
import tempfile
from pathlib import Path
from migration_runner_reference import apply

ROOT = Path(__file__).resolve().parent.parent
SQL = ROOT / 'p1-metadata-schema.sql'
# Exact previously tested metadata schema, not a reconstructed sample.
M1 = SQL.read_text(encoding='utf-8')
assert hashlib.sha256(M1.encode()).hexdigest() == 'c9b1764b9d9c0c81b3597773d23b10b5871382cdd70863ee35c2465086bf36e3'
# Synthetic second migration, not the production budget migration.
M2 = 'CREATE TABLE migration_probe(id INTEGER PRIMARY KEY, source_id TEXT NOT NULL REFERENCES source(id)) STRICT;\n'

def main():
    checks=[]
    def check(name, value):
        assert value, name
        checks.append(name)
    with tempfile.TemporaryDirectory() as td:
        db=sqlite3.connect(Path(td)/'metadata.sqlite',isolation_level=None)
        db.execute('PRAGMA foreign_keys=ON')
        check('wal',db.execute('PRAGMA journal_mode=WAL').fetchone()==('wal',))
        db.execute('PRAGMA synchronous=FULL')
        check('full-sync',db.execute('PRAGMA synchronous').fetchone()==(2,))
        check('exact-schema-fresh',apply(db,[M1])==1)
        check('18-tables',db.execute("SELECT count(*) FROM sqlite_schema WHERE type='table' AND name NOT LIKE 'sqlite_%'").fetchone()==(18,))
        check('repeat-safe',apply(db,[M1])==0)
        db.execute("INSERT INTO source VALUES('s','root',NULL,'candidate')")
        backup=sqlite3.connect(Path(td)/'backup.sqlite')
        db.backup(backup)
        check('backup-original',backup.execute("SELECT id FROM source").fetchall()==[('s',)])
        try:
            apply(db,[M1,M2+"INSERT INTO migration_probe VALUES(1,'absent');\n"],backup_verified=True)
        except sqlite3.IntegrityError:
            checks.append('failed-upgrade')
        else: raise AssertionError('failed-upgrade')
        check('no-partial-ddl',db.execute("SELECT count(*) FROM sqlite_schema WHERE name='migration_probe'").fetchone()==(0,))
        check('no-partial-history',db.execute('SELECT version FROM schema_migration').fetchall()==[(1,)])
        check('source-preserved',db.execute('SELECT id FROM source').fetchall()==[('s',)])
        check('successful-upgrade',apply(db,[M1,M2],backup_verified=True)==1)
        check('repeat-upgrade',apply(db,[M1,M2],backup_verified=True)==0)
        check('integrity',db.execute('PRAGMA integrity_check').fetchone()==('ok',))
        check('fk',db.execute('PRAGMA foreign_key_check').fetchall()==[])
        check('backup-old-schema',backup.execute('SELECT version FROM schema_migration').fetchall()==[(1,)])
        db.close();backup.close()
    print(f'SQLite {sqlite3.sqlite_version}: {len(checks)}/{len(checks)} passed: '+', '.join(checks))
if __name__=='__main__': main()
