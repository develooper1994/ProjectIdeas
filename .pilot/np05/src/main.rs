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
fn main(){
 // RFC 8785 examples, UTF-16 code-unit sort and escaped duplicate keys.
 let v:Value=serde_json::from_str(r#"{"numbers":[333333333.33333329,1E30,4.50,2e-3,0.000000000000000000000000001],"string":"€$\u000f\nA'B\"\\\\\"/","literals":[null,true,false]}"#).unwrap();
 let expected=r#"{"literals":[null,true,false],"numbers":[333333333.3333333,1e+30,4.5,0.002,1e-27],"string":"€$\u000f\nA'B\"\\\\\"/"}"#;
 assert_eq!(String::from_utf8(canonical(&v)).unwrap(),expected);
 let v=strict(r#"{"\uE000":3,"\ud83d\ude00":2,"A":1,"\t":0}"#).unwrap();
 assert_eq!(String::from_utf8(canonical(&v)).unwrap(),"{\"\\t\":0,\"A\":1,\"😀\":2,\"\u{e000}\":3}");
 for bad in [r#"{"x":1,"x":2}"#,r#"{"a":[{"x":1,"\u0078":2}]}"#,"9007199254740992","-9007199254740992","1.0","1e1",r#""\ud800""#,"{} {}"]{assert!(strict(bad).is_err(),"accepted {bad}")}
 for good in ["9007199254740991","-9007199254740991",r#"{"x":null,"y":0}"#]{assert!(strict(good).is_ok())}
 assert_eq!(digest(b"abc"),"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");
 println!("NP05_JCS_AND_STRICT_JSON_PASS");
 for s in ["0","1","-1","0.000000000000000001","1234567890123456789012345678","-1234567890.123456789012345678"]{assert!(decimal(s).is_some(),"rejected {s}")}
 for s in ["-0","+1","01","1.0","1e3",".1","0.","-","1_000","0.0000000000000000001","12345678901234567890123456789"]{assert!(decimal(s).is_none(),"accepted {s}")}
 assert_eq!(decimal("0.1").unwrap().checked_add(decimal("0.2").unwrap()).unwrap().normalize().to_string(),"0.3");
 assert!(Decimal::MAX.checked_add(Decimal::ONE).is_none());
 println!("NP05_DECIMAL_PASS");
 let t=instant("2024-02-29T00:00:00.123456Z").unwrap();assert_eq!(t.nanosecond(),123456000);
 for bad in ["2026-02-29T00:00:00.000000Z","2024-02-30T00:00:00.000000Z","2024-02-29T00:00:60.000000Z","2024-02-29T00:00:00Z","2024-02-29T00:00:00.1234567Z","2024-02-29T00:00:00.000000+00:00"]{assert!(instant(bad).is_none(),"accepted {bad}")}
 let namespace=Uuid::parse_str("9afce3f2-7322-5ef1-8509-7d4d5933af70").unwrap();
 let name=canonical(&json!(["instrument","fixture","ABC"]));
 let id=Uuid::new_v5(&namespace,&name);
 let independent=fs::read_to_string("uuid-expected.txt").unwrap();assert_eq!(id.to_string(),independent.trim());
 println!("NP05_TIME_UUID_PASS");
 let p1=read("p1.schema.json");let provider=read("provider-parameters.schema.json");
 let registry=jsonschema::Registry::new().add("https://investmentos.invalid/contracts/v1/p1.schema.json",p1).unwrap().add("https://investmentos.invalid/contracts/v1/provider-parameters.schema.json",provider).unwrap().prepare().unwrap();
 assert!(jsonschema::draft202012::options().offline().build(&json!({"$ref":"https://unregistered.invalid/schema"})).is_err());
 let mut count=0;
 for file in ["p1-result-types.json","p1-collector-export.json","provider-parameters.json"]{
  let f=read(file);
  for c in f["cases"].as_array().unwrap(){
   let provider=file=="provider-parameters.json";
   let base=c[if provider{"base"}else{"target"}].as_str().unwrap();
   let mut row=f["bases"][base].clone();
   for(k,v)in c["patch"].as_object().unwrap(){row.as_object_mut().unwrap().insert(k.clone(),v.clone());}
   let target=if provider{"https://investmentos.invalid/contracts/v1/provider-parameters.schema.json".to_string()}else{format!("https://investmentos.invalid/contracts/v1/p1.schema.json#/$defs/{base}")};
   let val=validator(&registry,&target);let actual=val.is_valid(&row);let expected=c["valid"].as_bool().unwrap();
   println!("SCHEMA_CASE {} {} expected={} actual={}",file,c["id"],expected,actual);
   assert_eq!(actual,expected,"schema mismatch {file} {}",c["id"]);
   count+=1;
  }
 }
 let pit=read("p1-pit.json");
 let val=validator(&registry,"https://investmentos.invalid/contracts/v1/p1.schema.json#/$defs/Observation");
 for row in pit["rows"].as_array().unwrap(){assert!(val.is_valid(row));let mut copy=row.clone();let expected=copy.as_object_mut().unwrap().remove("content_hash").unwrap();assert_eq!(digest(&canonical(&copy)),expected.as_str().unwrap());}
 println!("NP05_PIT_CONTENT_HASH_PASS");
 println!("NP05_SCHEMA_CASES_PASS {count}");
 println!("NP05_PARTIAL_PASS");
}
