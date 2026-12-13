# InvestmentOS Data Layer — API-first, kendini onaran veri katmanı

[Bağımsız veri katmanı · EconData](EconData.md)

[Tasarım rehberi](TASARIM.md)

> **Sürüm:** 0.1 · **Tarih:** 29 Kasım 2026
> **Durum:** Historical overview, reconciled 2026-12-10. Normative Data Layer contracts: [DL-001](specifications/14-P1-data-layer-reliability.md), [STOR-001](specifications/18-storage-abstraction-and-conformance.md), [specifications 22–26](specifications/22-P1-publication-and-coverage.md), [source rights](research/02-source-rights.md). Author design evidence is not production or independent acceptance.
> **İlgili:** [Core](Core.md) · [AI](AI.md) · [Edge](Edge.md) · [Research](Research.md) · [Vizyon](Vision.md) · [Open Economic Intelligence Network](../etl_pipeline/open-economic-intelligence-concept.md) (ortak veri altyapısı adayı; §7 zaman ve revizyon modeli ile uyumlu tutulmalı)

## 1. İlkeler

| ID | İlke |
| --- | --- |
| DL-P1 | **API-first.** HTML parse yalnızca veri taşıyan bir API çağrısı bulunamadığında kullanılır. |
| DL-P2 | **Authorized access only.** Public accessibility does not establish storage or reuse rights. Optional licensed sources may be used through approved access. No access-control bypass. |
| DL-P3 | **Rights-scoped immutable raw archive.** Retain original bytes, hash and capture time only when the exact persistence/retention operation is authorized; otherwise use permitted normalized data or safe diagnostics. Unknown rights deny. |
| DL-P4 | **LLM veri değil adaptör kodu üretir.** Üretilen kod test edilir, sürümlenir ve deterministik çalışır. |
| DL-P5 | **Doğrulama riske göre yapılır.** Öneriye girdi olan veri daha sıkı doğrulanır. |
| DL-P6 | **No silent degradation.** Invalid records are rejected or lawfully quarantined; eligible contextual evidence remains V0 only. Integrity/rights failures block affected output and publication. |
| DL-P7 | **Üçüncü taraf araçlar soyutlama arkasında kullanılır.** Hiçbir araç adaptör sözleşmesini delerek çekirdeğe bağlanmaz. |
| DL-P8 | **Nezaket.** Rate limit, cache ve robots.txt'ye uyulur. Ölçeklendirme, kaynağa yükü artırmadan yapılır. |
| DL-P9 | **Kaynak verimliliği.** En ucuz çalışan katman kullanılır; ağır yöntemler (headless tarayıcı, LLM) yalnızca gerektiğinde ve bütçe sınırlarıyla devreye girer (Core §11.3). |

## 2. Kaynak katmanları

| Katman | Yöntem | Kırılganlık | Örnek |
| --- | --- | --- | --- |
| T1 | Resmî/belgelenmiş API | Düşük | TCMB EVDS, SEC EDGAR; FRED/ALFRED disabled for restricted operations under SRC-001 |
| T2 | Sitenin kendi sayfalarının kullandığı iç JSON/XHR çağrısı | Orta | TEFAS ([tefas-cli](https://github.com/develooper1994/tefas-cli)), KAP ([kap-cli](https://github.com/develooper1994/kap-cli)), api-anything ile öğrenilen işlemler |
| T3 | HTML parse | Yüksek | Yalnızca T2 bulunamazsa |
| T4 | Headless tarayıcı içinde çağrı/render | Yüksek, yavaş | Düz HTTP'nin çalışmadığı herkese açık sayfalar |
| T5 | LLM ile çıkarım | Pahalı, deterministik değil | Optional contextual extraction only; deterministic verified provenance and all intended-use quality gates required. No LLM-generated canonical values. |

Select authorized collection methods by cost and reliability. Numerical source selection follows the frozen metric policy and all-pairs conflict checks, not a trust score.

### 2.1 Veri aileleri

| Aile | İçerik | Özel kural |
| --- | --- | --- |
| Piyasa | Fiyat, hacim, getiri eğrisi, vadeli eğri, opsiyon zinciri, kur, kripto | Zaman damgası ve borsa takvimi; option-chain snapshots archived early only with operation-specific rights |
| İhraççı | Finansal tablolar, bildirimler, kurumsal olaylar, fon portföyleri | publication/availability bounds, trusted receipt and acceptance kept separately; restatements append revisions |
| Ekonometrik / makro | Enflasyon, istihdam, büyüme, para ve kredi, bütçe, ticaret, anketler, pozisyon raporları | **Araştırma havuzu:** öneriye doğrudan girmese de toplanır. retain lawful vintages from original publishers or approved vintage sources; FRED/ALFRED restricted by SRC-001, no assumed archival permission |
| Olay ve takvim | Merkez bankası toplantıları, veri açıklama takvimleri, bilanço tarihleri, vade ve rebalancing tarihleri | Planlanan tarih ile gerçekleşen tarih ayrı tutulur |
| Metin | Bildirim metinleri, konuşma ve tutanaklar, haberler | Provenance doğrulaması (§10); metinden çıkarılan sayılar ayrı `Record` olur |

### 2.2 Kaynak kaydı (Source Registry)

Her ülkenin ve varlık sınıfının kendine özgü kaynakları vardır. Kaynaklar koda gömülmez; bir kayıt defterinde tanımlanır:

```yaml
Source:
  source_id
  jurisdiction: US|TR|JP|EU|GLOBAL|...      # ülke veya bölge; GLOBAL çok ülkeli kaynaklar için
  asset_classes: [...]
  data_families: [market|issuer|econometric|calendar|text]
  official: true|false
  tier: T1..T5
  upstream: [source_id...]                  # bağımsızlık kontrolü için (§6.2)
  terms_ref                                 # kullanım şartları notu
  reliability_score
  cost: free|paid
```

Örnek eşleme (aday, doğrulanmamış):

| Bölge | İhraççı ve bildirim | Makro / ekonometrik |
| --- | --- | --- |
| ABD | SEC EDGAR | FRED/ALFRED, BLS, BEA, Treasury, CFTC |
| Avro bölgesi | Ülke düzenleyicileri, şirket IR | ECB, Eurostat |
| Japonya | EDINET | Japonya merkez bankası ve istatistik kurumu |
| Birleşik Krallık | Companies House | Bank of England, ONS |
| Türkiye | KAP | TCMB EVDS, TÜİK |
| Küresel | — | BIS, IMF, World Bank, OECD |

Yeni bir ülke eklemek kayıt defterine kaynak eklemek ve adaptör yazmak demektir; çekirdek kod değişmez.

**Ücretli kaynak kuralı (Vizyon §20):** Varsayılan ücretsiz ve herkese açık kaynaklardır. Ücretli bir kaynak yalnızca kullanıcı onayıyla ve kapadığı açık (kapsam, tarihsel derinlik, gecikme, doğruluk, lisans) yazılı olarak eklenir; ek değeri ücretsiz alternatife karşı sürekli ölçülür ve gerekçesi kalmazsa çıkarılır.

## 3. Adaptör sözleşmesi

Her kaynak, uygulama yönteminden bağımsız olarak aynı arayüzü sağlar.

```text
SourceAdapter
  id, version, tier, source_id
  capabilities() -> [Dataset]              # hangi veri, hangi parametreler, hangi sıklık
  fetch(request) -> Result<RawSnapshot>     # ağ çağrısı; parse etmez
  parse(snapshot) -> Result<[Record]>       # saf fonksiyon; ağ yok
  validate(records) -> ValidationReport     # şema, aralık, invariant
  health() -> {state: ok|degraded|broken, metrics}

RawSnapshot
  snapshot_id, source_id, adapter_version
  request: {url_template, params}           # cookie/token değerleri asla saklanmaz
  fetched_at, http_status, content_type
  content_hash (sha256), body_ref           # gövde içerik-adresli depoda

Record
  entity_ref, metric, value, unit, currency
  valid_time (an veya aralık)
  published_at (kaynak beyanı, varsa)
  snapshot_id, parser_version
```

`fetch` ile `parse` ayrımı bilinçlidir. Replay only authorized retained captures offline with the original parser/config or an explicitly versioned correction.

### 3.1 Bildirimsel adaptörler

Adaptörlerin çoğu kod değil **spec**tir ve genel bir Rust yürütücüsü tarafından çalıştırılır (Core §11.1-5):

```yaml
AdapterSpec:
  id, version, source_id, tier: T2
  request: {method: GET, url_template: "...", params: {...}, headers: {...}}   # secret değeri yok
  pagination: {kind: cursor|page|offset, ...}
  response: {format: json, records_path: "$.data[*]"}
  mapping:                                   # JSON alanı → Record alanı
    entity_ref: "$.symbol"
    valid_time: {path: "$.date", format: "%Y-%m-%d", tz: "America/New_York"}
    metrics: {close: "$.close", volume: "$.volume"}
  validation: {ranges: {...}, invariants: [...]}
  rate_limit: {per_minute: 30}
```

- Site değiştiğinde onarım döngüsü (§5) yeni bir spec sürümü üretir; Rust yürütücüsü değişmez ve yeniden derlenmez.
- Spec'in ifade edemediği kaynaklar için kod tabanlı adaptör (Rust veya Python işçisi) aynı sözleşmeyi uygular. Bu bir istisnadır ve kaynak kaydında işaretlenir.

## 4. Bitemporal depolama

| Alan | Anlam |
| --- | --- |
| `valid_time` | Değerin dünyada geçerli olduğu an/dönem |
| Knowledge eligibility | LOCAL_KNOWN requires both trusted received_at and accepted_at <= cutoff; PUBLIC_RECONSTRUCTED requires independently evidenced available.latest <= cutoff. Do not substitute fetched_at or publication time for availability. |
| `revision_of` | Aynı `valid_time` için önceki değer; revizyonlar silinmez |
| `snapshot_id`, `parser_version` | Provenance |

- Local archives establish local knowledge only after trusted receipt and acceptance, never historical public availability. Early archive activation is conditional on source/operation permission and ready prerequisites.
- Backfilled history preserves actual receipt/acceptance; it is not locally known at earlier dates. Public reconstruction requires separate availability evidence, never a guessed timestamp.

Depolama: ham gövdeler için içerik-adresli dosya deposu; kayıtlar için kolon bazlı depo (ör. Parquet + DuckDB). Tek makinede başlanır, ölçümle büyütülür. Teknoloji kararları: [Core](Core.md) §11.

## 5. Kendini onarma döngüsü

```mermaid
flowchart TD
    H["Health Monitor"] -->|drift / hata / invariant ihlali| C["Capture<br/>approved golden or synthetic inputs"]
    C --> D["Discover<br/>veri taşıyan JSON çağrıları"]
    D --> G["Generate<br/>adaptör spec'i (§3.1)<br/>(api-anything veya coding agent)"]
    G --> V["Validate<br/>altın snapshot'lar + invariant + çapraz kaynak"]
    V -->|başarısız| X["Eskalasyon<br/>degraded kalır, kullanıcıya bildirim"]
    V -->|başarılı| S["Shadow Run<br/>eski ve yeni adaptör paralel"]
    S -->|sapma kabul sınırında| P["Promote<br/>yeni sürüm aktif, eski saklanır"]
    S -->|sapma yüksek| X
    P --> H
```

### 5.1 Drift tespiti

| Sinyal | Örnek |
| --- | --- |
| Taşıma | HTTP 4xx/5xx, timeout, beklenmeyen içerik türü |
| Şema | Eksik/yeni alan, tip değişimi, iç içe yapı değişimi |
| Hacim | Satır sayısı beklenen aralık dışında |
| Değer | Aralık dışı değer, zaman serisinde süreksizlik, sıfır/boş oranı artışı |
| Çapraz | Bağımsız kaynakla sapma eşiği aşıldı |

### 5.2 Kabul kriterleri (terfi için)

- Altın snapshot setinde parse sonuçları önceki sürümle birebir aynı (aynı ham girdiye aynı kayıt).
- Canlı veride invariantlar ve aralık kontrolleri geçiyor.
- Shadow run süresince eski ve yeni sürüm arasında sapma tanımlı eşiğin altında.
- Yeni sürüm, önceki sürümün desteklediği tüm `capabilities` öğelerini destekliyor veya eksiklik açıkça kaydedildi.
- Değişiklik audit log'a yazıldı; geri alma tek komut.

Initial V2-affecting promotion requires independent reviewer approval under specification 25. Routine V0/V1 repairs may use preauthorized bounded policy; no automatic promotion based merely on accumulated trust.

`★ Not:` Bu döngü, vizyon belgesindeki Controlled RSI'ın ilk somut ve ölçülebilir uygulamasıdır. Başarı ölçütü nettir: adaptör kullanılabilirlik oranı ve doğrulanmış kayıt oranı.

## 6. Veri güvenilirliği

### 6.1 Doğrulama seviyeleri

| Seviye | Ne zaman | Yöntem |
| --- | --- | --- |
| V0 | Context only | Lawful structural evidence; labelled gaps/stale/conflict, never eligible numerical decision input |
| V1 | Eligible numerical research | All domain, PIT, unit, integrity, rights, required coverage and freshness gates; no material conflict |
| V2 | Decision-grade eligibility | V1 plus at least two verified independent roots or reviewed metric-specific authoritative exception |

**Required grade is a hard eligibility gate.** If unmet, abstain or emit an explicit gap. V0 contextual evidence is never a numerical decision input. A confidence label cannot override the gate.

### 6.2 Kaynak güvenilirlik skoru

- Her kaynak için geçmiş sapma oranı, kesinti oranı, gecikme ve revizyon sıklığı izlenir.
- Operational health metrics may inform reviewed precedence changes, never override material conflict or required quality gates.
- **Bağımsızlık kontrolü:** İki kaynak aynı üst kaynaktan besleniyorsa (ör. ikisi de aynı veri sağlayıcısını gösteriyor) çapraz doğrulamada bağımsız sayılmaz. Bağımlılık ilişkisi kaynak kaydında tutulur.

### 6.3 Çelişki politikası

1. Kayıtlar silinmez; çelişki ayrı bir nesne olarak saklanır.
2. Compare all material comparable candidates with metric-specific exact tolerances; unresolved conflict blocks V1/V2.
3. Select by frozen priority only after gates pass; V2 requires independent origin clusters or a reviewed exact-context authoritative exception. No blanket official-source or trust-score override.
4. Kalıcı çelişki, ilgili adaptörlerde drift incelemesini tetikler.

## 7. api-anything değerlendirmesi

**Kaynak:** [goodnight000/api-anything](https://github.com/goodnight000/api-anything). Değerlendirme proje sayfasındaki beyanlara dayanır; kod denetimi yapılmamıştır.

### 7.1 Beyan edilen özellikler

| Özellik | Beyan | Bu tasarımla uyum |
| --- | --- | --- |
| Öğrenme | Headless tarayıcı sayfayı iki örnek girdiyle yükler; değişen kısımlar parametre olur; bu adımda LLM kullanılmaz | Yüksek: DL-P1, DL-P4 |
| Çağrı | Önce düz HTTP; engellenirse tarayıcı içinden; son çare sayfayı çalıştırıp yanıtı okuma | T2 → T4 katmanlarıyla birebir örtüşüyor |
| Kendini onarma | Yanıt kayınca isteği yeniden öğrenir; düzeltmeyi yalnızca replay başarılı olursa kaydeder | §5 döngüsünün bir kısmı; değer doğrulaması yok |
| Arayüzler | CLI, MCP (stdio), yerel HTTP sunucu (OpenAPI, token gerekli), TS ve Python kütüphanesi | DL-P7 için uygun |
| Lisans | MIT | Uygun |
| Paylaşımlı katalog | Öğrenilen işlemler ve onarımlar paylaşılabilir; arka plan doğrulaması varsayılan kapalı | Güven yüzeyi, aşağıya bkz. |
| Güvenlik | Cookie değerleri saklanmaz, referans tutulur; yazma işlemleri varsayılan kapalı; CAPTCHA çözülmez | DL-P2 ile uyumlu |

### 7.2 Riskler

| Risk | Açıklama | Önlem |
| --- | --- | --- |
| Tedarik zinciri | Paylaşımlı katalogdan gelen işlem tanımı veya onarım üçüncü kişilerden gelir | Katalogdan çekme ve katalogla paylaşma kapalı; yalnızca yerel öğrenilen işlemler |
| Değer doğruluğu | "Replay başarılı" yanıtın geldiğini gösterir, değerin doğru olduğunu göstermez | Çıktı her zaman bu katmanın `parse/validate` adımlarından geçer |
| Tekrarlanabilirlik | Öğrenilen işlem tanımı zamanla değişir | İşlem tanımları sürümlenir ve snapshot'ta `adapter_version` olarak kaydedilir |
| Olgunluk | Benchmark'lar kendi beyanı; test sonuçları ve son commit tarihi sayfada görünmüyor | Sürüm sabitlenir; kendi regresyon setimizle doğrulanır |
| Bağımlılık ve kaynak | Node 22.13+ ve headless tarayıcı; tarayıcı bellek açısından ağırdır | Ayrı, cgroup sınırlı süreçte çalışır; tarayıcı yalnızca öğrenme, onarım ve fallback sırasında açılır, boşta kapatılır; çağrıların büyük kısmı düz HTTP ile yapılır |
| Proje terk edilirse | Tek bir aracın çekirdeğe gömülmesi | DL-P7: adaptör sözleşmesinin arkasında; değiştirilebilir |

### 7.3 Karar (ADR-DL-001)

- **Karar:** api-anything, T2/T4 için **öğrenme ve çağrı motoru** adayı olarak kullanılır. `SourceAdapter.fetch` uygulamasıdır; `parse`, `validate`, arşiv ve terfi kararı bu katmandadır.
- **Koşullar:** sürüm sabitlenir; paylaşımlı katalog kapalıdır; ayrı süreçte, yalnızca loopback üzerinden ve token ile çalışır; kurulum öncesi kaynak kodu ve bağımlılıkları gözden geçirilir.
- **Yürütme:** api-anything'in öğrendiği işlemler dışa aktarılabilir bir tanım olarak alınabiliyorsa §3.1 spec'ine çevrilir; düz HTTP çağrıları Rust yürütücüsünde çalışır ve api-anything yalnızca öğrenme, onarım ve tarayıcı fallback'i için devreye girer. Dışa aktarma mümkün değilse yürütme api-anything'de kalır. Hangisinin geçerli olduğu §7.4 pilotunda belirlenir.
- **Alternatif:** Kendi Playwright tabanlı HAR yakalayıcı ve coding agent ile client üretimi. api-anything beklentiyi karşılamazsa bu yola geçilir; sözleşme aynı kaldığı için çekirdek etkilenmez.
- **Yeniden açma koşulu:** Pilot kaynaklarda onarım başarı oranı veya değer doğruluğu kabul eşiğinin altında kalırsa.

### 7.4 Pilot

İlk teknik pilot, zaten doğrulanmış T2 istemcisi olan kaynaklarla yapılır (TEFAS, KAP). Bu seçim varlık önceliğiyle ilgili değildir; yalnızca api-anything çıktısını bilinen doğru çıktıyla karşılaştırma imkânı verir. İkinci pilot, Aşama 1 kapsamındaki bir ABD piyasa verisi kaynağıdır. Pilot sonucu ölçülür: öğrenme süresi, çağrı başarı oranı, değer eşleşme oranı, onarım sayısı ve başarısı.

## 8. Hata modları

| Hata | Etki | Tespit | Tepki |
| --- | --- | --- | --- |
| Site yapısı değişti | Veri kesilir veya yanlış parse | Drift sinyalleri | §5 onarım döngüsü |
| IP engeli / rate limit | Kesinti | 403/429 oranı | Backoff + jitter; circuit breaker; frekansı düşür; alternatif kaynak; yoksa kapsam düşürülerek kontrollü bozulma (graceful degradation) |
| Sessiz yanlış değer | Hatalı öneri | V1/V2 doğrulama, çapraz kaynak | Kayıt yazılmaz; adaptör degraded |
| Kaynak veriyi revize etti | Geçmiş değişir | Aynı `valid_time` için farklı değer | Revizyon olarak saklanır; silinmez |
| Kısmi çekim | Eksik seri | Hacim kontrolü | Eksik aralık işaretlenir; tekrar denenir |
| Kaynak metninde talimat | Prompt injection | Metin her zaman veri olarak işaretlenir | LLM'e talimat kanalından verilmez |
| Disk dolması | Arşiv kaybı | Kapasite izleme | Sıkıştırma, retention politikası, uyarı |

## 9. Kabul kriterleri (Data Layer v1)

- [ ] Offline adapter contract passes synthetic acceptance; live source coverage is a separate conditional release gate, subject to per-operation permission.
- [ ] Lawfully retained snapshots are content-addressed; authorized offline replay passes.
- [ ] Drift tespiti, bilinçli bozulmuş bir snapshot ile test edilmiş (fault injection).
- [ ] Seeded drift and controlled repair pass offline; real source repair evidence required only for live repair activation.
- [ ] V2 doğrulama en az bir veri türü için iki bağımsız kaynakla çalışıyor.
- [ ] Adaptör sağlık panosu: kullanılabilirlik, doğrulanmış kayıt oranı, onarım sayısı.

## 10. Kararlar

| Konu | Karar | Yeniden açma koşulu |
| --- | --- | --- |
| Altın snapshot seti | Her dataset için: (1) adaptör ilk doğrulandığında alınan snapshot'lar, (2) haftalık dönen bir örnek, (3) geçmişte drift veya hata üreten her snapshot (regresyon). Set içerik hash'iyle sabitlenir. Yeni sürüm hepsini aynı sonuçla parse etmek zorundadır; bilinçli şema değişikliği yeni beklenen çıktıyla kaydedilir | Set test süresini kabul edilemez uzatırsa örnekleme |
| Shadow run | At least 20 successful authorized scheduled comparisons AND 72h; exact raw values, derived metric-specific approved tolerance, specification 25 | Sparse source requires an independently reviewed protocol frozen before candidate; no extra requests merely to satisfy count |
| Metin kaynakları | Değer doğrulaması yerine provenance: kaynak URL, içerik hash'i, yayın zamanı, kaynak kimliği (ör. KAP bildirim numarası) ve kopya tespiti. Metinden çıkarılan sayısal iddialar ayrı `Record` olur ve normal V-seviyelerinden geçer | Yok |
| OEIN ile ilişki | Adaptör sözleşmesi, snapshot arşivi ve bitemporal şema ortak bir kütüphanedir (çalışma adı `econ-data-core`). InvestmentOS ve Open Economic Intelligence Network bu kütüphanenin tüketicileridir; uygulamalar ayrı kalır | Ortak kütüphanenin bakım maliyeti faydasını aşarsa |
| Raw archive retention | Per-source/per-operation rights, user-approved bounded retention and lawful deletion; no indefinite default, no golden-set/ledger exemption. Backup and model input/derived artifact rights checked separately. | Reviewed policy/rights change; never use disk policy to extend permission |
