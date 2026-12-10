"""Isolated durability design oracle; reduced catalog, synthetic bytes, no native acceptance."""
import hashlib
import os
import signal
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

POINTS = ('temp_write', 'file_fsync', 'install', 'dir_fsync', 'stage',
          'manifest', 'pointer', 'receipt', 'outbox', 'consume', 'before_commit', 'after_commit')
OLD, NEW = b'old synthetic observation', b'new synthetic observation'
def digest(b): return hashlib.sha256(b).hexdigest()
def db_at(root):
    db = sqlite3.connect(root/'catalog.sqlite', isolation_level=None)
    db.execute('PRAGMA journal_mode=WAL')
    db.execute('PRAGMA synchronous=FULL')
    db.execute('PRAGMA foreign_keys=ON')
    return db
def sync_dir(root):
    fd = os.open(root, os.O_DIRECTORY)
    try: os.fsync(fd)
    finally: os.close(fd)
def die(point, wanted):
    if point == wanted: os.kill(os.getpid(), signal.SIGKILL)
def install(root, payload, point=None):
    h = digest(payload); temp = root/(h+'.tmp'); final = root/h
    with temp.open('xb') as f:
        f.write(payload); f.flush(); die(point, 'temp_write')
        os.fsync(f.fileno()); die(point, 'file_fsync')
    os.link(temp, final); temp.unlink(); die(point, 'install')
    sync_dir(root); die(point, 'dir_fsync')
    return h
def setup(root):
    db = db_at(root)
    db.executescript('''CREATE TABLE manifest(generation INTEGER PRIMARY KEY, hash TEXT NOT NULL) STRICT;
CREATE TABLE pointer(id INTEGER PRIMARY KEY CHECK(id=1), generation INTEGER NOT NULL REFERENCES manifest(generation)) STRICT;
CREATE TABLE receipt(request TEXT PRIMARY KEY, generation INTEGER NOT NULL REFERENCES manifest(generation)) STRICT;
CREATE TABLE outbox(request TEXT PRIMARY KEY REFERENCES receipt(request)) STRICT;
CREATE TABLE stage(request TEXT PRIMARY KEY, hash TEXT NOT NULL, consumed INTEGER NOT NULL CHECK(consumed IN (0,1))) STRICT;''')
    h = install(root, OLD)
    db.execute('INSERT INTO manifest VALUES(1,?)', (h,))
    db.execute('INSERT INTO pointer VALUES(1,1)')
    db.execute("INSERT INTO receipt VALUES('a',1)")
    db.execute("INSERT INTO outbox VALUES('a')")
    db.close()
def worker(root, point):
    db = db_at(root); h = install(root, NEW, point)
    db.execute("INSERT INTO stage VALUES('b',?,0)", (h,)); die(point, 'stage')
    db.execute('BEGIN IMMEDIATE')
    db.execute('INSERT INTO manifest VALUES(2,?)', (h,)); die(point, 'manifest')
    assert db.execute('UPDATE pointer SET generation=2 WHERE generation=1').rowcount == 1
    die(point, 'pointer')
    db.execute("INSERT INTO receipt VALUES('b',2)"); die(point, 'receipt')
    db.execute("INSERT INTO outbox VALUES('b')"); die(point, 'outbox')
    db.execute("UPDATE stage SET consumed=1 WHERE request='b'"); die(point, 'consume')
    die(point, 'before_commit'); db.commit(); die(point, 'after_commit')
    raise AssertionError('unreached fault point')
def observe(root, point):
    db = db_at(root); committed = point == 'after_commit'; n = 2 if committed else 1
    assert db.execute('SELECT generation FROM pointer').fetchone() == (n,)
    assert all(db.execute('SELECT count(*) FROM '+t).fetchone() == (n,) for t in ('manifest','receipt','outbox'))
    assert digest((root/digest(OLD)).read_bytes()) == digest(OLD)
    staged = db.execute("SELECT consumed FROM stage WHERE request='b'").fetchone()
    assert staged == ((1,) if committed else (0,) if POINTS.index(point) >= POINTS.index('stage') else None)
    if committed: assert digest((root/digest(NEW)).read_bytes()) == digest(NEW)
    assert db.execute('PRAGMA integrity_check').fetchone() == ('ok',)
    assert not db.execute('PRAGMA foreign_key_check').fetchall()
    db.close()
def main():
    for p in POINTS:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td); setup(root)
            child = subprocess.run([sys.executable, __file__, '--worker', td, p], timeout=10)
            assert child.returncode == -signal.SIGKILL, (p,child.returncode)
            observe(root, p)
            print(p, 'PASS')
    print(f'{len(POINTS)}/{len(POINTS)} process-death checks, SQLite {sqlite3.sqlite_version}')
if __name__ == '__main__':
    if len(sys.argv)>1: worker(Path(sys.argv[2]),sys.argv[3])
    else: main()
