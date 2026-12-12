// Disposable NP04 logical compatibility probe. No application code or live data.
use arrow::{array::*,buffer::{NullBuffer,OffsetBuffer,ScalarBuffer},datatypes::{DataType,Field,TimeUnit,Schema},record_batch::RecordBatch};
use parquet::{arrow::{ArrowWriter,arrow_reader::ParquetRecordBatchReaderBuilder},basic::{Compression,ZstdLevel},file::properties::{WriterProperties,WriterVersion}};
use serde_json::{Value,json};
use sha2::{Digest,Sha256};
use std::{collections::BTreeMap,fs::{self,File},path::Path,sync::Arc};
use time::{OffsetDateTime,format_description::well_known::Rfc3339};
fn canonical(v:&Value)->Vec<u8>{serde_json_canonicalizer::to_vec(v).unwrap()}
fn hash(b:&[u8])->String{Sha256::digest(b).iter().map(|x|format!("{x:02x}")).collect::<Vec<_>>().join("")}
fn row_hash(v:&Value)->String{let mut row=v.clone();row.as_object_mut().unwrap().remove("content_hash");hash(&canonical(&row))}
fn logical(rows:&[Value],dedup_ingest:bool)->Result<String,String>{
 let mut sorted=BTreeMap::<String,Vec<u8>>::new();
 for r in rows {
  if r["content_hash"].as_str()!=Some(row_hash(r).as_str()){return Err("invalid row hash".into())}
  let id=r["revision_id"].as_str().ok_or("missing revision_id")?.to_owned();let bytes=canonical(r);
  if let Some(old)=sorted.get(&id){if old!=&bytes{return Err("divergent revision".into())}if !dedup_ingest{return Err("duplicate persisted revision".into())}}
  sorted.insert(id,bytes);
 }
 let mut h=Sha256::new();for bytes in sorted.values(){h.update(bytes);h.update(b"\n");}
 Ok(h.finalize().iter().map(|b|format!("{b:02x}")).collect::<Vec<_>>().join(""))
}
fn field(name:&str,t:&str,nullable:bool)->Field{
 let kind=match t {
  "utf8"=>DataType::Utf8,"int64"=>DataType::Int64,
  "timestamp_us_utc"=>DataType::Timestamp(TimeUnit::Microsecond,Some("UTC".into())),
  _ if t.starts_with("struct{")=>{
   let fields=t[7..t.len()-1].split(',').map(|part|{
    let (n,ty)=part.split_once(':').unwrap();
    Arc::new(field(n,ty.trim_end_matches('?'),ty.ends_with('?')))
   }).collect::<Vec<_>>();
   DataType::Struct(fields.into())
  },
  _ if t.starts_with("list<")=>DataType::List(Arc::new(field("item",&t[5..t.len()-1],false))),
  _=>panic!("unsupported descriptor {t}")
 };
 Field::new(name,kind,nullable)
}
fn timestamp(v:&Value)->i64{
 let s=v.as_str().unwrap();let t=OffsetDateTime::parse(s,&Rfc3339).unwrap();
 assert_eq!(t.unix_timestamp_nanos()%1000,0);
 assert!(s.ends_with('Z'));i64::try_from(t.unix_timestamp_nanos()/1000).unwrap()
}
fn timestamp_json(us:i64)->Value{
 let t=OffsetDateTime::from_unix_timestamp_nanos(i128::from(us)*1000).unwrap();
 json!(format!("{:04}-{:02}-{:02}T{:02}:{:02}:{:02}.{:06}Z",t.year(),u8::from(t.month()),t.day(),t.hour(),t.minute(),t.second(),t.microsecond()))
}
fn default_value(dt:&DataType)->Value{match dt{
 DataType::Utf8=>json!("masked"),DataType::Int64=>json!(0),
 DataType::Timestamp(_,_)=>json!("1970-01-01T00:00:00.000000Z"),
 DataType::Struct(fs)=>Value::Object(fs.iter().map(|f|(f.name().to_owned(),if f.is_nullable(){Value::Null}else{default_value(f.data_type())})).collect()),
 DataType::List(_)=>json!([]),_=>panic!("unsupported default")
}}
fn encode(f:&Field,values:&[Value])->ArrayRef{
 assert!(f.is_nullable()||values.iter().all(|v|!v.is_null()));
 match f.data_type(){
  DataType::Utf8=>Arc::new(StringArray::from(values.iter().map(|v|if v.is_null(){None}else{Some(v.as_str().unwrap())}).collect::<Vec<Option<&str>>>())),
  DataType::Int64=>Arc::new(Int64Array::from(values.iter().map(|v|if v.is_null(){None}else{Some(v.as_i64().unwrap())}).collect::<Vec<Option<i64>>>())),
  DataType::Timestamp(TimeUnit::Microsecond,_)=>Arc::new(TimestampMicrosecondArray::from(values.iter().map(|v|if v.is_null(){None}else{Some(timestamp(v))}).collect::<Vec<Option<i64>>>()).with_timezone("UTC")),
  DataType::Struct(fields)=>{
   let children=fields.iter().map(|child|{
    let vals=values.iter().map(|v|if v.is_null(){if child.is_nullable(){Value::Null}else{default_value(child.data_type())}}else{v.get(child.name()).expect("missing child").clone()}).collect::<Vec<_>>();
    encode(child,&vals)
   }).collect();
   Arc::new(StructArray::new(fields.clone(),children,Some(NullBuffer::from(values.iter().map(|v|!v.is_null()).collect::<Vec<_>>()))))
  },
  DataType::List(item)=>{
   let mut flat=Vec::new();let mut offsets=vec![0i32];
   for v in values{if !v.is_null(){flat.extend(v.as_array().unwrap().iter().cloned());}offsets.push(i32::try_from(flat.len()).unwrap());}
   Arc::new(ListArray::new(item.clone(),OffsetBuffer::new(ScalarBuffer::from(offsets)),encode(item,&flat),Some(NullBuffer::from(values.iter().map(|v|!v.is_null()).collect::<Vec<_>>()))))
  },
  _=>panic!("unsupported encoding")
 }
}
fn decode(f:&Field,a:&dyn Array,i:usize)->Value{
 assert_eq!(a.data_type(),f.data_type());
 if a.is_null(i){assert!(f.is_nullable());return Value::Null}
 match f.data_type(){
  DataType::Utf8=>json!(a.as_any().downcast_ref::<StringArray>().unwrap().value(i)),
  DataType::Int64=>json!(a.as_any().downcast_ref::<Int64Array>().unwrap().value(i)),
  DataType::Timestamp(TimeUnit::Microsecond,_)=>timestamp_json(a.as_any().downcast_ref::<TimestampMicrosecondArray>().unwrap().value(i)),
  DataType::Struct(fields)=>{let a=a.as_any().downcast_ref::<StructArray>().unwrap();Value::Object(fields.iter().enumerate().map(|(j,f)|(f.name().to_owned(),decode(f,a.column(j).as_ref(),i))).collect())},
  DataType::List(item)=>{let a=a.as_any().downcast_ref::<ListArray>().unwrap().value(i);Value::Array((0..a.len()).map(|j|decode(item,a.as_ref(),j)).collect())},
  _=>panic!("unsupported decoding")
 }
}
fn batch(schema:Arc<Schema>,rows:&[Value])->RecordBatch{
 for r in rows{assert_eq!(r.as_object().unwrap().len(),schema.fields().len());}
 let cols=schema.fields().iter().map(|f|encode(f,&rows.iter().map(|r|r.get(f.name()).unwrap().clone()).collect::<Vec<_>>())).collect();
 RecordBatch::try_new(schema,cols).unwrap()
}
fn write(p:&str,b:&RecordBatch,zstd:bool){
 let props=WriterProperties::builder().set_writer_version(WriterVersion::PARQUET_2_0)
 .set_compression(if zstd{Compression::ZSTD(ZstdLevel::try_new(3).unwrap())}else{Compression::UNCOMPRESSED})
 .set_dictionary_enabled(false).set_max_row_group_size(65536).build();
 let mut w=ArrowWriter::try_new(File::create(p).unwrap(),b.schema(),Some(props)).unwrap();w.write(b).unwrap();w.close().unwrap();
}
fn read_checked(p:&str,schema:&Schema)->Result<Vec<Value>,String>{
 let b=ParquetRecordBatchReaderBuilder::try_new(File::open(p).map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
 if b.schema().as_ref()!=schema{return Err("descriptor mismatch".into())}
 let mut rows=Vec::new();
 for batch in b.build().map_err(|e|e.to_string())?{
  let b=batch.map_err(|e|e.to_string())?;
  if b.schema().as_ref()!=schema{return Err("batch descriptor mismatch".into())}
  for i in 0..b.num_rows(){rows.push(Value::Object(schema.fields().iter().enumerate().map(|(j,f)|(f.name().to_owned(),decode(f,b.column(j).as_ref(),i))).collect()));}
 }
 if rows.is_empty(){return Err("empty physical file".into())}
 logical(&rows,false)?;Ok(rows)
}
fn main(){
 let descriptor:Value=serde_json::from_slice(&fs::read("observation-physical-layout.json").unwrap()).unwrap();
 let mut normative=descriptor.clone();normative.as_object_mut().unwrap().remove("notes");
 assert_eq!(hash(&canonical(&normative)),fs::read_to_string("descriptor-expected.txt").unwrap().trim());
 let schema=Arc::new(Schema::new(descriptor["arrow_fields"].as_array().unwrap().iter().map(|v|field(v["name"].as_str().unwrap(),v["type"].as_str().unwrap(),v["nullable"].as_bool().unwrap())).collect::<Vec<_>>()));
 assert_eq!(schema.fields().len(),31);
 let fixture:Value=serde_json::from_slice(&fs::read("p1-pit.json").unwrap()).unwrap();
 let rows=fixture["rows"].as_array().unwrap().clone();
 let expected="c6f44839d94a751ff28b2cb2ae714722b1ebd91646724f8281f68d56e5543330";
 assert_eq!(logical(&rows,false).unwrap(),expected);
 let mut reverse=rows.clone();reverse.reverse();
 write("actual-zstd.parquet",&batch(schema.clone(),&rows),true);
 write("actual-reverse.parquet",&batch(schema.clone(),&reverse),false);
 let a=read_checked("actual-zstd.parquet",&schema).unwrap();
 let b=read_checked("actual-reverse.parquet",&schema).unwrap();
 assert_eq!(a,rows);assert_eq!(b,reverse);
 assert_eq!(logical(&a,false).unwrap(),expected);assert_eq!(logical(&b,false).unwrap(),expected);
 let bytes_a=fs::read("actual-zstd.parquet").unwrap();let bytes_b=fs::read("actual-reverse.parquet").unwrap();
 assert_ne!(hash(&bytes_a),hash(&bytes_b));
 println!("NP04_LOGICAL_FIXTURE_PASS rows={} fields=31 digest={expected}",rows.len());
 println!("NP04_PHYSICAL_DIGESTS {} {}",hash(&bytes_a),hash(&bytes_b));
 // Supplemental synthetic physical cases: nonempty ordered lists, nested nullable fields, microsecond and decimal preservation.
 let mut extra=rows[0].clone();extra["lineage_refs"]=json!([
 {"object_type":"fixture","object_id":rows[0]["id"],"revision_id":rows[0]["revision_id"],"hash":rows[0]["content_hash"]},
 {"object_type":"fixture","object_id":rows[1]["id"],"revision_id":rows[1]["revision_id"],"hash":rows[1]["content_hash"]}]);
 extra["quality_flags"]=json!(["zeta","alpha"]);extra["decimal_value"]=json!("-0.000000000000000001");extra["accepted_at"]=json!("2026-02-02T00:00:00.123456Z");extra["content_hash"]=json!(row_hash(&extra));
 write("supplement.parquet",&batch(schema.clone(),&[extra.clone()]),true);
 assert_eq!(read_checked("supplement.parquet",&schema).unwrap(),vec![extra]);
 println!("NP04_NESTED_LIST_AND_MICROS_PASS");
 let mut dup=rows.clone();dup.push(rows[0].clone());assert_eq!(logical(&dup,true).unwrap(),expected);assert!(logical(&dup,false).is_err());
 let mut conflict=rows[0].clone();conflict["decimal_value"]=json!("999");conflict["content_hash"]=json!(row_hash(&conflict));dup.push(conflict);
 assert!(logical(&dup,true).is_err());assert_eq!(logical(&[],false).unwrap(),hash(b""));
 let mut invalid=rows[0].clone();invalid["decimal_value"]=json!("999");write("invalid-hash.parquet",&batch(schema.clone(),&[invalid]),true);
 assert_eq!(read_checked("invalid-hash.parquet",&schema).unwrap_err(),"invalid row hash");
 println!("NP04_ROW_HASH_AND_DUPLICATE_REJECTION_PASS");
 let mut fields=schema.fields().iter().cloned().collect::<Vec<_>>();fields.swap(0,1);
 let wrong=Arc::new(Schema::new(fields));write("wrong-schema.parquet",&batch(wrong,&rows),true);
 assert_eq!(read_checked("wrong-schema.parquet",&schema).unwrap_err(),"descriptor mismatch");
 write("empty.parquet",&batch(schema.clone(),&[]),true);assert_eq!(read_checked("empty.parquet",&schema).unwrap_err(),"empty physical file");
 let mut corrupt=bytes_a;let last=corrupt.len()-1;corrupt[last]^=0xff;fs::write("corrupt.parquet",corrupt).unwrap();
 assert!(read_checked("corrupt.parquet",&schema).is_err());
 println!("NP04_DESCRIPTOR_EMPTY_CORRUPTION_REJECTION_PASS");
 println!("NP04_LOGICAL_NATIVE_PASS");
}
