// Isolated NP03 design compatibility stress probe; not application code.
// No real data or external credentials. Exact prior SQLite lock and migrations.
use rusqlite::{Connection,Error,ErrorCode,backup::Backup,params};
use std::{path::Path,thread,time::{Duration,Instant},sync::{Arc,Barrier,atomic::{AtomicBool,AtomicUsize,Ordering}},io::{BufRead,BufReader,Write},process::{Command,Stdio}};
const NOW:&str="2026-12-12T00:00:00.000000Z";
const WRITERS:usize=4;
const COMMITS:usize=64;
fn open(p:&Path)->Connection{
 let c=Connection::open(p).unwrap();
 c.busy_timeout(Duration::from_secs(5)).unwrap();
 c.execute_batch("PRAGMA foreign_keys=ON; PRAGMA synchronous=FULL; PRAGMA wal_autocheckpoint=0;").unwrap();
 assert_eq!(c.query_row("PRAGMA foreign_keys",[],|r|r.get::<_,i64>(0)).unwrap(),1);
 assert_eq!(c.query_row("PRAGMA synchronous",[],|r|r.get::<_,i64>(0)).unwrap(),2);
 c
}
fn scalar(c:&Connection,s:&str)->i64{c.query_row(s,[],|r|r.get(0)).unwrap()}
fn insert(c:&Connection,id:&str){assert_eq!(c.execute("INSERT INTO source VALUES(?,'synthetic',NULL,'candidate')",params![id]).unwrap(),1);}
fn count(c:&Connection)->i64{scalar(c,"SELECT count(*) FROM source")}
fn integrity(c:&Connection){
 assert_eq!(c.query_row("PRAGMA integrity_check",[],|r|r.get::<_,String>(0)).unwrap(),"ok");
 assert!(!c.prepare("PRAGMA foreign_key_check").unwrap().exists([]).unwrap());
 assert_eq!(scalar(c,"SELECT count(*) FROM schema_migration"),7);
 assert_eq!(scalar(c,"SELECT count(*) FROM sqlite_schema WHERE type='table' AND name NOT LIKE 'sqlite_%'"),55);
}
fn checkpoint(c:&Connection,mode:&str)->(i64,i64,i64){
 assert!(matches!(mode,"PASSIVE"|"TRUNCATE"));
 c.query_row(&format!("PRAGMA wal_checkpoint({mode})"),[],|r|Ok((r.get(0)?,r.get(1)?,r.get(2)?))).unwrap()
}
fn is_busy(e:&Error)->bool{matches!(e,Error::SqliteFailure(x,_) if x.code==ErrorCode::DatabaseBusy)}
fn child(p:&Path,committed:bool){
 let c=open(p); c.execute_batch("BEGIN IMMEDIATE").unwrap();
 insert(&c,if committed{"kill-committed"}else{"kill-uncommitted"});
 if committed{c.execute_batch("COMMIT").unwrap();}
 println!("CHILD_READY");std::io::stdout().flush().unwrap();
 // Parent kills this process after the explicit barrier. CI timeout bounds failure.
 loop{thread::sleep(Duration::from_secs(1));}
}
fn kill_at_barrier(p:&Path,committed:bool){
 let mut ch=Command::new(std::env::current_exe().unwrap()).arg(if committed{"--child-committed"}else{"--child-uncommitted"}).arg(p).stdout(Stdio::piped()).spawn().unwrap();
 let mut line=String::new();BufReader::new(ch.stdout.take().unwrap()).read_line(&mut line).unwrap();
 if line.trim()!="CHILD_READY"{let _=ch.kill();let _=ch.wait();panic!("child failed before barrier");}
 ch.kill().unwrap();assert!(!ch.wait().unwrap().success());
}
fn main(){
 let args:Vec<String>=std::env::args().collect();
 if args.len()==3 && args[1].starts_with("--child-"){child(Path::new(&args[2]),args[1]=="--child-committed");return}
 assert_eq!(args.len(),2);
 let root=Path::new(&args[1]);let db=root.join("stress.sqlite");
 let c=open(&db);c.execute_batch("PRAGMA journal_mode=WAL; BEGIN IMMEDIATE").unwrap();
 for i in 1..=7{
  c.execute_batch(&std::fs::read_to_string(root.join(format!("{i}.sql"))).unwrap()).unwrap();
  let h=std::fs::read_to_string(root.join(format!("{i}.sha256"))).unwrap();
  c.execute("INSERT INTO schema_migration VALUES(?,?,?)",params![i,h,NOW]).unwrap();
  assert!(!c.is_autocommit());
 }
 c.execute_batch("COMMIT").unwrap();integrity(&c);
 let version:String=c.query_row("SELECT sqlite_version()",[],|r|r.get(0)).unwrap();
 let source:String=c.query_row("SELECT sqlite_source_id()",[],|r|r.get(0)).unwrap();
 assert_eq!(version,"3.54.1");println!("NP03_STRESS_LINKED {version} {source}");
 // Force actual writer contention, with first writer held until contender returns.
 c.execute_batch("BEGIN IMMEDIATE").unwrap();insert(&c,"held-writer");
 let contender=open(&db);contender.busy_timeout(Duration::from_millis(150)).unwrap();
 let started=Instant::now();let error=contender.execute_batch("BEGIN IMMEDIATE").unwrap_err();
 assert!(is_busy(&error));assert!(contender.is_autocommit());
 let elapsed=started.elapsed().as_millis();assert!(elapsed>=100&&elapsed<5000,"busy wait {elapsed}ms");
 c.execute_batch("ROLLBACK").unwrap();assert_eq!(count(&contender),0);
 contender.execute_batch("BEGIN IMMEDIATE").unwrap();insert(&contender,"post-timeout");contender.execute_batch("COMMIT").unwrap();
 drop(contender);println!("NP03_BUSY_TIMEOUT_PASS elapsed_ms={elapsed}");
 // Keep a real snapshot open while concurrent writers and a checkpointer run.
 let reader=open(&db);reader.execute_batch("BEGIN").unwrap();assert_eq!(count(&reader),1);
 let barrier=Arc::new(Barrier::new(WRITERS+2));let done=Arc::new(AtomicBool::new(false));let attempts=Arc::new(AtomicUsize::new(0));let busy=Arc::new(AtomicUsize::new(0));
 let mut writers=Vec::new();
 for w in 0..WRITERS{
  let db=db.clone();let b=barrier.clone();let busy=busy.clone();
  writers.push(thread::spawn(move||{
   let conn=open(&db);conn.busy_timeout(Duration::from_millis(250)).unwrap();b.wait();
   for j in 0..COMMITS{
    let id=format!("writer-{w}-{j}");let mut admitted=false;
    for _ in 0..20{
     match conn.execute_batch("BEGIN IMMEDIATE"){
      Ok(())=>{admitted=true;break},
      Err(e) if is_busy(&e)=>{busy.fetch_add(1,Ordering::Relaxed);thread::sleep(Duration::from_millis(5));},
      Err(e)=>panic!("unexpected admission error {e}")
     }
    }
    assert!(admitted,"bounded admission exhausted");insert(&conn,&id);
    if j%8==0{conn.execute_batch("SAVEPOINT speculative").unwrap();insert(&conn,&format!("rollback-{w}-{j}"));conn.execute_batch("ROLLBACK TO speculative; RELEASE speculative").unwrap();}
    conn.execute_batch("COMMIT").unwrap();
   }
  }));
 }
 let cp=thread::spawn({let db=db.clone();let b=barrier.clone();let done=done.clone();let attempts=attempts.clone();move||{
  let conn=open(&db);b.wait();
  loop{
   let (status,log,ckpt)=checkpoint(&conn,"PASSIVE");assert!(status==0||status==1);assert!(ckpt<=log||log<0);
   attempts.fetch_add(1,Ordering::Relaxed);
   if done.load(Ordering::Acquire){break}thread::sleep(Duration::from_millis(2));
  }
 }});
 barrier.wait();for w in writers{w.join().unwrap()}done.store(true,Ordering::Release);cp.join().unwrap();
 assert_eq!(count(&reader),1);let expected=(1+WRITERS*COMMITS) as i64;assert_eq!(count(&c),expected);
 assert_eq!(scalar(&c,"SELECT count(*) FROM source WHERE id LIKE 'rollback-%'"),0);
 assert!(attempts.load(Ordering::Relaxed)>0);
 let (status,log,ckpt)=checkpoint(&c,"PASSIVE");assert_eq!(status,0);assert!(log>ckpt&&log>0,"reader did not pin WAL: {log}/{ckpt}");
 reader.execute_batch("COMMIT").unwrap();drop(reader);
 assert_eq!(checkpoint(&c,"TRUNCATE"),(0,0,0));integrity(&c);
 println!("NP03_CONCURRENT_WAL_PASS committed={} rollback_absent={} checkpoint_attempts={} busy_retries={} pinned_wal_frames={}",WRITERS*COMMITS,WRITERS*(COMMITS/8),attempts.load(Ordering::Relaxed),busy.load(Ordering::Relaxed),log-ckpt);
 drop(c);
 // Exact post-crash logical outcomes: uncommitted work absent, committed work present.
 kill_at_barrier(&db,false);let c=open(&db);integrity(&c);assert_eq!(count(&c),expected);assert_eq!(scalar(&c,"SELECT count(*) FROM source WHERE id='kill-uncommitted'"),0);drop(c);
 kill_at_barrier(&db,true);let c=open(&db);integrity(&c);assert_eq!(count(&c),expected+1);assert_eq!(scalar(&c,"SELECT count(*) FROM source WHERE id='kill-committed'"),1);
 println!("NP03_PROCESS_DEATH_PASS precommit_absent postcommit_present");
 // Native online backup after writer quiescence. Full exact migrated schema.
 let mut backup=open(&root.join("stress-backup.sqlite"));
 Backup::new(&c,&mut backup).unwrap().run_to_completion(64,Duration::from_millis(10),None).unwrap();
 integrity(&backup);assert_eq!(count(&backup),expected+1);
 let ids=|conn:&Connection|{let mut stmt=conn.prepare("SELECT id FROM source ORDER BY id").unwrap();let v=stmt.query_map([],|r|r.get::<_,String>(0)).unwrap().collect::<Result<Vec<_>,_>>().unwrap();v};
 assert_eq!(ids(&backup),ids(&c));
 println!("NP03_STRESS_BACKUP_PASS rows={}",expected+1);
 println!("NP03_NATIVE_STRESS_PASS");
}
