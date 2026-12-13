// Disposable native compatibility probe, NOT application implementation.
// Generated from exact observation-physical-layout.json blob fa7da6974f7f2c79054a2f0901c7a72efbf67d57.
// Synthetic physical values intentionally do not assert domain-level validity.
use std::{fs::File,sync::Arc,path::Path};
use arrow::{array::*,buffer::{NullBuffer,OffsetBuffer,ScalarBuffer},datatypes::{Field,DataType,TimeUnit,Schema},record_batch::RecordBatch,compute::concat_batches};
use parquet::{arrow::{ArrowWriter,arrow_reader::ParquetRecordBatchReaderBuilder},basic::{Compression,ZstdLevel},file::properties::{WriterProperties,WriterVersion}};
use duckdb::{Connection,params};
fn read(p:&Path)->RecordBatch{
 let reader=ParquetRecordBatchReaderBuilder::try_new(File::open(p).unwrap()).unwrap().build().unwrap();
 let batches=reader.collect::<Result<Vec<_>,_>>().unwrap();
 concat_batches(&batches[0].schema(),&batches).unwrap()
}
fn write(p:&Path,b:&RecordBatch,z:bool){
 let props=WriterProperties::builder().set_writer_version(WriterVersion::PARQUET_2_0).set_compression(if z {Compression::ZSTD(ZstdLevel::try_new(3).unwrap())} else {Compression::UNCOMPRESSED}).set_dictionary_enabled(false).set_max_row_group_size(65536).build();
 let mut w=ArrowWriter::try_new(File::create(p).unwrap(),b.schema(),Some(props)).unwrap();
 w.write(b).unwrap();w.close().unwrap();
}
fn main(){
 let schema=Arc::new(Schema::new(vec![Field::new("schema_version",DataType::Utf8,false),
Field::new("id",DataType::Utf8,false),
Field::new("revision_id",DataType::Utf8,false),
Field::new("supersedes_id",DataType::Utf8,true),
Field::new("scope",DataType::Struct(vec![Arc::new(Field::new("tenant_id",DataType::Utf8,false)),Arc::new(Field::new("user_id",DataType::Utf8,true)),Arc::new(Field::new("classification",DataType::Utf8,false))].into()),false),
Field::new("created_at",DataType::Timestamp(TimeUnit::Microsecond,Some("UTC".into())),false),
Field::new("producer_id",DataType::Utf8,false),
Field::new("producer_version",DataType::Utf8,false),
Field::new("lineage_refs",DataType::List(Arc::new(Field::new("item",DataType::Struct(vec![Arc::new(Field::new("object_type",DataType::Utf8,false)),Arc::new(Field::new("object_id",DataType::Utf8,false)),Arc::new(Field::new("revision_id",DataType::Utf8,false)),Arc::new(Field::new("hash",DataType::Utf8,false))].into()),false))),false),
Field::new("rights_id",DataType::Utf8,false),
Field::new("content_hash",DataType::Utf8,false),
Field::new("source_id",DataType::Utf8,false),
Field::new("root_origin_id",DataType::Utf8,false),
Field::new("series_id",DataType::Utf8,false),
Field::new("instrument_id",DataType::Utf8,true),
Field::new("metric_id",DataType::Utf8,false),
Field::new("unit_id",DataType::Utf8,false),
Field::new("currency",DataType::Utf8,true),
Field::new("decimal_value",DataType::Utf8,true),
Field::new("value_state",DataType::Utf8,false),
Field::new("valid_from",DataType::Timestamp(TimeUnit::Microsecond,Some("UTC".into())),false),
Field::new("valid_to",DataType::Timestamp(TimeUnit::Microsecond,Some("UTC".into())),false),
Field::new("published",DataType::Struct(vec![Arc::new(Field::new("earliest",DataType::Timestamp(TimeUnit::Microsecond,Some("UTC".into())),false)),Arc::new(Field::new("latest",DataType::Timestamp(TimeUnit::Microsecond,Some("UTC".into())),false)),Arc::new(Field::new("precision",DataType::Utf8,false)),Arc::new(Field::new("source_timezone",DataType::Utf8,false)),Arc::new(Field::new("original_label",DataType::Utf8,false))].into()),true),
Field::new("available",DataType::Struct(vec![Arc::new(Field::new("earliest",DataType::Timestamp(TimeUnit::Microsecond,Some("UTC".into())),false)),Arc::new(Field::new("latest",DataType::Timestamp(TimeUnit::Microsecond,Some("UTC".into())),false)),Arc::new(Field::new("precision",DataType::Utf8,false)),Arc::new(Field::new("source_timezone",DataType::Utf8,false)),Arc::new(Field::new("original_label",DataType::Utf8,false))].into()),true),
Field::new("received_at",DataType::Timestamp(TimeUnit::Microsecond,Some("UTC".into())),false),
Field::new("accepted_at",DataType::Timestamp(TimeUnit::Microsecond,Some("UTC".into())),false),
Field::new("source_revision_order",DataType::Int64,true),
Field::new("raw_ref",DataType::Utf8,true),
Field::new("parser_version",DataType::Utf8,false),
Field::new("quality_flags",DataType::List(Arc::new(Field::new("item",DataType::Utf8,false))),false),
Field::new("uncertainty",DataType::Utf8,true)]));
 let batch=RecordBatch::try_new(schema.clone(),vec![Arc::new(StringArray::from(vec![Some("schema_version_0_İ"),Some("schema_version_1_İ"),Some("schema_version_2_İ")])) as ArrayRef,
Arc::new(StringArray::from(vec![Some("id_0_İ"),Some("id_1_İ"),Some("id_2_İ")])) as ArrayRef,
Arc::new(StringArray::from(vec![Some("revision_id_0_İ"),Some("revision_id_1_İ"),Some("revision_id_2_İ")])) as ArrayRef,
Arc::new(StringArray::from(vec![Some("supersedes_id_0_İ"),None,Some("supersedes_id_2_İ")])) as ArrayRef,
Arc::new(StructArray::new(vec![Arc::new(Field::new("tenant_id",DataType::Utf8,false)),Arc::new(Field::new("user_id",DataType::Utf8,true)),Arc::new(Field::new("classification",DataType::Utf8,false))].into(),vec![Arc::new(StringArray::from(vec![Some("scope_tenant_id_0_İ"),Some("scope_tenant_id_1_İ"),Some("scope_tenant_id_2_İ")])) as ArrayRef,Arc::new(StringArray::from(vec![Some("scope_user_id_0_İ"),None,Some("scope_user_id_2_İ")])) as ArrayRef,Arc::new(StringArray::from(vec![Some("scope_classification_0_İ"),Some("scope_classification_1_İ"),Some("scope_classification_2_İ")])) as ArrayRef],Some(NullBuffer::from(vec![true,true,true])))) as ArrayRef,
Arc::new(TimestampMicrosecondArray::from(vec![Some(1700000000123456i64),Some(1700000001123457i64),Some(1700000002123458i64)]).with_timezone("UTC")) as ArrayRef,
Arc::new(StringArray::from(vec![Some("producer_id_0_İ"),Some("producer_id_1_İ"),Some("producer_id_2_İ")])) as ArrayRef,
Arc::new(StringArray::from(vec![Some("producer_version_0_İ"),Some("producer_version_1_İ"),Some("producer_version_2_İ")])) as ArrayRef,
Arc::new(ListArray::new(Arc::new(Field::new("item",DataType::Struct(vec![Arc::new(Field::new("object_type",DataType::Utf8,false)),Arc::new(Field::new("object_id",DataType::Utf8,false)),Arc::new(Field::new("revision_id",DataType::Utf8,false)),Arc::new(Field::new("hash",DataType::Utf8,false))].into()),false)),OffsetBuffer::new(ScalarBuffer::from(vec![0,2,2,4i32])),Arc::new(StructArray::new(vec![Arc::new(Field::new("object_type",DataType::Utf8,false)),Arc::new(Field::new("object_id",DataType::Utf8,false)),Arc::new(Field::new("revision_id",DataType::Utf8,false)),Arc::new(Field::new("hash",DataType::Utf8,false))].into(),vec![Arc::new(StringArray::from(vec![Some("lineage_refs_a_object_type_0_İ"),Some("lineage_refs_b_object_type_2_İ"),Some("lineage_refs_a_object_type_0_İ"),Some("lineage_refs_b_object_type_2_İ")])) as ArrayRef,Arc::new(StringArray::from(vec![Some("lineage_refs_a_object_id_0_İ"),Some("lineage_refs_b_object_id_2_İ"),Some("lineage_refs_a_object_id_0_İ"),Some("lineage_refs_b_object_id_2_İ")])) as ArrayRef,Arc::new(StringArray::from(vec![Some("lineage_refs_a_revision_id_0_İ"),Some("lineage_refs_b_revision_id_2_İ"),Some("lineage_refs_a_revision_id_0_İ"),Some("lineage_refs_b_revision_id_2_İ")])) as ArrayRef,Arc::new(StringArray::from(vec![Some("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"),Some("bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"),Some("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"),Some("bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb")])) as ArrayRef],Some(NullBuffer::from(vec![true,true,true,true])))) as ArrayRef,Some(NullBuffer::from(vec![true,true,true])))) as ArrayRef,
Arc::new(StringArray::from(vec![Some("rights_id_0_İ"),Some("rights_id_1_İ"),Some("rights_id_2_İ")])) as ArrayRef,
Arc::new(StringArray::from(vec![Some("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"),Some("bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"),Some("bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb")])) as ArrayRef,
Arc::new(StringArray::from(vec![Some("source_id_0_İ"),Some("source_id_1_İ"),Some("source_id_2_İ")])) as ArrayRef,
Arc::new(StringArray::from(vec![Some("root_origin_id_0_İ"),Some("root_origin_id_1_İ"),Some("root_origin_id_2_İ")])) as ArrayRef,
Arc::new(StringArray::from(vec![Some("series_id_0_İ"),Some("series_id_1_İ"),Some("series_id_2_İ")])) as ArrayRef,
Arc::new(StringArray::from(vec![Some("instrument_id_0_İ"),None,Some("instrument_id_2_İ")])) as ArrayRef,
Arc::new(StringArray::from(vec![Some("metric_id_0_İ"),Some("metric_id_1_İ"),Some("metric_id_2_İ")])) as ArrayRef,
Arc::new(StringArray::from(vec![Some("unit_id_0_İ"),Some("unit_id_1_İ"),Some("unit_id_2_İ")])) as ArrayRef,
Arc::new(StringArray::from(vec![Some("currency_0_İ"),None,Some("currency_2_İ")])) as ArrayRef,
Arc::new(StringArray::from(vec![Some("123456789012345678.123456789012345678"),None,Some("-0.000000000000000001")])) as ArrayRef,
Arc::new(StringArray::from(vec![Some("value_state_0_İ"),Some("value_state_1_İ"),Some("value_state_2_İ")])) as ArrayRef,
Arc::new(TimestampMicrosecondArray::from(vec![Some(1700000000123456i64),Some(1700000001123457i64),Some(1700000002123458i64)]).with_timezone("UTC")) as ArrayRef,
Arc::new(TimestampMicrosecondArray::from(vec![Some(1700000000123456i64),Some(1700000001123457i64),Some(1700000002123458i64)]).with_timezone("UTC")) as ArrayRef,
Arc::new(StructArray::new(vec![Arc::new(Field::new("earliest",DataType::Timestamp(TimeUnit::Microsecond,Some("UTC".into())),false)),Arc::new(Field::new("latest",DataType::Timestamp(TimeUnit::Microsecond,Some("UTC".into())),false)),Arc::new(Field::new("precision",DataType::Utf8,false)),Arc::new(Field::new("source_timezone",DataType::Utf8,false)),Arc::new(Field::new("original_label",DataType::Utf8,false))].into(),vec![Arc::new(TimestampMicrosecondArray::from(vec![Some(1700000000123456i64),Some(1700000000123456i64),Some(1700000002123458i64)]).with_timezone("UTC")) as ArrayRef,Arc::new(TimestampMicrosecondArray::from(vec![Some(1700000000123456i64),Some(1700000000123456i64),Some(1700000002123458i64)]).with_timezone("UTC")) as ArrayRef,Arc::new(StringArray::from(vec![Some("published_precision_0_İ"),Some("masked_0_İ"),Some("published_precision_2_İ")])) as ArrayRef,Arc::new(StringArray::from(vec![Some("published_source_timezone_0_İ"),Some("masked_0_İ"),Some("published_source_timezone_2_İ")])) as ArrayRef,Arc::new(StringArray::from(vec![Some("published_original_label_0_İ"),Some("masked_0_İ"),Some("published_original_label_2_İ")])) as ArrayRef],Some(NullBuffer::from(vec![true,false,true])))) as ArrayRef,
Arc::new(StructArray::new(vec![Arc::new(Field::new("earliest",DataType::Timestamp(TimeUnit::Microsecond,Some("UTC".into())),false)),Arc::new(Field::new("latest",DataType::Timestamp(TimeUnit::Microsecond,Some("UTC".into())),false)),Arc::new(Field::new("precision",DataType::Utf8,false)),Arc::new(Field::new("source_timezone",DataType::Utf8,false)),Arc::new(Field::new("original_label",DataType::Utf8,false))].into(),vec![Arc::new(TimestampMicrosecondArray::from(vec![Some(1700000000123456i64),Some(1700000000123456i64),Some(1700000002123458i64)]).with_timezone("UTC")) as ArrayRef,Arc::new(TimestampMicrosecondArray::from(vec![Some(1700000000123456i64),Some(1700000000123456i64),Some(1700000002123458i64)]).with_timezone("UTC")) as ArrayRef,Arc::new(StringArray::from(vec![Some("available_precision_0_İ"),Some("masked_0_İ"),Some("available_precision_2_İ")])) as ArrayRef,Arc::new(StringArray::from(vec![Some("available_source_timezone_0_İ"),Some("masked_0_İ"),Some("available_source_timezone_2_İ")])) as ArrayRef,Arc::new(StringArray::from(vec![Some("available_original_label_0_İ"),Some("masked_0_İ"),Some("available_original_label_2_İ")])) as ArrayRef],Some(NullBuffer::from(vec![true,false,true])))) as ArrayRef,
Arc::new(TimestampMicrosecondArray::from(vec![Some(1700000000123456i64),Some(1700000001123457i64),Some(1700000002123458i64)]).with_timezone("UTC")) as ArrayRef,
Arc::new(TimestampMicrosecondArray::from(vec![Some(1700000000123456i64),Some(1700000001123457i64),Some(1700000002123458i64)]).with_timezone("UTC")) as ArrayRef,
Arc::new(Int64Array::from(vec![Some(9007199254740993i64),None,Some(2i64)])) as ArrayRef,
Arc::new(StringArray::from(vec![Some("raw_ref_0_İ"),None,Some("raw_ref_2_İ")])) as ArrayRef,
Arc::new(StringArray::from(vec![Some("parser_version_0_İ"),Some("parser_version_1_İ"),Some("parser_version_2_İ")])) as ArrayRef,
Arc::new(ListArray::new(Arc::new(Field::new("item",DataType::Utf8,false)),OffsetBuffer::new(ScalarBuffer::from(vec![0,2,2,4i32])),Arc::new(StringArray::from(vec![Some("quality_flags_a_0_İ"),Some("quality_flags_b_2_İ"),Some("quality_flags_a_0_İ"),Some("quality_flags_b_2_İ")])) as ArrayRef,Some(NullBuffer::from(vec![true,true,true])))) as ArrayRef,
Arc::new(StringArray::from(vec![Some("uncertainty_0_İ"),None,Some("uncertainty_2_İ")])) as ArrayRef]).unwrap();
 assert_eq!(batch.num_columns(),31);
 let p=Path::new("np04-zstd.parquet");let u=Path::new("np04-uncompressed.parquet");
 write(p,&batch,true);
 let reversed=concat_batches(&schema,&[batch.slice(2,1),batch.slice(1,1),batch.slice(0,1)]).unwrap();
 write(u,&reversed,false);
 let a=read(p);let b=read(u);
 assert_eq!(a.schema(),schema);assert_eq!(b.schema(),schema);
 // Compare logical Arrow arrays after restoration of row order, not compressed bytes.
 for i in 0..3{for j in 0..batch.num_columns(){
 assert_eq!(a.column(j).slice(i,1).to_data(),batch.column(j).slice(i,1).to_data(),"arrow field {j} row {i}");
 assert_eq!(b.column(j).slice(2-i,1).to_data(),batch.column(j).slice(i,1).to_data(),"reordered field {j} row {i}");
 }}
 println!("ARROW_ROUNDTRIP_PASS rows=3 fields=31");
 let con=Connection::open_in_memory().unwrap();
 con.execute_batch("SET autoload_known_extensions=false; SET autoinstall_known_extensions=false;").unwrap();
 let version:String=con.query_row("SELECT version()",[],|r|r.get(0)).unwrap();
 println!("LINKED_DUCKDB {version}");
 assert_eq!(version.trim_start_matches('v'),"1.4.5");
 for path in [p,u]{
 let name=path.to_str().unwrap();
 let n:i64=con.query_row("SELECT count(*) FROM read_parquet(?)",params![name],|r|r.get(0)).unwrap();
 assert_eq!(n,3);
 let predicates=["\"schema_version\"='schema_version_0_İ' AND \"id\"='id_0_İ' AND \"revision_id\"='revision_id_0_İ' AND \"supersedes_id\"='supersedes_id_0_İ' AND (\"scope\" IS NOT NULL AND \"scope\".tenant_id='scope_tenant_id_0_İ' AND \"scope\".user_id='scope_user_id_0_İ' AND \"scope\".classification='scope_classification_0_İ') AND epoch_us(\"created_at\")=1700000000123456 AND \"producer_id\"='producer_id_0_İ' AND \"producer_version\"='producer_version_0_İ' AND (\"lineage_refs\" IS NOT NULL AND array_length(\"lineage_refs\")=2 AND ((\"lineage_refs\"[1]) IS NOT NULL AND (\"lineage_refs\"[1]).object_type='lineage_refs_a_object_type_0_İ' AND (\"lineage_refs\"[1]).object_id='lineage_refs_a_object_id_0_İ' AND (\"lineage_refs\"[1]).revision_id='lineage_refs_a_revision_id_0_İ' AND (\"lineage_refs\"[1]).hash='aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa') AND ((\"lineage_refs\"[2]) IS NOT NULL AND (\"lineage_refs\"[2]).object_type='lineage_refs_b_object_type_2_İ' AND (\"lineage_refs\"[2]).object_id='lineage_refs_b_object_id_2_İ' AND (\"lineage_refs\"[2]).revision_id='lineage_refs_b_revision_id_2_İ' AND (\"lineage_refs\"[2]).hash='bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb')) AND \"rights_id\"='rights_id_0_İ' AND \"content_hash\"='aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa' AND \"source_id\"='source_id_0_İ' AND \"root_origin_id\"='root_origin_id_0_İ' AND \"series_id\"='series_id_0_İ' AND \"instrument_id\"='instrument_id_0_İ' AND \"metric_id\"='metric_id_0_İ' AND \"unit_id\"='unit_id_0_İ' AND \"currency\"='currency_0_İ' AND \"decimal_value\"='123456789012345678.123456789012345678' AND \"value_state\"='value_state_0_İ' AND epoch_us(\"valid_from\")=1700000000123456 AND epoch_us(\"valid_to\")=1700000000123456 AND (\"published\" IS NOT NULL AND epoch_us(\"published\".earliest)=1700000000123456 AND epoch_us(\"published\".latest)=1700000000123456 AND \"published\".precision='published_precision_0_İ' AND \"published\".source_timezone='published_source_timezone_0_İ' AND \"published\".original_label='published_original_label_0_İ') AND (\"available\" IS NOT NULL AND epoch_us(\"available\".earliest)=1700000000123456 AND epoch_us(\"available\".latest)=1700000000123456 AND \"available\".precision='available_precision_0_İ' AND \"available\".source_timezone='available_source_timezone_0_İ' AND \"available\".original_label='available_original_label_0_İ') AND epoch_us(\"received_at\")=1700000000123456 AND epoch_us(\"accepted_at\")=1700000000123456 AND \"source_revision_order\"=9007199254740993 AND \"raw_ref\"='raw_ref_0_İ' AND \"parser_version\"='parser_version_0_İ' AND (\"quality_flags\" IS NOT NULL AND array_length(\"quality_flags\")=2 AND (\"quality_flags\"[1])='quality_flags_a_0_İ' AND (\"quality_flags\"[2])='quality_flags_b_2_İ') AND \"uncertainty\"='uncertainty_0_İ'",
"\"schema_version\"='schema_version_1_İ' AND \"id\"='id_1_İ' AND \"revision_id\"='revision_id_1_İ' AND \"supersedes_id\" IS NULL AND (\"scope\" IS NOT NULL AND \"scope\".tenant_id='scope_tenant_id_1_İ' AND \"scope\".user_id IS NULL AND \"scope\".classification='scope_classification_1_İ') AND epoch_us(\"created_at\")=1700000001123457 AND \"producer_id\"='producer_id_1_İ' AND \"producer_version\"='producer_version_1_İ' AND (\"lineage_refs\" IS NOT NULL AND array_length(\"lineage_refs\")=0) AND \"rights_id\"='rights_id_1_İ' AND \"content_hash\"='bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb' AND \"source_id\"='source_id_1_İ' AND \"root_origin_id\"='root_origin_id_1_İ' AND \"series_id\"='series_id_1_İ' AND \"instrument_id\" IS NULL AND \"metric_id\"='metric_id_1_İ' AND \"unit_id\"='unit_id_1_İ' AND \"currency\" IS NULL AND \"decimal_value\" IS NULL AND \"value_state\"='value_state_1_İ' AND epoch_us(\"valid_from\")=1700000001123457 AND epoch_us(\"valid_to\")=1700000001123457 AND \"published\" IS NULL AND \"available\" IS NULL AND epoch_us(\"received_at\")=1700000001123457 AND epoch_us(\"accepted_at\")=1700000001123457 AND \"source_revision_order\" IS NULL AND \"raw_ref\" IS NULL AND \"parser_version\"='parser_version_1_İ' AND (\"quality_flags\" IS NOT NULL AND array_length(\"quality_flags\")=0) AND \"uncertainty\" IS NULL",
"\"schema_version\"='schema_version_2_İ' AND \"id\"='id_2_İ' AND \"revision_id\"='revision_id_2_İ' AND \"supersedes_id\"='supersedes_id_2_İ' AND (\"scope\" IS NOT NULL AND \"scope\".tenant_id='scope_tenant_id_2_İ' AND \"scope\".user_id='scope_user_id_2_İ' AND \"scope\".classification='scope_classification_2_İ') AND epoch_us(\"created_at\")=1700000002123458 AND \"producer_id\"='producer_id_2_İ' AND \"producer_version\"='producer_version_2_İ' AND (\"lineage_refs\" IS NOT NULL AND array_length(\"lineage_refs\")=2 AND ((\"lineage_refs\"[1]) IS NOT NULL AND (\"lineage_refs\"[1]).object_type='lineage_refs_a_object_type_0_İ' AND (\"lineage_refs\"[1]).object_id='lineage_refs_a_object_id_0_İ' AND (\"lineage_refs\"[1]).revision_id='lineage_refs_a_revision_id_0_İ' AND (\"lineage_refs\"[1]).hash='aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa') AND ((\"lineage_refs\"[2]) IS NOT NULL AND (\"lineage_refs\"[2]).object_type='lineage_refs_b_object_type_2_İ' AND (\"lineage_refs\"[2]).object_id='lineage_refs_b_object_id_2_İ' AND (\"lineage_refs\"[2]).revision_id='lineage_refs_b_revision_id_2_İ' AND (\"lineage_refs\"[2]).hash='bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb')) AND \"rights_id\"='rights_id_2_İ' AND \"content_hash\"='bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb' AND \"source_id\"='source_id_2_İ' AND \"root_origin_id\"='root_origin_id_2_İ' AND \"series_id\"='series_id_2_İ' AND \"instrument_id\"='instrument_id_2_İ' AND \"metric_id\"='metric_id_2_İ' AND \"unit_id\"='unit_id_2_İ' AND \"currency\"='currency_2_İ' AND \"decimal_value\"='-0.000000000000000001' AND \"value_state\"='value_state_2_İ' AND epoch_us(\"valid_from\")=1700000002123458 AND epoch_us(\"valid_to\")=1700000002123458 AND (\"published\" IS NOT NULL AND epoch_us(\"published\".earliest)=1700000002123458 AND epoch_us(\"published\".latest)=1700000002123458 AND \"published\".precision='published_precision_2_İ' AND \"published\".source_timezone='published_source_timezone_2_İ' AND \"published\".original_label='published_original_label_2_İ') AND (\"available\" IS NOT NULL AND epoch_us(\"available\".earliest)=1700000002123458 AND epoch_us(\"available\".latest)=1700000002123458 AND \"available\".precision='available_precision_2_İ' AND \"available\".source_timezone='available_source_timezone_2_İ' AND \"available\".original_label='available_original_label_2_İ') AND epoch_us(\"received_at\")=1700000002123458 AND epoch_us(\"accepted_at\")=1700000002123458 AND \"source_revision_order\"=2 AND \"raw_ref\"='raw_ref_2_İ' AND \"parser_version\"='parser_version_2_İ' AND (\"quality_flags\" IS NOT NULL AND array_length(\"quality_flags\")=2 AND (\"quality_flags\"[1])='quality_flags_a_0_İ' AND (\"quality_flags\"[2])='quality_flags_b_2_İ') AND \"uncertainty\"='uncertainty_2_İ'"];
 for (i,pred) in predicates.iter().enumerate(){
 let sql=format!("SELECT count(*) FROM read_parquet(?) WHERE {pred}");
 let n:i64=con.query_row(&sql,params![name],|r|r.get(0)).unwrap();
 assert_eq!(n,1,"duckdb row {i} path {name}");
 }}
 println!("DUCKDB_ROUNDTRIP_PASS rows=3 fields=31 files=2");
 // Structural negative: corrupted footer rejected by reader.
 let mut bytes=std::fs::read(p).unwrap();let len=bytes.len();bytes[len-1]^=0xff;
 std::fs::write("np04-corrupt.parquet",bytes).unwrap();
 assert!(ParquetRecordBatchReaderBuilder::try_new(File::open("np04-corrupt.parquet").unwrap()).is_err());
 println!("CORRUPT_FOOTER_REJECT_PASS");
 println!("NP04_PHYSICAL_PARTIAL_PASS");
}
