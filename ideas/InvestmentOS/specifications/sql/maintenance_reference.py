"""Reduced-parent SQLite test for exact maintenance-publication design DDL."""
from pathlib import Path
import sqlite3
SQL=Path(__file__).with_name('p1-maintenance-publication.sql').read_text()
BASE='''CREATE TABLE dataset(id TEXT PRIMARY KEY,scope_hash TEXT,generation INTEGER,active_manifest_id TEXT);
CREATE TABLE manifest(id TEXT PRIMARY KEY,dataset_id TEXT,generation INTEGER,parent_id TEXT,parent_generation INTEGER,logical_digest TEXT,UNIQUE(dataset_id,generation,id));
CREATE TABLE manifest_storage_state(manifest_id TEXT PRIMARY KEY,state TEXT);
CREATE TABLE physical_manifest_seal(manifest_id TEXT PRIMARY KEY);
CREATE TABLE manifest_file(manifest_id TEXT,file_hash TEXT);
CREATE TABLE physical_retention_hold(file_hash TEXT,kind TEXT,owner_id TEXT,state TEXT);
CREATE TABLE outbox(event_id TEXT PRIMARY KEY,event_type TEXT,entity_id TEXT,revision_id TEXT,payload_ref TEXT);
INSERT INTO dataset VALUES('d','scope',1,'m1');
INSERT INTO manifest VALUES('m1','d',1,NULL,NULL,'logical');
INSERT INTO manifest_storage_state VALUES('m1','available');
INSERT INTO physical_manifest_seal VALUES('m1');
INSERT INTO manifest_file VALUES('m1','old');'''
H='a'*64

def init():
    db=sqlite3.connect(':memory:',isolation_level=None);db.execute('PRAGMA foreign_keys=ON');db.executescript(BASE+SQL);return db

def begin(db,scope='scope',state='running'):
    db.execute('INSERT INTO maintenance_publication VALUES(?,?,?,?,?,?,?,?,?,?,?,?,NULL,NULL,NULL,NULL)',('job',scope,'key','{}',H,'d',1,'m1','logical','fence','2026-12-10T01:00:00.000000Z',state))
def hold(db,h): db.execute("INSERT INTO physical_retention_hold VALUES(?,'retention','job','active')",(h,))
def commit(db,logical='logical',holds=True,event_type='catalog.compacted',fail=False):
    db.execute('BEGIN IMMEDIATE')
    try:
        db.execute("INSERT INTO manifest VALUES('m2','d',2,'m1',1,?)",(logical,))
        db.execute("INSERT INTO manifest_storage_state VALUES('m2','available')")
        db.execute("INSERT INTO physical_manifest_seal VALUES('m2')")
        db.execute("INSERT INTO manifest_file VALUES('m2','new')")
        if holds:hold(db,'new')
        db.execute("UPDATE dataset SET generation=2,active_manifest_id='m2'")
        db.execute("INSERT INTO outbox VALUES('event',?,'d','m2','job')",(event_type,))
        db.execute("UPDATE maintenance_publication SET state='committed',result_manifest_id='m2',result_json='{}',result_hash=?,event_id='event' WHERE id='job'",(H,))
        db.execute("UPDATE physical_retention_hold SET state='released' WHERE owner_id='job'")
        if fail:raise ValueError('injected')
        db.commit()
    except BaseException:db.rollback();raise

def main():
    checks=[]
    def check(n,v):assert v,n;checks.append(n)
    def reject(n,fn):
        try:fn()
        except (sqlite3.IntegrityError,ValueError):checks.append(n)
        else:raise AssertionError(n)
    db=init();reject('wrong scope',lambda:begin(db,'other'));reject('direct terminal',lambda:begin(db,state='aborted'));begin(db);hold(db,'old')
    reject('identity immutable',lambda:db.execute("UPDATE maintenance_publication SET fence='new'"))
    reject('wrong digest',lambda:commit(db,logical='different'))
    reject('missing output hold',lambda:commit(db,holds=False))
    reject('wrong event',lambda:commit(db,event_type='ingest.committed'))
    reject('injected rollback',lambda:commit(db,fail=True))
    check('rollback complete',db.execute('SELECT generation FROM dataset').fetchone()==(1,) and db.execute('SELECT count(*) FROM outbox').fetchone()==(0,) and db.execute('SELECT state FROM maintenance_publication').fetchone()==('running',))
    commit(db);check('committed',db.execute('SELECT state,result_manifest_id FROM maintenance_publication').fetchone()==('committed','m2'))
    check('digest retained',db.execute('SELECT DISTINCT logical_digest FROM manifest').fetchall()==[('logical',)])
    check('holds released',db.execute("SELECT count(*) FROM physical_retention_hold WHERE state='active'").fetchone()==(0,))
    reject('terminal immutable',lambda:db.execute("UPDATE maintenance_publication SET state='aborted'"));reject('history immutable',lambda:db.execute('DELETE FROM maintenance_publication'))
    check('integrity',db.execute('PRAGMA integrity_check').fetchone()==('ok',) and not db.execute('PRAGMA foreign_key_check').fetchall());db.close()
    db=init();begin(db);reject('missing input hold',lambda:commit(db));db.execute("UPDATE maintenance_publication SET state='aborted'");check('abort no result',db.execute('SELECT state,result_manifest_id FROM maintenance_publication').fetchone()==('aborted',None));db.close()
    print(f'{len(checks)}/{len(checks)} reduced-parent checks, SQLite {sqlite3.sqlite_version}',checks)
if __name__=='__main__':main()
