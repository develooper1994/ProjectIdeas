# InvestmentOS tasarım rehberi

[Bağımsız veri katmanı · EconData](EconData.md)

[Proje ana sayfası](README.md) · [Güncel kararlar](planning/09-design-closure-ledger.md) · [Teslim notları](handoff.md) · [Sürüm planı](planning/07-release-and-product-roadmap.md)

**İlk okuma için** [toplama diyagramlarını](specifications/28a-P1-collection-diagrams.md) açın. Ardından [tek bir enflasyon verisinin yolculuğunu](specifications/29-P1-cpi-journey.md) izleyin. Örnek, şubat ayı eksikken aralık verisi gelse bile sistemin neden yılın tamamını aldı saymadığını gösteriyor.

## Veri toplama

| Soru | Tasarım | Doğrulama |
|---|---|---|
| Hangi kaynağı hangi amaçla kullanabiliriz? | [Kaynak izinleri](research/06-free-first-source-activation.md) · [Kaynak seçimi](specifications/28-P1-collection-orchestration.md#5-source-selection-and-fallback-decision) | [Kaynak kayıt kuralları](specifications/15-P1-source-registry-and-export.md) |
| Hangi veriler kapsama giriyor? | [İlk sürüm](specifications/30-P1-collection-handoff.md) · [ABD varlık sınıfları ve arşiv hedefi](planning/07-release-and-product-roadmap.md) | [Kapsam kararları](planning/19-collection-design-closure.md) |
| İstek nasıl hazırlanıyor? | [İstek sözleşmesi](specifications/13-P1-provider-request-contract.md) · [Akış şeması](specifications/28a-P1-collection-diagrams.md#3-managed-request-sequence) | [İstek şeması](contracts/v1/provider-parameters.schema.json) · [Test girdileri](fixtures/design/provider-parameters.json) |
| BLS verisi gecikirse ne olur? | [BLS profili](research/04-bls-source-profile.md) · [Tekrar deneme ve kurtarma](specifications/28a-P1-collection-diagrams.md#4-error-containment-retry-and-recovery) | [Kota ve zaman aşımı](fixtures/design/checks/cpi_attempts.py) · [Yanıt kontrolleri](fixtures/design/checks/cpi_wire.py) |
| SEC düzeltmeleri nasıl ayrılıyor? | [SEC profili](research/05-sec-edgar-profile.md) | [Finansal tablolar](fixtures/design/checks/sec_facts.py) · [Saat dilimi ve boyut sınırı](fixtures/design/checks/sec_operational.py) |

## Veri katmanı

| İşlem | Başvuru | Kanıt |
|---|---|---|
| Kimlik ve zaman | [Veri modeli](specifications/01-data-and-storage.md) · [Alanlar ve arayüzler](specifications/10-P1-metadata-and-ports.md) | [Şema](contracts/v1/p1.schema.json) · [Tarihsel sorgular](fixtures/design/p1-pit.json) |
| Depolama ve yayımlama | [Depolama sınırları](specifications/18-storage-abstraction-and-conformance.md) · [Kapsam ve işlem bütünlüğü](specifications/22-P1-publication-and-coverage.md) | [SQL geçişleri](specifications/sql/migration-reference-manifest.json) · [Toplu yayımlama testi](specifications/sql/group_publication_reference.py) |
| Dosya okuma | [Sabit veri görünümü](specifications/23-P1-physical-layout-and-snapshots.md) · [Okuma koşulları](specifications/23-P1-physical-layout-and-snapshots.md#physical-reader-admission--2026-12-13) | [Güvenilmeyen dosya testi](specifications/checks/reader_admission_reference.py) |
| Kalite | [V0–V2 ve kaynak onarımı](specifications/25-P1-quality-and-source-repair.md) | [Karar senaryoları](specifications/checks/quality_reference.py) |
| Kurtarma | [Hata senaryoları](specifications/24-P1-fault-injection-and-reconciliation.md) · [Yedekleme ve kapasite](specifications/26-P1-recovery-and-capacity.md) | [Geri yükleme testi](specifications/checks/backup_reference.py) |

## Teknik kabul ve çalışma planı

**[P0-D ve P1-D kabul kararı](planning/20-design-acceptance.md)** · [Doğrulama sonuçları](research/evidence/joint-review/design-results.json) · [Kabul kaydı](planning/evidence.json)

- [Kabul yetkisi](planning/16-owner-delegated-design-acceptance.md) · [Kabul ölçütleri](planning/04-review-and-closure.md) · [Platform kapsamı](planning/17-rust-first-platform-portability.md)
- [Bağımlılık incelemesi](research/32-joint-native-review.md) · [Bileşen listesi](research/evidence/joint-review/workspace.cdx.json) · [Tekrarlanabilir kontroller](research/evidence/joint-review/review.py)
- [Temel altyapı kartları](phases/P0-foundation/Cards.md) · [Veri katmanı kartları](phases/P1-evidence-data/Cards.md) · [İş paketleri](planning/11-P0-P1-leaf-briefs.md) · [Kart durumları](planning/card-register.json)

[Başa dön](#investmentos-tasarım-rehberi)
