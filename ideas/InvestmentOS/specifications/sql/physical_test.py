import sqlite3, hashlib, tempfile
from pathlib import Path
p=Path(__file__).parent
# Reduced parent tables, same referenced column and unique-key contracts.
BASE='''CREATE TABLE ingest_request(key TEXT PRIMARY KEY,state TEXT NOT NULL,fence TEXT,lease_until TEXT) STRICT;
CREATE TABLE dataset(id TEXT PRIMARY KEY,scope_hash TEXT NOT NULL,active_manifest_id TEXT,generation INTEGER NOT NULL) STRICT;
CREATE TABLE manifest(id TEXT PRIMARY KEY,dataset_id TEXT NOT NULL REFERENCES dataset(id),generation INTEGER NOT NULL,descriptor_hash TEXT NOT NULL,logical_digest TEXT NOT NULL,UNIQUE(dataset_id,generation,id)) STRICT;'''
with tempfile.TemporaryDirectory() as d:
 db=sqlite3.connect(Path(d)/'test.sqlite',isolation_level=None)
 db.execute('PRAGMA foreign_keys=ON');db.execute('PRAGMA journal_mode=WAL');db.execute('PRAGMA synchronous=FULL');db.executescript(BASE+(p/'p1-physical-catalog.sql').read_text())
 n=0
 def check(v):
  global n
  assert v;n+=1
 def deny(q,a=()):
  try:db.execute(q,a)
  except sqlite3.IntegrityError:check(True)
  else:raise AssertionError(q)
 h='a'*64; h2='b'*64
 db.execute("INSERT INTO ingest_request VALUES('r','running','f','2026-01-02')")
 db.execute("INSERT INTO dataset VALUES('d','scope',NULL,0)")
 db.execute("INSERT INTO manifest VALUES('m','d',1,'mh','lh')")
 db.execute("INSERT INTO manifest VALUES('m2','d',2,'mh2','lh2')")
 def file(h):db.execute("INSERT INTO physical_file VALUES(?,100,2,'schema',2026,1,'2026-01-01','2026-02-01','verified')",(h,))
 file(h);file(h2)
 deny("INSERT INTO physical_stage VALUES('bad','r',?,'wrong','2026-01-02','active')",(h,))
 db.execute("INSERT INTO physical_stage VALUES('stage','r',?,'f','2026-01-02','active')",(h,))
 deny("UPDATE physical_file SET state='deleting' WHERE hash=?",(h,))
 deny("UPDATE dataset SET active_manifest_id='m',generation=1 WHERE id='d'")
 db.execute("INSERT INTO manifest_storage_state VALUES('m','building',1)")
 deny("UPDATE manifest_storage_state SET state='available',generation=2 WHERE manifest_id='m'")
 db.execute("INSERT INTO manifest_file VALUES('m',?)",(h,))
 db.execute("UPDATE manifest_storage_state SET state='available',generation=2 WHERE manifest_id='m'")
 db.execute("UPDATE physical_stage SET state='consumed' WHERE stage_id='stage'")
 db.execute("UPDATE dataset SET active_manifest_id='m',generation=1 WHERE id='d'")
 deny("INSERT INTO manifest_file VALUES('m',?)",(h2,))
 db.execute("INSERT INTO physical_snapshot VALUES('s','scope','2026-01-01','sh',1,0)")
 deny("UPDATE physical_snapshot SET sealed=1 WHERE id='s'")
 deny("INSERT INTO physical_snapshot_member VALUES('s','d',1,'m','bad','lh')")
 db.execute("INSERT INTO physical_snapshot_member VALUES('s','d',1,'m','mh','lh')")
 db.execute("UPDATE physical_snapshot SET sealed=1 WHERE id='s'")
 deny("UPDATE physical_snapshot_member SET logical_digest='bad'")
 deny("INSERT INTO physical_snapshot_lease VALUES('foreign','s','p','other','2026-01-01','2026-01-02','active')")
 db.execute("INSERT INTO physical_snapshot_lease VALUES('p','s','owner','scope','2026-01-01','2026-01-02','active')")
 db.execute("INSERT INTO physical_read_guard VALUES('g','p','boot','active')")
 db.execute("INSERT INTO manifest_storage_state VALUES('m2','building',1)")
 db.execute("INSERT INTO manifest_file VALUES('m2',?)",(h2,))
 db.execute("UPDATE manifest_storage_state SET state='available',generation=2 WHERE manifest_id='m2'")
 db.execute("UPDATE dataset SET active_manifest_id='m2',generation=2 WHERE id='d'")
 db.execute("UPDATE manifest_storage_state SET state='retired',generation=3 WHERE manifest_id='m'")
 deny("UPDATE physical_file SET state='deleting' WHERE hash=?",(h,))
 db.execute("UPDATE physical_snapshot_lease SET state='expired' WHERE pin_id='p'")
 deny("UPDATE physical_snapshot_lease SET state='active' WHERE pin_id='p'")
 deny("INSERT INTO physical_read_guard VALUES('g2','p','boot','active')")
 deny("UPDATE physical_file SET state='deleting' WHERE hash=?",(h,))
 db.execute("UPDATE physical_read_guard SET state='released' WHERE guard_id='g'")
 deny("INSERT INTO physical_snapshot_lease VALUES('new','s','owner','scope','2026-01-01','2026-01-02','active')")
 db.execute("UPDATE physical_file SET state='deleting' WHERE hash=?",(h,))
 db.execute("UPDATE physical_file SET state='deleted' WHERE hash=?",(h,))
 check(db.execute('SELECT state FROM physical_file WHERE hash=?',(h,)).fetchone()==('deleted',))
 deny("UPDATE physical_file SET state='verified' WHERE hash=?",(h,))
 deny("UPDATE physical_file SET state='deleting' WHERE hash=?",(h2,))
 deny("DELETE FROM physical_snapshot_lease WHERE pin_id='p'")
 check(db.execute('PRAGMA integrity_check').fetchone()==('ok',));check(not db.execute('PRAGMA foreign_key_check').fetchall())
 print('SQLite',sqlite3.sqlite_version,'checks',n)
for name in ('p1-physical-catalog.sql','physical_test.py'):
 b=(p/name).read_bytes();print(name,len(b),hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
