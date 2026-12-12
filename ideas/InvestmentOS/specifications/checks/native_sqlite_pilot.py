"""D0-A/NP03 disposable native SQLite probe. No product implementation or approval."""
import argparse
import hashlib
import json
import pathlib
import subprocess
import tempfile

CARGO = '''[package]
name = "investmentos-native-sqlite-pilot"
version = "0.0.0"
edition = "2024"
publish = false
[workspace]
resolver = "3"
[dependencies]
rusqlite = { version = "=0.43.0", default-features = false, features = ["bundled", "backup"] }
'''
RUST = r'''
use rusqlite::{Connection, backup::Backup, params};
use std::{fs, path::Path, time::Duration};
const NOW: &str = "2026-12-12T00:00:00.000000Z";
fn open(p: &Path) -> Connection {
    let c = Connection::open(p).unwrap();
    c.execute_batch("PRAGMA foreign_keys=ON; PRAGMA journal_mode=WAL; PRAGMA synchronous=FULL; PRAGMA busy_timeout=5000;").unwrap();
    assert_eq!(c.query_row("PRAGMA journal_mode", [], |r| r.get::<_,String>(0)).unwrap(), "wal");
    assert_eq!(c.query_row("PRAGMA synchronous", [], |r| r.get::<_,i64>(0)).unwrap(),2);
    assert_eq!(c.query_row("PRAGMA foreign_keys", [], |r| r.get::<_,i64>(0)).unwrap(),1);
    c
}
fn integrity(c: &Connection) {
    assert_eq!(c.query_row("PRAGMA integrity_check", [], |r| r.get::<_,String>(0)).unwrap(),"ok");
    assert!(!c.prepare("PRAGMA foreign_key_check").unwrap().exists([]).unwrap());
}
fn schema(c: &Connection) -> Vec<[Option<String>;4]> {
    let mut s=c.prepare("SELECT type,name,tbl_name,sql FROM main.sqlite_schema WHERE name NOT IN ('sqlite_stat1','sqlite_stat4') ORDER BY type COLLATE BINARY,name COLLATE BINARY,tbl_name COLLATE BINARY").unwrap();
    s.query_map([],|r| Ok([r.get(0)?,r.get(1)?,r.get(2)?,r.get(3)?])).unwrap().collect::<Result<Vec<_>,_>>().unwrap()
}
fn hex(s: &str) -> String { s.bytes().map(|b|format!("{b:02x}")).collect::<Vec<_>>().join("") }
fn dump(c: &Connection, i: usize) {
    for row in schema(c) {
        let parts=row.iter().map(|s| s.as_ref().map(|v|hex(v)).unwrap_or("-".to_string())).collect::<Vec<_>>();
        println!("SCHEMA\t{}\t{}",i,parts.join("\t"));
    }
}
fn step(c: &Connection, root: &Path, i: usize) {
    let sql=fs::read_to_string(root.join(format!("{i}.sql"))).unwrap();
    let hash=fs::read_to_string(root.join(format!("{i}.sha256"))).unwrap();
    c.execute_batch(&sql).unwrap();
    c.execute("INSERT INTO schema_migration VALUES(?,?,?)",params![i as i64,hash,NOW]).unwrap();
    assert!(!c.is_autocommit(),"migration escaped runner transaction");
}
fn apply(c: &Connection, root: &Path, start: usize, end: usize, emit: bool) {
    c.execute_batch("BEGIN IMMEDIATE").unwrap();
    for i in start..=end { step(c,root,i); if emit { dump(c,i); } }
    integrity(c); c.execute_batch("COMMIT").unwrap();
}
fn count(c: &Connection) -> i64 { c.query_row("SELECT count(*) FROM source",[],|r|r.get(0)).unwrap() }
fn main() {
    let args=std::env::args().collect::<Vec<_>>(); let root=Path::new(&args[1]);
    let db=root.join("fresh.sqlite"); let c=open(&db);
    let version=c.query_row("SELECT sqlite_version()",[],|r|r.get::<_,String>(0)).unwrap();
    let source=c.query_row("SELECT sqlite_source_id()",[],|r|r.get::<_,String>(0)).unwrap();
    println!("LINKED_SQLITE\t{version}\t{source}");
    let v=version.split('.').map(|x|x.parse::<u32>().unwrap()).collect::<Vec<_>>();
    assert!(v.as_slice() >= &[3,53,4]);
    apply(&c,root,1,7,true);
    assert_eq!(c.query_row("SELECT count(*) FROM sqlite_schema WHERE type='table' AND name NOT LIKE 'sqlite_%'",[],|r|r.get::<_,i64>(0)).unwrap(),55);
    assert_eq!(c.query_row("SELECT count(*) FROM schema_migration",[],|r|r.get::<_,i64>(0)).unwrap(),7);
    let other=open(&root.join("upgrade.sqlite")); apply(&other,root,1,6,false);
    other.execute("INSERT INTO source VALUES('native-probe','synthetic',NULL,'candidate')",[]).unwrap();
    let before=schema(&other); other.execute_batch("BEGIN IMMEDIATE").unwrap(); step(&other,root,7); other.execute_batch("ROLLBACK").unwrap();
    assert_eq!(schema(&other),before); assert_eq!(count(&other),1);
    assert_eq!(other.query_row("SELECT max(version) FROM schema_migration",[],|r|r.get::<_,i64>(0)).unwrap(),6);
    apply(&other,root,7,7,false); assert_eq!(schema(&other),schema(&c)); assert_eq!(count(&other),1);
    let reader=open(&db); reader.execute_batch("BEGIN").unwrap(); assert_eq!(count(&reader),0);
    c.execute("INSERT INTO source VALUES('native-probe','synthetic',NULL,'candidate')",[]).unwrap();
    assert_eq!(count(&reader),0); c.execute_batch("PRAGMA wal_checkpoint(PASSIVE)").unwrap();
    reader.execute_batch("COMMIT").unwrap(); assert_eq!(count(&reader),1);
    drop(reader); c.execute_batch("PRAGMA wal_checkpoint(TRUNCATE)").unwrap();
    let mut backup=open(&root.join("backup.sqlite"));
    Backup::new(&c,&mut backup).unwrap().run_to_completion(64,Duration::from_millis(10),None).unwrap();
    assert_eq!(schema(&backup),schema(&c)); assert_eq!(count(&backup),1); integrity(&backup); integrity(&other); integrity(&c);
    println!("NATIVE_SQLITE_ASSERTIONS_PASS");
}
'''


def sha(data):
    return hashlib.sha256(data).hexdigest()


def blob(data):
    return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()


def assemble(sql_dir, target):
    manifest = json.loads((sql_dir/'migration-reference-manifest.json').read_bytes())
    assert len(manifest['migrations']) == 7 and manifest['tables'] == 55
    files = {name: (sql_dir/name).read_bytes() for name in manifest['source_blobs']}
    for name, data in files.items():
        assert blob(data) == manifest['source_blobs'][name], name
    for i, migration in enumerate(manifest['migrations'], 1):
        assert migration['version'] == i
        parts = [files[name] for name in migration['files']]
        if i == 2:
            p = b'PRAGMA foreign_keys = ON;\nBEGIN IMMEDIATE;\n'
            assert parts[0].count(p) == 1 and parts[0].endswith(b'COMMIT;\n')
            parts[0] = parts[0].replace(p, b'', 1)[:-8]
        data = b''.join(parts)
        assert sha(data) == migration['sha256'], i
        (target/f'{i}.sql').write_bytes(data)
        (target/f'{i}.sha256').write_text(sha(data))
    return manifest


def fingerprints(output, manifest):
    rows = {i: [] for i in range(1, 8)}
    for line in output.splitlines():
        if line.startswith('SCHEMA\t'):
            _, index, *fields = line.split('\t')
            assert len(fields) == 4
            rows[int(index)].append([None if x == '-' else bytes.fromhex(x).decode() for x in fields])
    result = []
    for i, m in enumerate(manifest['migrations'], 1):
        assert rows[i], i
        actual = sha(json.dumps(rows[i], ensure_ascii=False, separators=(',', ':')).encode())
        result.append({'version': i, 'actual': actual, 'reference': m['schema_fingerprint'], 'match': actual == m['schema_fingerprint']})
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--assemble-only', action='store_true')
    args = parser.parse_args()
    sql_dir = pathlib.Path(__file__).resolve().parent.parent/'sql'
    with tempfile.TemporaryDirectory(prefix='investmentos-np03-') as tmp:
        root = pathlib.Path(tmp)
        manifest = assemble(sql_dir, root)
        print('ASSEMBLY_OK: 11 Git blobs, 7 SHA-256 checks', flush=True)
        if args.assemble_only:
            return
        project = root/'pilot'; project.mkdir(); (project/'src').mkdir()
        (project/'Cargo.toml').write_text(CARGO)
        (project/'src/main.rs').write_text(RUST)
        for command in (['rustc', '-Vv'], ['cargo', '--version'], ['cargo', 'generate-lockfile'], ['cargo', 'fetch', '--locked'], ['cargo', 'tree', '--locked', '--offline', '-e', 'features']):
            subprocess.run(command, cwd=project, check=True)
        lock = (project/'Cargo.lock').read_bytes()
        print('CARGO_LOCK_SHA256', sha(lock), '\nCARGO_LOCK_BEGIN\n'+lock.decode()+'CARGO_LOCK_END', flush=True)
        run = subprocess.run(['cargo', 'run', '--locked', '--offline', '--', str(root)], cwd=project, check=True, stdout=subprocess.PIPE, text=True)
        for line in run.stdout.splitlines():
            if not line.startswith('SCHEMA\t'):
                print(line)
        assert 'NATIVE_SQLITE_ASSERTIONS_PASS' in run.stdout.splitlines()
        result = fingerprints(run.stdout, manifest)
        print(json.dumps({'status': 'NP03_PARTIAL_PASS' if all(x['match'] for x in result) else 'FINGERPRINT_REVIEW_REQUIRED', 'fingerprints': result}, indent=2))
        assert all(x['match'] for x in result), 'Native fingerprint differs: review, do not overwrite reference'


if __name__ == '__main__':
    main()
