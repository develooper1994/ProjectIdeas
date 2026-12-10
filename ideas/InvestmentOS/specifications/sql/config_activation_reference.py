"""Reduced-parent SQL configuration activation reference; not full migration evidence."""
import sqlite3
from pathlib import Path
SQL=Path(__file__).with_name('p1-config-snapshots.sql').read_text()
BASE="""CREATE TABLE outbox(event_id TEXT PRIMARY KEY,event_type TEXT,payload_ref TEXT);
CREATE TABLE physical_rights_epoch(singleton INTEGER PRIMARY KEY CHECK(singleton=1),epoch INTEGER NOT NULL CHECK(epoch BETWEEN 1 AND 9007199254740991));
INSERT INTO physical_rights_epoch VALUES(1,1);
CREATE TRIGGER epoch_guard BEFORE UPDATE ON physical_rights_epoch WHEN NEW.epoch<>OLD.epoch+1 BEGIN SELECT RAISE(ABORT,'invalid epoch'); END;"""
A,B,C,D,E=[x*64 for x in 'abcde'];T='2026-12-10T00:00:00.000000Z'
def snapshot(db,h,g,kind='root',base=None,scope='scope'):
    db.execute('INSERT INTO config_snapshot VALUES(?,?,?,?,?,?,?)',(h,kind,g,base,scope,'{}',T))
def event(db,e,h,typ='config.activated'):db.execute('INSERT INTO outbox VALUES(?,?,?)',(e,typ,h))
def activate(db,h,g,e):
    if g==1:db.execute('INSERT INTO config_current VALUES(1,?,?,?)',(g,h,e))
    else:db.execute('UPDATE config_current SET generation=?,root_hash=?,event_id=? WHERE singleton=1',(g,h,e))
def main():
    db=sqlite3.connect(':memory:',isolation_level=None);db.execute('PRAGMA foreign_keys=ON');db.executescript(BASE+SQL);checks=[]
    def check(n,v):assert v,n;checks.append(n)
    def reject(n,f):
        try:f()
        except sqlite3.IntegrityError:checks.append(n)
        else:raise AssertionError(n)
    snapshot(db,A,1);reject('missing activation event',lambda:activate(db,A,1,'missing'));event(db,'e1',A);activate(db,A,1,'e1')
    check('initial epoch',db.execute('SELECT epoch FROM physical_rights_epoch').fetchone()==(2,))
    snapshot(db,B,1,'task',A,'task-scope');check('task no epoch',db.execute('SELECT epoch FROM physical_rights_epoch').fetchone()==(2,))
    reject('task generation mismatch',lambda:snapshot(db,C,2,'task',A));reject('duplicate root generation',lambda:snapshot(db,C,1));reject('snapshot immutable',lambda:db.execute('UPDATE config_snapshot SET body_json=\'{}\''))
    db.execute('BEGIN IMMEDIATE');snapshot(db,C,2);event(db,'e2',C);activate(db,C,2,'e2');db.rollback()
    check('activation rollback',db.execute('SELECT generation,root_hash FROM config_current').fetchone()==(1,A) and db.execute('SELECT epoch FROM physical_rights_epoch').fetchone()==(2,) and db.execute('SELECT count(*) FROM outbox').fetchone()==(1,))
    db.execute('BEGIN IMMEDIATE');snapshot(db,C,2);event(db,'e2',C);activate(db,C,2,'e2');db.commit()
    check('activation commit',db.execute('SELECT generation,root_hash FROM config_current').fetchone()==(2,C) and db.execute('SELECT epoch FROM physical_rights_epoch').fetchone()==(3,))
    reject('stale task',lambda:snapshot(db,D,1,'task',A));snapshot(db,D,2,'task',C);check('historical retained',db.execute('SELECT base_root_hash FROM config_snapshot WHERE hash=?',(B,)).fetchone()==(A,))
    snapshot(db,E,3,scope='other');event(db,'e3',E);reject('scope substitution',lambda:activate(db,E,3,'e3'));reject('generation rewind',lambda:activate(db,A,1,'e1'));reject('delete pointer',lambda:db.execute('DELETE FROM config_current'));reject('delete history',lambda:db.execute('DELETE FROM config_snapshot WHERE hash=?',(B,)))
    check('integrity',db.execute('PRAGMA integrity_check').fetchone()==('ok',) and not db.execute('PRAGMA foreign_key_check').fetchall());print(f'{len(checks)}/{len(checks)} reduced-parent activation cases; SQLite {sqlite3.sqlite_version}');db.close()
if __name__=='__main__':main()
