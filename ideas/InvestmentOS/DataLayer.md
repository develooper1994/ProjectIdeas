# InvestmentOS Data Layer — API-first, kendini onaran veri katmanı

> **Sürüm:** 0.1 · **Tarih:** 29 Kasım 2026
> **Durum:** Tasarım taslağı, doğrulanmamış
> **İlgili:** [Core](Core.md) · [AI](AI.md) · [Edge](Edge.md) · [Research](Research.md) · [Vizyon](Vision.md) · [Open Economic Intelligence Network](../etl_pipeline/open-economic-intelligence-concept.md) (ortak veri altyapısı adayı; §7 zaman ve revizyon modeli ile uyumlu tutulmalı)

## 1. İlkeler

| ID | İlke |
| --- | --- |
| DL-P1 | **API-first.** HTML parse yalnızca veri taşıyan bir API çağrısı bulunamadığında kullanılır. |
| DL-P2 | **Yalnızca herkese açık sayfalar.** Giriş, ödeme veya erişim duvarı aşılmaz. CAPTCHA çözülmez. |
| DL-P3 | **Ham veri değiştirilmeden arşivlenir.** Her çekim içerik hash'i ve `fetched_at` ile saklanır. |
| DL-P4 | **LLM veri değil adaptör kodu üretir.** Üretilen kod test edilir, sürümlenir ve deterministik çalışır. |
| DL-P5 | **Doğrulama riske göre yapılır.** Öneriye girdi olan veri daha sıkı doğrulanır. |
| DL-P6 | **Bozulma sessiz olmaz.** Doğrulanamayan veri yazılmaz; adaptör `degraded` durumuna düşer ve bu durum tüketicilere yayılır. |
| DL-P7 | **Üçüncü taraf araçlar soyutlama arkasında kullanılır.** Hiçbir araç adaptör sözleşmesini delerek çekirdeğe bağlanmaz. |
| DL-P8 | **Nezaket.** Rate limit, cache ve robots.txt'ye uyulur. Ölçeklendirme, kaynağa yükü artırmadan yapılır. |
| DL-P9 | **Kaynak verimliliği.** En ucuz çalışan katman kullanılır; ağır yöntemler (headless tarayıcı, LLM) yalnızca gerektiğinde ve bütçe sınırlarıyla devreye girer (Core §11.3). |

## 2. Kaynak katmanları

| Katman | Yöntem | Kırılganlık | Örnek |
| --- | --- | --- | --- |
| T1 | Resmî/belgelenmiş API | Düşük | TCMB EVDS, FRED/ALFRED, SEC EDGAR |
| T2 | Sitenin kendi sayfalarının kullandığı iç JSON/XHR çağrısı | Orta | TEFAS ([tefas-cli](https://github.com/develooper1994/tefas-cli)), KAP ([kap-cli](https://github.com/develooper1994/kap-cli)), api-anything ile öğrenilen işlemler |
| T3 | HTML parse | Yüksek | Yalnızca T2 bulunamazsa |
| T4 | Headless tarayıcı içinde çağrı/render | Yüksek, yavaş | Düz HTTP'nin çalışmadığı herkese açık sayfalar |
| T5 | LLM ile çıkarım | Pahalı, deterministik değil | Son çare; çıktı her zaman V1+ doğrulamadan geçer |

Aynı veri için birden fazla katman ve kaynak tanımlanabilir. Seçim sırası: katman, kaynak güvenilirlik skoru, maliyet.

### 2.1 Veri aileleri

| Aile | İçerik | Özel kural |
| --- | --- | --- |
| Piyasa | Fiyat, hacim, getiri eğrisi, vadeli eğri, opsiyon zinciri, kur, kripto | Zaman damgası ve borsa takvimi; opsiyon zinciri snapshot'ları ilk günden arşivlenir |
| İhraççı | Finansal tablolar, bildirimler, kurumsal olaylar, fon portföyleri | Yayın zamanı `known_time`'dır; restatement revizyon olarak saklanır |
| Ekonometrik / makro | Enflasyon, istihdam, büyüme, para ve kredi, bütçe, ticaret, anketler, pozisyon raporları | **Araştırma havuzu:** öneriye doğrudan girmese de toplanır. Her açıklama vintage olarak saklanır; ALFRED gibi vintage sunan kaynaklar tercih edilir, sunmayanlar için kendi vintage arşivi tutulur |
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

`fetch` ile `parse` ayrımı bilinçlidir. Parser değiştiğinde ağa çıkmadan bütün arşiv yeniden işlenebilir.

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
| `known_time` | Sistemin değeri öğrendiği an: `fetched_at`; kaynak daha geç yayın beyan ediyorsa `max(published_at, fetched_at)` |
| `revision_of` | Aynı `valid_time` için önceki değer; revizyonlar silinmez |
| `snapshot_id`, `parser_version` | Provenance |

- Scraping ile elde edilen veride `known_time` doğal olarak `fetched_at`'tir. Kendi arşivin, toplamaya başladığın günden itibaren point-in-time kaynağın olur. **Toplayıcı her şeyden önce devreye alınmalıdır.**
- Kaynağın sunduğu geçmiş seriler (ör. 5 yıllık fiyat), `known_time = fetched_at` ile işaretlenir ve "geriye dönük alınmış" (backfilled) etiketi taşır. Bu kayıtlar, o tarihte gerçekten bilinmiş veri yerine geçmez.

Depolama: ham gövdeler için içerik-adresli dosya deposu; kayıtlar için kolon bazlı depo (ör. Parquet + DuckDB). Tek makinede başlanır, ölçümle büyütülür. Teknoloji kararları: [Core](Core.md) §11.

## 5. Kendini onarma döngüsü

```mermaid
flowchart TD
    H["Health Monitor"] -->|drift / hata / invariant ihlali| C["Capture<br/>headless tarayıcı + HAR"]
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

Terfi otomatik olabilir. Ancak bir öneriye V2 girdisi sağlayan adaptörlerde ilk terfiler kullanıcı onayıyla yapılır; güven oluştukça otomatiğe geçilir.

`★ Not:` Bu döngü, vizyon belgesindeki Controlled RSI'ın ilk somut ve ölçülebilir uygulamasıdır. Başarı ölçütü nettir: adaptör kullanılabilirlik oranı ve doğrulanmış kayıt oranı.

## 6. Veri güvenilirliği

### 6.1 Doğrulama seviyeleri

| Seviye | Ne zaman | Yöntem |
| --- | --- | --- |
| V0 | Keşif ve bağlam verisi | Şema ve aralık kontrolü |
| V1 | Analizde kullanılan veri | İç tutarlılık (ör. pay fiyatı × tedavüldeki pay ≈ fon büyüklüğü), süreksizlik, takvim tutarlılığı |
| V2 | Bir öneriye girdi olan veri | İkinci bağımsız kaynakla karşılaştırma; resmî kaynak varsa periyodik örnekleme |

Doğrulama yapılamazsa öneri engellenmez, ama `input_validation: unvalidated` etiketi taşır ve güven skoru düşer (Core §3.4).

### 6.2 Kaynak güvenilirlik skoru

- Her kaynak için geçmiş sapma oranı, kesinti oranı, gecikme ve revizyon sıklığı izlenir.
- Skor, aynı veri için kaynak seçiminde ve çelişki çözümünde kullanılır.
- **Bağımsızlık kontrolü:** İki kaynak aynı üst kaynaktan besleniyorsa (ör. ikisi de aynı veri sağlayıcısını gösteriyor) çapraz doğrulamada bağımsız sayılmaz. Bağımlılık ilişkisi kaynak kaydında tutulur.

### 6.3 Çelişki politikası

1. Kayıtlar silinmez; çelişki ayrı bir nesne olarak saklanır.
2. Resmî kaynak varsa ve gecikmesi kabul edilebilirse resmî kaynak esas alınır.
3. Yoksa güvenilirlik skoru yüksek kaynak esas alınır, çelişki öneriye etiket olarak taşınır.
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

- [ ] Adaptör sözleşmesi en az bir T1 ve iki T2 kaynağı için uygulanmış.
- [ ] Ham snapshot arşivi içerik-adresli; parser değişince arşiv ağa çıkmadan yeniden işleniyor.
- [ ] Drift tespiti, bilinçli bozulmuş bir snapshot ile test edilmiş (fault injection).
- [ ] Onarım döngüsü en az bir gerçek site değişikliğinde uçtan uca çalışmış ve audit log'da kayıtlı.
- [ ] V2 doğrulama en az bir veri türü için iki bağımsız kaynakla çalışıyor.
- [ ] Adaptör sağlık panosu: kullanılabilirlik, doğrulanmış kayıt oranı, onarım sayısı.

## 10. Kararlar

| Konu | Karar | Yeniden açma koşulu |
| --- | --- | --- |
| Altın snapshot seti | Her dataset için: (1) adaptör ilk doğrulandığında alınan snapshot'lar, (2) haftalık dönen bir örnek, (3) geçmişte drift veya hata üreten her snapshot (regresyon). Set içerik hash'iyle sabitlenir. Yeni sürüm hepsini aynı sonuçla parse etmek zorundadır; bilinçli şema değişikliği yeni beklenen çıktıyla kaydedilir | Set test süresini kabul edilemez uzatırsa örnekleme |
| Shadow run | En az 20 başarılı çekim **ve** en az 3 gün, hangisi sonra gelirse. Eşik veri türüne göre: ham fiyat/değer birebir; türetilmiş metrik göreli 1e-6; metin alanları normalize edilmiş eşitlik | Kaynak çok seyrek güncelleniyorsa yalnızca çekim sayısı |
| Metin kaynakları | Değer doğrulaması yerine provenance: kaynak URL, içerik hash'i, yayın zamanı, kaynak kimliği (ör. KAP bildirim numarası) ve kopya tespiti. Metinden çıkarılan sayısal iddialar ayrı `Record` olur ve normal V-seviyelerinden geçer | Yok |
| OEIN ile ilişki | Adaptör sözleşmesi, snapshot arşivi ve bitemporal şema ortak bir kütüphanedir (çalışma adı `econ-data-core`). InvestmentOS ve Open Economic Intelligence Network bu kütüphanenin tüketicileridir; uygulamalar ayrı kalır | Ortak kütüphanenin bakım maliyeti faydasını aşarsa |
| Ham arşiv retention | T1/T2 JSON yanıtları: süresiz, sıkıştırılmış (küçük ve point-in-time kaynağı). T3/T4 HTML ve render çıktıları: 180 gün; altın sete veya bir defter kaydına girdi olanlar süresiz. T5 LLM çıkarım girdi/çıktıları: süresiz (denetim) | Disk bütçesi aşılırsa önce T3/T4 süresi kısaltılır |
