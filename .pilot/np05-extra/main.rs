// Disposable design compatibility probe. Not InvestmentOS implementation.
use serde::de::{self, Deserialize, Deserializer, Visitor, MapAccess, SeqAccess};
use serde_json::{Value, json};
use sha2::{Digest,Sha256};
use std::{fmt,fs};
use rust_decimal::Decimal;
use time::{OffsetDateTime,format_description::well_known::Rfc3339};
use uuid::Uuid;
const MAX:u64=9_007_199_254_740_991;
struct Strict(Value);
impl<'de> Deserialize<'de> for Strict {
 fn deserialize<D:Deserializer<'de>>(d:D)->Result<Self,D::Error>{
  struct V;
  impl<'de> Visitor<'de> for V {
   type Value=Strict;
   fn expecting(&self,f:&mut fmt::Formatter)->fmt::Result{write!(f,"strict canonical wire JSON")}
   fn visit_bool<E:de::Error>(self,x:bool)->Result<Strict,E>{Ok(Strict(json!(x)))}
   fn visit_i64<E:de::Error>(self,x:i64)->Result<Strict,E>{if x.unsigned_abs()>MAX{return Err(E::custom("unsafe integer"))}Ok(Strict(json!(x)))}
   fn visit_u64<E:de::Error>(self,x:u64)->Result<Strict,E>{if x>MAX{return Err(E::custom("unsafe integer"))}Ok(Strict(json!(x)))}
   fn visit_f64<E:de::Error>(self,_:f64)->Result<Strict,E>{Err(E::custom("wire numbers must be safe integers; use decimal strings"))}
   fn visit_str<E:de::Error>(self,x:&str)->Result<Strict,E>{Ok(Strict(json!(x)))}
   fn visit_string<E:de::Error>(self,x:String)->Result<Strict,E>{Ok(Strict(json!(x)))}
   fn visit_none<E:de::Error>(self)->Result<Strict,E>{Ok(Strict(Value::Null))}
   fn visit_unit<E:de::Error>(self)->Result<Strict,E>{Ok(Strict(Value::Null))}
   fn visit_seq<A:SeqAccess<'de>>(self,mut a:A)->Result<Strict,A::Error>{let mut v=Vec::new();while let Some(Strict(x))=a.next_element::<Strict>()?{v.push(x)}Ok(Strict(Value::Array(v)))}
   fn visit_map<A:MapAccess<'de>>(self,mut a:A)->Result<Strict,A::Error>{let mut m=serde_json::Map::new();while let Some((k,Strict(v)))=a.next_entry::<String,Strict>()?{if m.insert(k,v).is_some(){return Err(de::Error::custom("duplicate key"))}}Ok(Strict(Value::Object(m)))}
  }
  d.deserialize_any(V)
 }
}
fn strict(s:&str)->Result<Value,serde_json::Error>{serde_json::from_str::<Strict>(s).map(|x|x.0)}
fn read(s:&str)->Value{strict(&fs::read_to_string(s).unwrap()).unwrap()}
fn canonical(v:&Value)->Vec<u8>{serde_json_canonicalizer::to_vec(v).unwrap()}
fn digest(b:&[u8])->String{Sha256::digest(b).iter().map(|byte|format!("{byte:02x}")).collect::<Vec<_>>().join("")}
fn decimal(s:&str)->Option<Decimal>{
 let u=s.strip_prefix('-').unwrap_or(s);
 let (a,b)=u.split_once('.').unwrap_or((u,""));
 if a.is_empty()||!a.bytes().all(|c|c.is_ascii_digit())||(a.len()>1&&a.starts_with('0'))||!b.bytes().all(|c|c.is_ascii_digit())||b.len()>18||s.ends_with('.')||(!b.is_empty()&&b.ends_with('0'))||s=="-0"{return None}
 let digits=format!("{a}{b}");if digits.trim_start_matches('0').len()>28{return None}
 let x=Decimal::from_str_exact(s).ok()?;if x.normalize().to_string()!=s{return None}Some(x)
}
fn instant(s:&str)->Option<OffsetDateTime>{
 let a=s.as_bytes();if a.len()!=27||a[4]!=b'-'||a[7]!=b'-'||a[10]!=b'T'||a[13]!=b':'||a[16]!=b':'||a[19]!=b'.'||a[26]!=b'Z'{return None}
 if !a.iter().enumerate().all(|(i,c)|[4,7,10,13,16,19,26].contains(&i)||c.is_ascii_digit()){return None}
 if &s[17..19]>"59"{return None}
 OffsetDateTime::parse(s,&Rfc3339).ok()
}
fn validator(registry:&jsonschema::Registry,target:&str)->jsonschema::Validator{
 jsonschema::draft202012::options().offline().with_registry(registry).should_validate_formats(true).build(&json!({"$ref":target})).unwrap()
}

fn patch(v:&Value,p:&Value)->Value{let mut a=v.clone();for(k,x)in p.as_object().unwrap(){a.as_object_mut().unwrap().insert(k.clone(),x.clone());}a}
fn row_hash(v:&Value)->String{let mut a=v.clone();a.as_object_mut().unwrap().remove("content_hash");digest(&canonical(&a))}
fn seal(m:&mut Value){m["content_hash"]=json!(row_hash(m))}
fn rebind(m:&Value,s:&[u8],over:Value)->Value{
 let mut a=m.clone();a["byte_count"]=json!(s.len());a["records_hash"]=json!(digest(s));a=patch(&a,&over);seal(&mut a);a
}
fn verify(m:&Value,s:&[u8])->&'static str{
 if m["content_hash"].as_str()!=Some(row_hash(m).as_str()){return "MANIFEST_HASH"}
 if m["byte_count"].as_u64()!=Some(s.len() as u64){return "BYTE_COUNT"}
 if m["records_hash"].as_str()!=Some(digest(s).as_str()){return "STREAM_HASH"}
 if !s.ends_with(b"\n"){return "FRAMING"}
 let lines=s[..s.len()-1].split(|b|*b==b'\n').collect::<Vec<_>>();
 if m["record_count"].as_u64()!=Some(lines.len() as u64){return "ROW_COUNT"}
 for line in lines {
  let Ok(t)=std::str::from_utf8(line) else{return "RECORD_PARSE"};
  let Ok(v)=strict(t) else{return "RECORD_PARSE"};
  if canonical(&v)!=line{return "NONCANONICAL"}
  if v["content_hash"].as_str()!=Some(row_hash(&v).as_str()){return "RECORD_HASH"}
 }
 "OK"
}
fn cap(g:&Value,q:&Value,rights:&str)->&'static str{
 for k in ["grant_id","principal_id","task_id","scope","action","resource"]{if g[k]!=q[k]{return "FORBIDDEN"}}
 let now=q["now"].as_str().unwrap();
 if g["policy_snapshot_hash"]!=q["effective_policy_hash"]||!g["revoked_at"].is_null()||now<g["issued_at"].as_str().unwrap()||now>=g["expires_at"].as_str().unwrap(){return "FORBIDDEN"}
 if rights!="ALLOW"{return "RIGHTS_DENIED"}
 for k in ["calls","bytes","runtime_ms","cost_minor","tokens"]{if q["requested_budget"][k].as_u64().unwrap()>g["budget"][k].as_u64().unwrap(){return "BUDGET_EXHAUSTED"}}
 "ALLOW"
}
fn config(reg:&Value,sparse:&jsonschema::Validator,full:&jsonschema::Validator,op:&Value,task:&Value,scope:&str,generation:u64,base:Option<&str>)->Result<Value,&'static str>{
 if !sparse.is_valid(op)||!sparse.is_valid(task)||generation==0||generation>MAX{return Err("INVALID_ARGUMENT")}
 if base.is_none()&&!task.as_object().unwrap().is_empty(){return Err("INVALID_ARGUMENT")}
 if let Some(s)=base{if s.len()!=64||!s.bytes().all(|b|b.is_ascii_digit()||(b'a'..=b'f').contains(&b)){return Err("INVALID_ARGUMENT")}}
 let mut values=serde_json::Map::new();let mut provenance=serde_json::Map::new();
 for e in reg["entries"].as_array().unwrap(){
  let k=e["key"].as_str().unwrap();let o=op.get(k);let t=task.get(k);
  let mut v=o.unwrap_or(&e["default"]);let mut winner=if o.is_some(){"operator"}else{"default"};
  if let Some(x)=t{if e["change"]!="task"||x.as_u64().unwrap()>v.as_u64().unwrap(){return Err("FORBIDDEN")}v=x;winner="task"}
  values.insert(k.into(),v.clone());provenance.insert(k.into(),json!({"winner":winner,"operator":o.is_some(),"task":t.is_some()}));
 }
 let values=Value::Object(values);
 if values["source.paid_enabled"]==true&&values["source.live_enabled"]!=true{return Err("INVALID_ARGUMENT")}
 assert!(full.is_valid(&values));
 let mut body=json!({"schema_version":"1.0.0","kind":if base.is_none(){"root"}else{"task"},"base_root_hash":base,"registry_hash":digest(&canonical(reg)),"scope_hash":scope,"base_generation":generation,"operator_hash":digest(&canonical(op)),"task_hash":digest(&canonical(task)),"values":values,"provenance":provenance});
 seal(&mut body);Ok(body)
}
fn main(){
 let names=["p0","p1","provider-parameters","config"];
 let mut registry=jsonschema::Registry::new();
 for n in names {registry=registry.add(format!("https://investmentos.invalid/contracts/v1/{n}.schema.json"),read(&format!("{n}.schema.json"))).unwrap();}
 let registry=registry.prepare().unwrap();
 let root="https://investmentos.invalid/contracts/v1";
 let gval=validator(&registry,&format!("{root}/p0.schema.json#/$defs/CapabilityGrant"));
 let qval=validator(&registry,&format!("{root}/p0.schema.json#/$defs/CapabilityRequest"));
 let f=read("p0-capability.json");let mut count=0;
 for c in f["cases"].as_array().unwrap(){
  let g=patch(&f["grant"],&c["grant_patch"]);let q=patch(&f["request"],&c["request_patch"]);
  assert!(gval.is_valid(&g)&&qval.is_valid(&q),"{}",c["id"]);
  let actual=cap(&g,&q,c["rights"].as_str().unwrap());assert_eq!(actual,c["expected"].as_str().unwrap());
  println!("CAP_CASE {} {}",c["id"],actual);count+=1;
 }
 assert_eq!(count,10);println!("NP05_CAPABILITY_REFERENCE_PASS {count}");
 let f=read("collector-integrity.json");let m=&f["manifest"];let s=f["records_jsonl"].as_str().unwrap();let mut count=0;
 for c in f["expected_cases"].as_array().unwrap(){
  let id=c["id"].as_str().unwrap();let (manifest,bytes)=match id{
   "OK"=>(m.clone(),s.as_bytes().to_vec()),
   "MANIFEST"=>(patch(m,&json!({"record_count":2})),s.as_bytes().to_vec()),
   "TRUNCATE"=>(m.clone(),s.as_bytes()[..s.len()-1].to_vec()),
   "ALTER"=>(m.clone(),s.replace("\"100\"","\"101\"").into_bytes()),
   "COUNT"=>(rebind(m,s.as_bytes(),json!({"record_count":2})),s.as_bytes().to_vec()),
   "NO_LF"=>{let b=s.as_bytes()[..s.len()-1].to_vec();(rebind(m,&b,json!({})),b)},
   "RECORD_HASH"=>{let b=s.replace("\"100\"","\"101\"").into_bytes();(rebind(m,&b,json!({})),b)},
   "DUP_KEY"=>{let b=format!("{{\"record_key\":\"duplicate\",{}",&s[1..]).into_bytes();(rebind(m,&b,json!({})),b)},
   "NONCANONICAL"=>{let b=s.replacen(":",": ",1).into_bytes();(rebind(m,&b,json!({})),b)},
   "BLANK_LINE"=>{let b=format!("{s}\n").into_bytes();(rebind(m,&b,json!({"record_count":2})),b)},
   "BAD_UTF8"=>{let mut b=s.as_bytes().to_vec();let i=s.find("row-1").unwrap();b[i]=255;(rebind(m,&b,json!({})),b)},
   _=>panic!("unknown fixture {id}")
  };
  let actual=verify(&manifest,&bytes);assert_eq!(actual,c["expected"].as_str().unwrap(),"{id}");println!("COLLECTOR_CASE {id} {actual}");count+=1;
 }
 assert_eq!(count,11);println!("NP05_COLLECTOR_REFERENCE_PASS {count}");
 let reg=read("config-registry.json");let sparse=validator(&registry,&format!("{root}/config.schema.json"));let full=validator(&registry,&format!("{root}/config.schema.json#/$defs/EffectiveValues"));
 let zero=json!({});let cfg=|o:&Value,t:&Value,scope:&str,g:u64,b:Option<&str>|config(&reg,&sparse,&full,o,t,scope,g,b);
 let base=cfg(&zero,&zero,"synthetic",1,None).unwrap();let h=base["content_hash"].as_str().unwrap();
 assert_eq!(h,"55b74883e3794e43d8a13a7c127a365e9689224f741e349942221a84388390ec");assert_eq!(base["values"].as_object().unwrap().len(),24);
 assert_eq!(base["values"]["source.live_enabled"],false);assert_eq!(base["values"]["source.paid_enabled"],false);
 assert_eq!(base,cfg(&zero,&zero,"synthetic",1,None).unwrap());
 let mut n=0;for (o,t,expected) in [
 (json!({"storage.page_size":500}),json!({"storage.page_size":501}),"FORBIDDEN"),
 (json!({"unknown":1}),zero.clone(),"INVALID_ARGUMENT"),
 (json!({"source.deadline_ms":-1}),zero.clone(),"INVALID_ARGUMENT"),
 (json!({"storage.page_size":true}),zero.clone(),"INVALID_ARGUMENT"),
 (json!({"storage.page_size":1001}),zero.clone(),"INVALID_ARGUMENT"),
 (json!({"storage.metadata.backend":"postgres"}),zero.clone(),"INVALID_ARGUMENT"),
 (zero.clone(),json!({"source.live_enabled":true}),"FORBIDDEN"),
 (zero.clone(),json!({"storage.writer_queue":64}),"FORBIDDEN"),
 (json!({"edge.telemetry_enabled":true}),zero.clone(),"INVALID_ARGUMENT"),
 (json!({"source.paid_enabled":true}),zero.clone(),"INVALID_ARGUMENT"),
 (json!({"storage.emergency_min_bytes":0}),zero.clone(),"INVALID_ARGUMENT"),
 (json!({"storage.scrub_max_age_seconds":604801}),zero.clone(),"INVALID_ARGUMENT")]{
  assert_eq!(cfg(&o,&t,"synthetic",1,Some(h)).unwrap_err(),expected);n+=1;
 }
 assert!(strict(r#"{"storage.page_size":10.0}"#).is_err());assert!(strict(r#"{"storage.page_size":5,"storage.page_size":6}"#).is_err());
 assert_eq!(cfg(&zero,&zero,"synthetic",0,None).unwrap_err(),"INVALID_ARGUMENT");
 assert_eq!(cfg(&zero,&zero,"synthetic",1,Some("bad")).unwrap_err(),"INVALID_ARGUMENT");
 assert_eq!(cfg(&zero,&json!({"storage.page_size":10}),"synthetic",1,None).unwrap_err(),"INVALID_ARGUMENT");
 assert_ne!(cfg(&zero,&zero,"other",1,None).unwrap()["content_hash"],h);
 assert_ne!(cfg(&zero,&zero,"synthetic",2,None).unwrap()["content_hash"],h);
 assert_ne!(cfg(&json!({"storage.page_size":1000}),&zero,"synthetic",1,None).unwrap()["content_hash"],h);
 assert_ne!(cfg(&zero,&zero,"synthetic",1,Some(h)).unwrap()["content_hash"],h);
 let narrow=cfg(&json!({"storage.page_size":500}),&json!({"storage.page_size":100}),"synthetic",1,Some(h)).unwrap();
 assert_eq!(narrow["values"]["storage.page_size"],100);
 assert_eq!(narrow["provenance"]["storage.page_size"],json!({"winner":"task","operator":true,"task":true}));
 assert_eq!(cfg(&json!({"source.paid_enabled":true,"source.live_enabled":true}),&zero,"synthetic",1,None).unwrap()["values"]["source.paid_enabled"],true);
 println!("NP05_CONFIG_REFERENCE_PASS default_hash={h} schema_keys=24 explicit_rejections={n}");
 let f=read("p1-pit.json");let qval=validator(&registry,&format!("{root}/p1.schema.json#/$defs/QuerySpec"));let oval=validator(&registry,&format!("{root}/p1.schema.json#/$defs/Observation"));let rval=validator(&registry,&format!("{root}/p1.schema.json#/$defs/RightsPolicy"));
 let mut n=0;for c in f["cases"].as_array().unwrap(){
  let q=&c["query"];assert!(qval.is_valid(q));let cutoff=q["as_of"].as_str().unwrap();let mut latest=std::collections::BTreeMap::<String,&Value>::new();
  for r in f["rows"].as_array().unwrap(){
   assert!(oval.is_valid(r));assert_eq!(r["content_hash"].as_str().unwrap(),row_hash(r));
   if r["scope"]!=q["scope"]||!q["ids"].as_array().unwrap().contains(&r["series_id"])||r["valid_from"].as_str().unwrap()>=q["valid_to"].as_str().unwrap()||r["valid_to"].as_str().unwrap()<=q["valid_from"].as_str().unwrap(){continue}
   let time=if q["knowledge_mode"]=="LOCAL_KNOWN"{r["accepted_at"].as_str()}else{r["available"]["latest"].as_str()};
   if !time.is_some_and(|t|t<=cutoff){continue}
   let k=format!("{}|{}",r["source_id"].as_str().unwrap(),r["id"].as_str().unwrap());
   if latest.get(&k).is_none_or(|old|old["source_revision_order"].as_u64()<r["source_revision_order"].as_u64()){latest.insert(k,r);}
  }
  let values=Value::Array(latest.values().map(|r|r["decimal_value"].clone()).collect());assert_eq!(values,c["expected_values"],"{}",c["id"]);n+=1;println!("PIT_CASE {} {}",c["id"],values);
 }
 assert_eq!(n,8);
 let mut neg=0;for c in f["negative_cases"].as_array().unwrap(){
  match c["target"].as_str().unwrap(){
   "Observation"=>{let v=patch(&f["rows"][0],&c["mutation"]);assert!(!oval.is_valid(&v));},
   "QuerySpec"=>{let v=patch(&f["cases"][0]["query"],&c["mutation"]);assert!(!qval.is_valid(&v)||v["valid_from"].as_str().unwrap()>=v["valid_to"].as_str().unwrap());},
   "RightsPolicy"=>{let v=&f["rights"][0];assert!(rval.is_valid(v));let op=c["operation"].as_str().unwrap();assert_ne!(v["operations"][op],"ALLOW");},
   _=>panic!("unknown PIT fixture"),
  }neg+=1;
 }
 assert_eq!(neg,7);println!("NP05_PIT_REFERENCE_PASS positive={n} negative={neg}");
 println!("NP05_EXTENDED_REFERENCE_PASS");
}
