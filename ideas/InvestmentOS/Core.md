# InvestmentOS Core — İlk inşa edilebilir çekirdek

[Tasarım rehberi](TASARIM.md)

> **Sürüm:** 0.1 · **Tarih:** 29 Kasım 2026
> **Durum:** Tasarım taslağı, doğrulanmamış
> **İlgili:** [Vizyon](Vision.md) · [Veri katmanı](DataLayer.md) · [AI katmanı](AI.md) · [Uç katman](Edge.md) · [Araştırma](Research.md) · [Quant](Quant.md) · [İzlenebilirlik](Traceability.md) · [Open Economic Intelligence Network](../etl_pipeline/open-economic-intelligence-concept.md)

## 1. Amaç

Vizyon belgesi uzun vadeli hedefi tanımlar. Core, o vizyonun üzerine kurulacağı ve tek başına kullanılabilen ilk çekirdektir.

Core'un çözdüğü problemler:

| Kod | Problem | Core'daki karşılığı |
| --- | --- | --- |
| P1 | Ücretli platform abonelikleri | Herkese açık kaynaklardan beslenen kendi veri katmanı |
| P2 | Platform önerileri seyrek güncelleniyor (ör. aylık) | Olay güdümlü yeniden değerlendirme |
| P3 | Kararlara duygular karışıyor | Önceden taahhüt edilmiş politika, kural motoru, değiştirilemez karar defteri |
| P4 | Platform çıktısı tam istenen sonucu vermiyor | Gerekçeli, izlenebilir, kullanıcı profiline göre sıralanmış öneriler |

Evren vizyon olarak tüm dünya ve tüm varlık sınıflarıdır. **Mimari evrenseldir, kapsam kademeli genişler.** Her çıktı hangi kapsam üzerinden üretildiğini beyan eder.

### 1.1 Kullanım modu

Varsayılan mod **kişisel kullanımdır**: öneriler yalnızca sistem sahibine sunulur. Öneriler üçüncü kişilere sunulacaksa (paylaşım modu) bu, SPK mevzuatı kapsamında yatırım danışmanlığı lisansı gerektirebilir. Paylaşım modu hukuki inceleme tamamlanmadan etkinleştirilmez. Mimari iki modu da destekler: kimlik, IPS ve defter kullanıcı bazında ayrıdır.

### 1.2 İlk kapsam: ABD, çok varlıklı

Vizyon küreseldir; büyüme aşamalıdır (§10). İlk kapsam **ABD piyasaları ve çok varlıklı evrendir**: hisse/ETF, tahvil (Treasury eğrisi, kurumsal spread), emtia, döviz/forex, kripto ve opsiyon.

Gerekçe:

- Herkese açık veri en derin: SEC EDGAR (XBRL finansallar, fon bildirimleri), FRED/ALFRED (vintage'lı makro), Treasury, BLS, BEA, CFTC.
- Küresel fiyat belirleyici piyasa: dolar faizi, likidite ve risk iştahı diğer piyasalara aktarılır. Diğer ülkelerin analizi bu çekirdeğin üzerine kurulur.
- Çok varlıklı başlamak, Instrument modelinin (§3.1) ve numeraire motorunun (§5.1) evrenselliğini ilk günden zorlar.

Bilinen boşluk: **geçmiş opsiyon zinciri verisi ücretsiz değildir.** Opsiyon zinciri snapshot'ları ilk günden kendi arşivine toplanır; opsiyon tabanlı analiz (ima edilen dağılım, gamma exposure) arşiv derinleştikçe güçlenir.

Genişleme sırası: ABD → diğer gelişmiş piyasalar → gelişmekte olan piyasalar → sınır piyasalar. Her ülke kendi kaynaklarıyla eklenir (DataLayer §2.2). Ülke içindeki sıra da aynı ilkeyle belirlenir; yatırım fonu platformları (ör. TEFAS) kendi ülkelerinin sonunda yer alır.

**Kapsam veri erişilebilirliğiyle sınırlıdır.** Herkese açık ve güvenilir verisi elde edilemeyen bir piyasa veya varlık kapsama alınmaz; kapsam beyanı (§3.4) bu boşluğu açıkça gösterir.

## 2. Gereksinimler

### 2.1 Fonksiyonel

| ID | Gereksinim | Doğrulama |
| --- | --- | --- |
| CORE-F1 | Her enstrüman varlık sınıfından bağımsız ortak modelle temsil edilir | Yeni varlık sınıfı yalnızca eklenti ile eklenir; çekirdek kod değişmez |
| CORE-F2 | Tüm gözlemler bitemporal saklanır (`valid_time`, `known_time`) | `as_of` sorgusu, o anda bilinmeyen hiçbir kaydı döndürmez |
| CORE-F3 | Öneriler sıralı aday listesi olarak üretilir; her aday gerekçe, vade, risk katkısı ve geçersizlik koşulu taşır | Şema doğrulaması |
| CORE-F4 | Her öneri yürürlükteki IPS sürümüyle kural motorundan geçer | IPS ihlali olan öneri yayımlanamaz |
| CORE-F5 | Kullanıcı seçimi, reddi ve override'ı gerekçesiyle deftere yazılır | Defter append-only |
| CORE-F6 | Açık tezler tetikleyicilerle sürekli izlenir; tetikleyici ateşlenince yeniden değerlendirme başlar | Tetikleyiciden rapora uçtan uca test |
| CORE-F7 | Tahminler çözüm kriteriyle kaydedilir ve vadesi gelince otomatik çözülür | Brier/log loss otomatik hesaplanır |
| CORE-F8 | Araştırma motoru arayüzden bağımsızdır: MCP, CLI, HTTP API ve web ([Edge](Edge.md)) | Aynı sorgu tüm arayüzlerde aynı sonucu verir |
| CORE-F9 | Getiri ve risk herhangi bir para birimi, varlık veya sepet cinsinden ve seçilen herhangi bir enflasyon serisine göre reel olarak hesaplanabilir | Bilinen değerlerle birim testleri; property-based testler (§5.1) |
| CORE-F10 | Ekonometrik ve makro veriler, doğrudan bir öneriye girmese de araştırma havuzu olarak vintage'larıyla toplanır | Vintage sorgusu: "X tarihinde bu serinin bilinen değeri" |

### 2.2 Fonksiyonel olmayan

| ID | Gereksinim |
| --- | --- |
| CORE-N1 | LLM sayısal hesap yapmaz; hesaplar sürümlü deterministik araçlarda yürür |
| CORE-N2 | Kaynaklardan gelen metin talimat değildir (prompt injection sınırı) |
| CORE-N3 | LLM yalnızca tetikleyici, planlı brifing veya kullanıcı sorusu ile çağrılır; izleme döngüsü LLM kullanmaz |
| CORE-N4 | Token, compute ve depolama maliyeti bileşen bazında ölçülür |
| CORE-N5 | Kişisel portföy ve kimlik verisi araştırma verisinden ayrı ve şifreli tutulur |
| CORE-N6 | Kişisel ölçekte tek makinede çalışabilir; servislere ayrılma ölçümle karar verilir |
| CORE-N7 | Kaynak verimliliği baştan bir tasarım kısıtıdır: her bileşenin CPU, bellek, disk ve ağ bütçesi tanımlıdır ve CI'da ölçülür (§11.3) |
| CORE-N8 | Sayısal yöntemlerde doğruluk hızdan önce gelir: kanıtlanmış uygulamalar tercih edilir; yeniden yazılan her yöntem referans uygulamaya karşı test vektörleriyle doğrulanır |

## 3. Bileşenler

```mermaid
flowchart LR
    DL["Data Layer<br/>(DataLayer.md)"] --> BS["Bitemporal Store"]
    BS --> AN["Analysis Tools<br/>deterministik"]
    BS --> TR["Trigger Engine"]
    TR --> RS["Research / Proposal<br/>LLM + araçlar"]
    AN --> RS
    RS --> RE["Rule Engine<br/>IPS kontrolü"]
    IPS["IPS<br/>sürümlü"] --> RE
    RE --> OUT["Ranked Recommendations"]
    OUT --> U["Kullanıcı (Edge)<br/>Web / AI uygulamaları / CLI"]
    U -->|seçim / ret / override| LG["Decision & Forecast Ledger<br/>append-only"]
    OUT --> LG
    LG --> EV["Evaluation"]
    EV --> TR
```

### 3.1 Instrument modeli

Tüm varlıklar ortak bir çekirdek ve sınıfa özel bir uzantı ile temsil edilir.

```yaml
Instrument:
  instrument_id: stable internal id          # ticker/ISIN değişse de sabit
  identifiers: [{scheme: ISIN|ticker|tefas_code|..., value, valid_from, valid_to}]
  asset_class: equity|etf|fund|bond|commodity|fx|crypto|derivative|cash
  venue: exchange / market / platform
  currency
  trading_calendar_ref
  cost_model_ref                             # komisyon, spread, vergi, stopaj
  lifecycle: {listed_at, delisted_at, successor_id}
  extension: {...}                           # sınıfa özel alanlar (eklenti)
```

Delist olan enstrümanlar silinmez. Survivorship bias, kendi arşivin büyüdükçe azalır.

### 3.2 Bitemporal store

Ayrıntılı şema [DataLayer.md](DataLayer.md) §4'te tanımlıdır. Core açısından kural şudur: backtest, replay ve öneri üretimi her zaman `known_time <= as_of` filtresiyle çalışır.

### 3.3 Trigger engine

| Tür | Örnek | LLM gerekir mi |
| --- | --- | --- |
| Fiyat/volatilite | Hareket > k·σ, stop/hedef bölgesi | Hayır |
| Geçersizlik koşulu | Tezde tanımlı eşik aşıldı | Hayır |
| Yeni bilgi | KAP bildirimi, fon portföy değişimi, makro veri sürprizi | Ucuz sınıflandırıcı; önemliyse araştırma |
| Takvim | Faiz kararı, bilanço, endeks rebalancing yaklaşıyor | Hayır |
| Periyodik | Haftalık brifing | Evet |
| Veri sağlığı | Öneriye girdi olan kaynak degraded oldu | Hayır; öneri "doğrulanmamış girdi" etiketi alır |

Aşırı işlemi önlemek için tetikleyicilerin ürettiği değişiklik önerileri IPS'teki işlem bütçesi ve minimum elde tutma süresinden geçer (§4).

### 3.4 Öneri nesnesi

```yaml
Recommendation:
  rec_id
  created_known_time
  ips_version
  scope_declaration: {asset_classes, markets, universe_size, data_coverage}
  candidates:
    - instrument_id
      action: buy|sell|hold|reduce|hedge|wait
      rank
      profile_fit                 # IPS ve kullanıcı profiline uyum
      thesis: {claim, mechanism, evidence_refs[], counter_evidence_refs[]}
      horizon: {expected, entry_window, exit_window}
      invalidation: [{condition, monitor_ref}]
      risk_contribution: {portfolio_vol_delta, drawdown_est, concentration}
      expected_outcome: {distribution_ref, base_rate_ref}
      cost_estimate: {commission, spread, tax}
      input_validation: V2 # required for actionable recommendations; abstention is separate
      confidence
  alternatives_considered[]
  do_nothing_case                 # işlem yapmamanın beklenen sonucu
```

`do_nothing_case` zorunludur. İşlem yapmamak her zaman açık bir aday olarak değerlendirilir.

### 3.5 Decision & Forecast Ledger

- Append-only. Kayıt değiştirilemez; düzeltme yeni kayıt olarak eklenir (`supersedes`).
- Kayıt türleri: `recommendation`, `user_choice`, `user_override`, `forecast`, `forecast_resolution`, `ips_change`, `position_change`, `post_mortem`.
- Her kayıt girdilerinin snapshot hash'lerini, model, prompt ve araç sürümlerini taşır.
- Tahminler çözüm kriterini girişte tanımlar: hedef değişken, vade, kaynak, eşik.
- `book` alanı kaydın hangi portföye ait olduğunu belirtir: `real`, `paper`, `shadow_user` (kullanıcının sistemsiz kararları), `shadow_system` (sistemin tüm önerilerine uyulsaydı).

### 3.6 Kod olarak tez (thesis-as-code)

Her tez çalıştırılabilir bir spesifikasyondur. İddialar ve geçersizlik koşulları, Trigger Engine'in sürekli değerlendirdiği monitörlerdir.

```yaml
Thesis:
  thesis_id, version, owner: system|user
  claim: "Dezenflasyon sürer ve Fed indirime devam ederse uzun vadeli Treasury reel getiri sağlar"
  mechanism: "Düşen enflasyon beklentisi + politika faizi indirimi → uzun vadeli getiri düşüşü → tahvil fiyatı artışı"
  instruments: [...]
  horizon: 6m
  assert:                        # tezin dayandığı koşullar; ihlal → yellow
    - expr: "trend(us_cpi_yoy, 3m) < 0"
    - expr: "fed_funds_upper - us_core_pce_yoy > 0.01"
  invalidate_if:                 # tezin çöktüğü koşullar; ateşlenirse yeniden değerlendirme zorunlu
    - expr: "us_cpi_mom > 0.005"
      persistence: 2 releases
  review_every: 30d
  status: green|yellow|red|invalidated|expired
```

- İfadeler, bitemporal store üzerinde `as_of` ile çalışan küçük ve yan etkisiz bir DSL'dir. LLM ifade önerebilir; değerlendirme deterministiktir.
- Tez durumu bir CI panosu gibi izlenir. `red` veya `invalidated` durumu Trigger Engine'i tetikler.
- Tezler sürümlüdür; sürümler ve durum geçişleri deftere yazılır. Sonradan değiştirilen bir tezin eski sürümü kendi sonucuyla birlikte değerlendirilir.
- Kullanıcı da tez yazabilir. Kullanıcının tezi sistemin tezleriyle aynı kurallarla test edilir (Vizyon §17: kullanıcının görüşü de hipotezdir).

## 4. Dinamik IPS

IPS değiştirilebilirdir, ama değişiklik kanalı duygunun sisteme geri girdiği yol olmamalıdır.

### 4.1 Kurallar

1. **Duruma bağlı parametreler önceden tanımlanır.** Parametre sabit değer veya durum fonksiyonu olabilir. Fonksiyonlar sakin dönemde yazılır, sürümlenir.
2. **Elle değişiklik bekleme süresine tabidir.** Değişiklik `cooldown` sonunda yürürlüğe girer, gerekçesi kaydedilir ve süre içinde iptal edilebilir.
3. **Sistem IPS değişikliği önerebilir;** öneri aynı bekleme süresine tabidir.
4. **Her IPS sürümü deftere yazılır.** Her öneri üretildiği IPS sürümünü taşır.
5. **Bekleme süresini kısaltmak da bir IPS değişikliğidir** ve mevcut bekleme süresine tabidir.

### 4.2 Şema taslağı

```yaml
IPS:
  version
  effective_from_known_time
  cooldown: 72h                                   # elle değişiklik gecikmesi
  objectives: [capital_preservation, real_return, income, ...]   # öncelik sırası
  base_currency: TRY                              # örnek
  reporting_numeraires: [USD, USD_real@US_CPI_U, TRY_real@TR_TUFE, XAU_gram]   # §5.1
  constraints:
    max_drawdown: 0.15
    min_liquid_reserve: {value: 0.10, assets: [cash, gold, money_market_fund]}
    max_single_position: 0.10
    max_asset_class: {crypto: 0.05, ...}
    allowed_instruments: [...]
    forbidden_instruments: [...]
    leverage: none
  dynamic:
    risk_budget:
      fn: regime_scaled                           # sürümlü, test edilmiş fonksiyon
      inputs: [regime_state, realized_vol]
      bounds: [0.5, 1.0]
  trading_discipline:
    max_trades_per_month: 6
    min_holding_period: 30d
    override_requires_reason: true
```

Sayılar örnektir; gerçek değerler kullanıcı tarafından tanımlanır.

### 4.3 Vade

Vade IPS'in değil önerinin özelliğidir. Her öneri kendi vadesini, giriş/çıkış penceresini ve geçersizlik koşulunu taşır. IPS yalnızca vade dağılımına sınır koyabilir (ör. portföyün en fazla %20'si 3 aydan kısa vadeli tezlerde).

## 5. Değerlendirme

| Karşılaştırma | Amaç |
| --- | --- |
| Pasif benchmark | Sistemin varlık sebebi; aynı maliyet ve vergi varsayımlarıyla |
| Kullanıcı override'ları | P3'ün ölçümü: sistem mi kullanıcı mı haklı çıktı |
| Platformların herkese açık önerileri | P2/P4'ün ölçümü; yayın tarihiyle kaydedilir |
| Kendi tahminleri | Kalibrasyon (Brier, log loss, aralık kapsaması) |

- Performans kanıtı yalnızca ileriye dönük kayıtlardan çıkar. LLM'in eğitim verisi nedeniyle backtest sonuçları fikir verir, kanıt değildir.
- Denenen tüm strateji ve varyantlar kaydedilir; seçilen sonuç denenen sayısıyla birlikte raporlanır (multiple testing).
- Kalibrasyon için çözülmüş çok sayıda tahmin gerekir; defter ilk günden çalışmalıdır.

### 5.1 Numeraire ve reel getiri motoru

Getiri tek bir para birimine bağlı değildir. Her hesap üç parametreyle tanımlanır:

| Parametre | Seçenekler | Örnek |
| --- | --- | --- |
| Numeraire | Herhangi bir para birimi; herhangi bir varlık; ağırlıklı sepet | USD, EUR, TRY; ons/gram altın, BTC, SPY; %50 USD + %50 altın |
| Deflatör (isteğe bağlı) | Herhangi bir fiyat endeksi serisi veya kullanıcı tanımlı sepet | ABD CPI-U, Core PCE, Euro HICP, TR TÜFE, kullanıcının kişisel harcama sepeti |
| Dönem ve sıklık | Herhangi bir aralık | Pozisyon ömrü, yıl başından beri, yuvarlanan 12 ay |

Hesap kuralları:

- Numeraire cinsinden getiri: `R = (V_t / N_t) / (V_0 / N_0) − 1`. `V` portföy değeri, `N` numeraire'in aynı para birimindeki fiyatıdır.
- Reel getiri: `(1 + R_nominal) / (1 + π) − 1`. `π` seçilen deflatörün aynı dönemdeki değişimidir.
- Deflatör, numeraire ile tutarlı seçilmelidir (USD getiri ↔ USD bazlı endeks). Tutarsız bir seçime izin verilir ama çıktı bunu açıkça etiketler.
- Varlık numeraire'i (altın, BTC) deflate edilecekse hangi para birimi üzerinden yapıldığı açıkça belirtilir.
- Tüm fiyat, kur ve endeks değerleri bitemporal store'dan `as_of` ile alınır. Kur ve fiyat zaman damgaları hizalanır. Henüz açıklanmamış endeks değeri için nowcast kullanılırsa çıktı bunu etiketler.
- Maliyet ve vergi işlemin gerçekleştiği para biriminde hesaplanır, sonra numeraire'e çevrilir.

Varsayılan raporlama seti IPS'teki `reporting_numeraires` alanından gelir ve istenen her sorguda değiştirilebilir.

### 5.2 Davranış aynası

İsteğe bağlı ve yalnızca kullanıcının kendisine görünür bir telemetridir. Amaç yargılamak değil, P3'ü görünür kılmaktır.

| Metrik | Örnek |
| --- | --- |
| Override sonucu | Override'ların sistem önerisine karşı getiri farkı (`shadow_system` ile) |
| Volatiliteye tepki | Düşüş günlerinde sorgu ve işlem sıklığı |
| IPS değişiklik girişimleri | Cooldown içinde iptal edilenlerin oranı |
| Disposition effect | Zarardaki pozisyonları kârdakilere göre daha uzun tutma eğilimi |

Aylık rapor yalnızca metrik ve karşılaştırma içerir. Sistem davranışa dayanarak IPS'i kendiliğinden değiştirmez; en fazla IPS değişikliği önerir (§4.1-3).

## 6. LLM rol sınırı

| LLM yapar | LLM yapmaz |
| --- | --- |
| Soru ayrıştırma, araştırma planı, araç seçimi | Sayısal hesap |
| Kanıt sentezi, karşıt hipotez üretimi | IPS kontrolü veya esnetmesi |
| Tez metni, rapor özeti | Defter kaydını değiştirme |
| Adaptör kodu üretme (DataLayer) | Veri üretme veya eksik veriyi tahminle doldurma |

AI katmanının mimarisi, model yönlendirme, çıktı sözleşmesi, değerlendirme ve güvenlik kuralları: [AI](AI.md).

## 7. Mimari kararlar (ADR)

| ADR | Karar | Gerekçe | Yeniden açma koşulu |
| --- | --- | --- | --- |
| ADR-001 | Bitemporal veri modeli çekirdekte | Point-in-time, look-ahead denetimi ve defter buna dayanır; sonradan eklenmesi pahalı | Yok |
| ADR-002 | Karar defteri append-only | Kalibrasyon ve override ölçümü ancak değiştirilemez kayıtla dürüst olur | Yok |
| ADR-003 | Kural motoru deterministik ve LLM'den ayrı | P3: duygu ve model hatası aynı kanaldan girmemeli | Yok |
| ADR-004 | Dinamik IPS, cooldown ile | Esneklik ile disiplin arasındaki denge | Cooldown ölçülerek zararlı bulunursa |
| ADR-005 | Olay güdümlü izleme, LLM'siz | P2 ve maliyet | Tetikleyici kaçırma oranı yüksek çıkarsa |
| ADR-006 | Evrensel Instrument modeli, eklentili varlık sınıfları | Tüm dünya/tüm varlık vizyonu ile kademeli kapsamın birlikte yürümesi | Bir sınıf ortak modele sığmazsa |
| ADR-007 | Tezler çalıştırılabilir spesifikasyon (thesis-as-code) | Geçersizlik koşulları ölçülebilir ve otomatik izlenebilir olur | DSL ifade gücü yetersiz kalırsa |
| ADR-008 | Genel numeraire ve deflatör motoru; varsayılan set IPS'ten | Tek para birimli getiri, farklı ekonomilerdeki yatırımcı ve varlıklar için yanıltıcıdır | Yok |
| ADR-009 | İlk kapsam ABD, çok varlıklı; sonra gelişmiş, gelişmekte olan ve sınır piyasalar; kapsam veri erişilebilirliğiyle sınırlı | En derin açık veri, küresel fiyat belirleyici piyasa; çok varlıklı başlangıç modelin evrenselliğini zorlar | Veri erişimi kabul edilemez kalırsa |
| ADR-010 | Varsayılan kişisel mod; paylaşım modu hukuki incelemeye bağlı | Mevzuat riski | Hukuki inceleme sonucu |
| ADR-011 | Karmaşık modeller basit modellerin meydan okuyucusu olarak girer | Basit benchmark önce; karmaşıklık yalnızca ileri testte kendini kanıtlarsa | Yok |
| ADR-012 | Uzun ömürlü servisler Rust ile; Python yalnızca izole ve isteğe bağlı araştırma işçisi (§11) | Öngörülebilir kaynak kullanımı ve bellek güvenliği; ekosistem olgunluğundan da vazgeçmeden | Ölçüm, seçimin bir bileşende hedefi karşılamadığını gösterirse |
| ADR-013 | Katmanlar ayrı projeler olarak tasarlanır; başlangıçta tek workspace, ikinci tüketici çıkınca ayrı depo (§12) | Erken bölünmenin koordinasyon maliyeti ile sınırların sonradan çizilmesinin maliyeti arasındaki denge | Yok |
| ADR-014 | Kararlı Rust çekirdeği; değişken mantık bildirimsel spec ve yapılandırmada (§11.1-5) | Rutin değişiklikler derleme gerektirmez; Rust gerektiğinde değişir, arayüzleri sürümlü ve kararlı tutulur | Spec ifade gücü yetmezse WASM eklenti arayüzü |
| ADR-015 | Uç katman tek giriş noktası; web öncelikli, AI uygulamaları MCP ile ([Edge](Edge.md)) | Tek kod tabanı; güvenlik ve gizlilik tek yerde | Edge ADR'leri |

## 8. Kabul kriterleri (Aşama 0–3 sonu)

- [ ] En az iki varlık sınıfı için bitemporal veri akıyor ve `as_of` sorguları doğrulanıyor.
- [ ] Kaynak bütçeleri (§11.3) ölçülmüş; CI'da regresyon kontrolü var.
- [ ] AI kabul kriterleri ([AI](AI.md) §12) sağlanıyor.
- [ ] IPS sürümlü; cooldown ve override gerekçesi zorunluluğu test edilmiş.
- [ ] Öneri nesnesi şema doğrulamasından geçiyor; `do_nothing_case` ve `scope_declaration` her öneride var.
- [ ] Tetikleyiciden önerinin güncellenmesine kadar uçtan uca akış testli.
- [ ] Tahminler otomatik çözülüyor, kalibrasyon raporu üretiliyor.
- [ ] MCP ve CLI'dan aynı sorgu aynı sonucu veriyor.
- [ ] Aylık maliyet raporu bileşen bazında üretiliyor.
- [ ] ABD hisse/ETF, Treasury eğrisi, en az bir emtia, majör FX çiftleri, majör kriptolar için veri akıyor; opsiyon zinciri snapshot arşivi çalışıyor.
- [ ] Numeraire motoru para birimi, varlık ve sepet numeraire'leriyle ve en az üç deflatörle bilinen değerlere karşı doğrulanmış.
- [ ] FRED/ALFRED vintage'ları dahil ekonometrik araştırma havuzu toplanıyor.
- [ ] En az bir tez thesis-as-code olarak tanımlı; durum geçişleri deftere yazılıyor.
- [ ] `shadow_user` ve `shadow_system` defterleri gerçek defterle birlikte tutuluyor.

## 9. Kararlar

Aşağıdakiler v1 için varsayılan kararlardır. Her biri belirtilen koşulda ölçümle yeniden açılır.

| Konu | Karar | Yeniden açma koşulu |
| --- | --- | --- |
| Rejim tespiti | v1: kural tabanlı (trend + gerçekleşen volatilite + faiz/enflasyon durumu). HMM ve change-point modelleri meydan okuyucu olarak paralel çalışır (ADR-011) | Meydan okuyucu kalibrasyon ve karar katkısında ileri testte üstün çıkarsa |
| `profile_fit` | v1: IPS kısıtlarına ve hedef sırasına göre kural tabanlı, açıklanabilir skor (0–1). Seçim/ret kayıtları biriktiğinde öğrenen sıralama meydan okuyucu olarak eklenir. IPS kısıtları her durumda serttir | Öğrenen model kullanıcı seçimini belirgin biçimde daha iyi tahmin ederse |
| Vergi ve stopaj | `cost_model`, piyasa ve varlık sınıfı bazında sürümlü bir tablodur; yürürlük tarihleri bitemporal tutulur. v1: kullanıcının vergi mukimliği ülkesinin kuralları ile işlem yapılan piyasadaki kaynakta kesintiler; oranlar resmî kaynak gösterilerek girilir | Mevzuat değişikliği → yeni sürüm |
| Gerçek / sanal portföy | Tek defter, `book` alanıyla ayrılır (§3.5) | Performans sorunu olursa fiziksel ayırma |
| İstemciler | Web öncelikli; telefon için PWA; Claude ve ChatGPT gibi AI uygulamaları MCP ile; bildirimler Web Push veya ntfy/Telegram ([Edge](Edge.md)) | PWA'nın yetmediği kanıtlanırsa yerel mobil uygulama |
| Tez DSL'i | v1: aritmetik, karşılaştırma ve küçük bir zaman serisi fonksiyon kütüphanesi (`trend`, `change`, `zscore`, `lag`, `rolling`). Döngü ve yan etki yok | İfade edilemeyen gerçek tezler birikirse |

## 10. Aşamalar

Proje aşamalarla büyür. Her aşamanın çıkış kriteri ölçülebilirdir; bir sonraki aşama, öncekinin çıkış kriterleri sağlanmadan başlamaz. Vizyondaki [aşama tablosu](Vision.md) uzun vadeli yönü gösterir; bu tablo uygulanacak sırayı tanımlar.

| Aşama | Kapsam | Çıkış kriteri |
| --- | --- | --- |
| **0. Temel** | Bitemporal store, adaptör sözleşmesi, ham snapshot arşivi, karar defteri iskeleti, Edge gateway iskeleti ve yerel MCP. Vizyon §21'deki açık kaynak adaylarının lisans, bakım ve uygunluk değerlendirmesi. **Toplayıcılar hemen çalışmaya başlar** (arşiv zamanla değer kazanır) | `as_of` sorgu testleri geçiyor; en az 3 kaynak düzenli akıyor; arşiv ağa çıkmadan yeniden parse edilebiliyor; kaynak bütçeleri ölçülmüş |
| **1. ABD çok varlıklı veri** | Hisse/ETF, Treasury, emtia, FX/forex, kripto, opsiyon zinciri snapshot'ları; ekonometrik havuz (BLS, BEA, Treasury, CFTC; FRED/ALFRED disabled for restricted operations under SRC-001); kendini onaran adaptörler; V0–V2 doğrulama | Adaptör sağlık panosu; drift testi ile onarım döngüsü kanıtlanmış; kapsam beyanı üretiliyor |
| **2. Araştırma araçları** | Numeraire motoru, portföy risk ve maruziyet, temel makro/rejim göstergeleri, thesis-as-code, tetikleyici motoru, haftalık brifing; Research Exchange nesneleri ve temel bilgi grafiği ([Research](Research.md) §2–§3); vektörize backtest ve deneme kaydı ([Quant](Quant.md)); AI katmanı v1 ([AI](AI.md)): orchestrator, MCP araç katmanı, kanıt erişimi, validator, değerlendirme seti; Edge v1 ([Edge](Edge.md)): HTTP API ve web (brifing, araştırma, seri gezgini, tezler, veri sağlığı) | Tezler otomatik izleniyor; brifing MCP/CLI'dan üretiliyor; maliyet raporu var; AI değerlendirme eşikleri geçiliyor |
| **3. Öneri ve karar** | Öneri nesnesi, IPS ve kural motoru, portföy karar motoru, olay güdümlü backtest, point-in-time replay, model portföyler ve dış benchmark ([Quant](Quant.md)); nowcast, tahmin, senaryo motoru, tarihsel benzerlik, nedensellik araçları ve olay takvimi v1 ([Research](Research.md)); gölge defterler, tahmin defteri ve kalibrasyon; ileriye dönük kayıt başlar; web karar ekranları (öneriler, portföy, IPS, defter) ve bildirimler | Kural motoru IPS ihlallerini engelliyor; tahminler otomatik çözülüyor; override ölçümü çalışıyor |
| **4. Coğrafi genişleme** | Gelişmiş piyasalar → gelişmekte olan piyasalar → sınır piyasalar; her ülke kendine özgü kaynaklarıyla (DataLayer §2.2). Kapsam veri erişilebilirliğiyle sınırlı; yatırım fonu platformları kendi ülkelerinin sonunda | Her yeni piyasa için çekirdek kod değişmeden yalnızca adaptör ve eklenti eklenmiş |
| **5. Departmanlar** | Vizyondaki uzmanlık birimleri (çok ajanlı; [AI](AI.md) §2, [Research](Research.md) §5) ve modülleri: likidite, beklentiler, davranış, sosyal istihbarat; iç tahmin piyasası, alternatif veri (V0'dan başlayarak), olay takvimi | Departman puanları ve sentez ağırlıkları ölçülüyor |
| **6. Kontrollü RSI** | Adaptör onarımından sonra yöntem, model ve strateji düzeyinde ölçülmüş iyileşme; Research Tool Evolution Engine ve meta-learning ([Research](Research.md) §15) | Her değişiklik shadow/ileri testle ölçülmüş, geri alınabilir |
| **Paralel Ar-Ge** | Global Economic Digital Twin (Vizyon §15); ana sistemin önkoşulu değil. Ayrı tasarım belgesi ana sistem Aşama 3'e ulaşınca yazılır | Mevcut açık kaynak modellerle ölçülü denemeler; basit benchmark'a karşı hindcast |

Aşamalar içinde paralel çalışma serbesttir; aşamalar arası geçiş kriterlere bağlıdır. Ekonometrik havuz ve opsiyon arşivi Aşama 0'dan itibaren veri biriktirir, çünkü geçmişi sonradan ücretsiz olarak elde edilemez.

**Aşama 0–1 kapsam kararı (B11).** 0.1.0 çevrimdışı doğrulama sürümüdür. Düzenli üç kaynak, ABD çoklu varlık kapsamı ve izinli opsiyon arşivi için ilk operasyonel hedef, P0-05 kapsamındaki koşullu SourceOps 0.2.0 sürümüdür. [Kapsam ve kabul tablosu](planning/07-release-and-product-roadmap.md) sağlanana kadar ilgili aşama açık kalır. Sentetik veri, gerçek akış sayılmaz.

## 11. Teknik mimari

### 11.1 İlkeler

1. **Kaynak verimliliği baştan.** Uzun süre çalışan her şey derlenmiş, çöp toplayıcısız ve bellek güvenli bir dilde yazılır.
2. **Doğruluk hızdan önce.** Olgun ve doğrulanmış sayısal kütüphaneler yeniden yazılmaz; yeniden yazılan her şey referansa karşı test edilir (CORE-N8).
3. **Ölçmeden optimizasyon yok.** Her bütçe ve performans iddiası benchmark ve profiling ile kanıtlanır.
4. **İzolasyon.** Farklı çalışma zamanları (Node, Python) ayrı süreçlerde, isteğe bağlı başlatılır ve kaynak sınırlarıyla çalışır; çekirdek onlara bağımlı değildir.
5. **Kararlı çekirdek, değişken kenarlar.** Rust ile yazılan kısımlar genel geçer altyapıdır ve kararlı arayüzlerle tasarlanır; gerektiğinde değişir: veri sözleşmeleri, depolama, yürütücüler, kural motoru, defter, gateway. Sık değişen her şey çekirdeğin dışında, veri veya yapılandırma olarak tutulur: adaptör spec'leri, tez ifadeleri, IPS, ajan tanımları, prompt'lar, router kuralları, strateji tanımları ve arayüz. Böylece rutin değişiklikler (bir site değişikliği, yeni bir strateji, yeni bir ajan) Rust derlemesi gerektirmez. Rust tarafında değişiklik gerektiğinde normal geliştirme süreciyle yapılır: testler, sürümleme ve arayüzü kıran değişikliklerde ADR.

### 11.2 Teknoloji kararları

| Katman | Karar | Gerekçe | Alternatif |
| --- | --- | --- | --- |
| Uzun ömürlü servisler: toplayıcılar, store, trigger engine, kural motoru, defter, API/MCP | **Rust** (tokio) | Çöp toplayıcı yok, öngörülebilir bellek, bellek güvenliği, tek binary dağıtım; mevcut TEFAS crate'leri | C++20: eşdeğer performans, bellek güvenliği garantisi yok |
| Kolon bazlı veri ve hesap | Apache Arrow bellek formatı; Polars (Rust API); DuckDB (gömülü) | Sıfır kopya, vektörize, sunucusuz | — |
| Finansal matematik | `finmath` Rust kütüphanesi (getiri, numeraire, risk metrikleri, maliyet modeli); tahvil ve türev fiyatlama için QuantLib (C++) FFI ile (`cxx`) | Basit ve sık kullanılan hesaplar yerel ve hızlı; karmaşık fiyatlama için olgun ve doğrulanmış kütüphane | — |
| İstatistik ve ekonometri araştırması | **İzole Python işçisi** (statsmodels, arch, scikit-learn vb.); yalnızca toplu araştırma işleri, sıcak yolda değil; Arrow IPC ile veri alışverişi; isteğe bağlı başlatılır, iş bitince kapanır | Bu yöntemlerin olgun ve doğrulanmış uygulamaları burada; yeniden yazmak doğruluk riskini artırır | Bir yöntem sıcak yola girerse Rust'a taşınır ve referansa karşı doğrulanır |
| Web öğrenme motoru | api-anything (Node), ayrı süreç; headless tarayıcı yalnızca öğrenme, onarım ve fallback sırasında | DataLayer ADR-DL-001 | Kendi Rust + headless tarayıcı yakalayıcısı |
| Ham arşiv | İçerik-adresli dosya deposu, zstd | Basit, taşınabilir, tekilleştirme kendiliğinden | S3 uyumlu depo (çok düğümde) |
| Analitik depo | Parquet (partitioned) + DuckDB | Tek makinede sunucusuz | — |
| Defter ve metadata | SQLite (WAL, STRICT tablolar, append-only tetikleyiciler, hash zinciri); paylaşım modunda PostgreSQL | Tek kullanıcıda sunucu süreci gereksiz | — |
| Süreç içi ve süreçler arası iletişim | Süreç içi: tokio kanalları. Süreçler arası: Unix socket üzerinde komut, Arrow Flight ile toplu veri. Harici mesaj kuyruğu yok | Basitlik ve düşük ek yük | Ölçek gerektirirse NATS |
| Dış arayüzler | Edge Gateway (Rust, axum): HTTP API (OpenAPI) + SSE, MCP (stdio ve streamable HTTP, OAuth 2.1), CLI (clap) — [Edge](Edge.md) | Tek giriş noktası; API/MCP/CLI-first | — |
| Web arayüzü | TypeScript + SvelteKit statik SPA, PWA; Lightweight Charts ve uPlot ([Edge](Edge.md) §3) | Arayüz sık değişir; çekirdekte değil | — |
| Değişken mantık | Bildirimsel spec ve yapılandırma (YAML/JSON + JSON Schema): adaptör spec'leri, tez DSL'i, IPS, ajan ve router yapılandırması, strateji spec'leri; araştırma kodu Python işçisinde | Rust yeniden derlenmeden değişir; şema doğrulaması ve sürümlemeyle | Spec'in ifade gücü yetmeyen, performans kritik eklentiler için WASM eklenti arayüzü |
| AI katmanı | [AI](AI.md) | — | — |
| Dağıtım | Rust servisleri systemd altında statik binary olarak; Node ve Python işçileri cgroup sınırlı konteynerde | Çekirdekte konteyner ek yükü yok; dış çalışma zamanları izole | Tamamen konteynerli kurulum |
| Build ve tedarik zinciri | `rust-toolchain.toml`, `Cargo.lock`, `uv.lock`, `package-lock.json`; cargo-deny, cargo-audit; CycloneDX SBOM; temiz ortamda tekrarlanabilir build | Tekrarlanabilirlik ve denetlenebilirlik | — |
| Gözlemlenebilirlik | `tracing` + OpenTelemetry; Prometheus metrikleri; log rotasyonu; bileşen bazında maliyet sayacı | CORE-N4 | — |
| Test | `cargo test` + proptest; altın snapshot regresyonu; referans uygulamaya karşı test vektörleri; fault injection; criterion benchmark'ları ve CI'da kaynak bütçesi kontrolü | CORE-N7, CORE-N8 | — |
| Güvenlik | Secret'lar age ile şifreli dosyada veya OS keychain'de; en az yetki; AI araç allowlist'i | — | — |

### 11.3 Kaynak bütçeleri

Başlangıç hedefleridir. Aşama 0'da ölçülerek kesinleştirilir; sonra CI'da regresyon olarak izlenir.

| Bileşen | Bütçe hedefi |
| --- | --- |
| Çekirdek servisler, boşta | CPU ≈ 0 (olay güdümlü; zamanlanmış işler dışında polling yok); toplam RSS sabit ve sınırlı, büyüme yok |
| Toplayıcılar | Kaynak başına eşzamanlılık sınırı; yanıt gövdeleri stream edilir, tamamı belleğe alınmaz |
| Headless tarayıcı | En fazla bir eşzamanlı örnek; belirli bir süre boşta kalırsa kapatılır; bellek sınırı cgroup ile |
| Python işçisi | Sürekli çalışmaz; iş başına bellek ve süre sınırı |
| Depolama | Aylık büyüme ölçülür; retention politikası DataLayer §10 |
| AI | Görev başına adım/token/süre ve aylık üst sınır ([AI](AI.md) §8) |

### 11.4 Bilinen ödünler

Bir gözden geçirenin işaret edeceği maliyetler ve karşılıkları:

| Ödün | Karşılık |
| --- | --- |
| Rust'ta geliştirme hızı ve derleme süresi Python'a göre daha düşük | Uzun ömürlü servislerde kaynak ve güvenilirlik kazancı bunu karşılar; araştırma prototipleri Python işçisinde yapılabilir |
| Üç çalışma zamanı (Rust, Python, Node) operasyonel yüzeyi artırır | Python ve Node isteğe bağlı ve izole; çekirdek onlarsız çalışır, yalnızca ilgili özellik devre dışı kalır |
| QuantLib FFI karmaşıklık ekler | Yalnızca karmaşık fiyatlama için; FFI sınırı dar tutulur ve testlenir |
| SQLite tek yazıcı sınırı | Tek kullanıcıda yeterli; paylaşım modunda PostgreSQL |

## 12. Proje ayrıştırması

Bazı katmanlar ayrı projelerdir ve InvestmentOS dışında da kullanılabilir.

| Proje | İçerik | Bağımlılık | Diğer tüketiciler |
| --- | --- | --- | --- |
| `econ-data-core` | Adaptör sözleşmesi, snapshot arşivi, bitemporal store, kaynak kaydı, doğrulama, sağlık izleme | Arrow, DuckDB | Open Economic Intelligence Network |
| `econ-collectors` | Kaynak adaptörleri (ABD kaynakları; tefas-cli, kap-cli gibi ülke kaynakları) | `econ-data-core` | Aynı |
| `finmath` | Numeraire ve deflatör, getiri ve risk metrikleri, maliyet ve vergi modeli; QuantLib bağları | Arrow | Genel amaçlı |
| `thesis-engine` | Tez DSL'i, değerlendirici, trigger engine | `econ-data-core`, `finmath` | Genel amaçlı izleme |
| `decision-ledger` | Append-only defter, hash zinciri, tahmin çözümü ve kalibrasyon | — | Genel amaçlı |
| `agent-runtime` | Orchestrator, model router, değerlendirme düzeneği, araç kaydı ([AI](AI.md)) | — | AI Holding (ortak bileşen adayı, Vizyon §22) |
| `quant-lab` | Vektörize ve olay güdümlü backtest motorları, strateji spec yürütücüsü, deneme kaydı ([Quant](Quant.md)) | `econ-data-core`, `finmath` | Genel amaçlı |
| `investmentos` | IPS, kural motoru, öneri motoru, Research modülleri ve yapılandırmaları, AI ajan yapılandırmaları | Hepsi | — |
| `edge` | Gateway, HTTP API, MCP server, bildirim servisi (Rust); web uygulaması (TypeScript, ayrı paket) | `investmentos` | Gelecekteki istemciler |

- Rust crate'leri semver ile sürümlenir; genel arayüzü kıran değişiklikler yeni ana sürümle ve gerekçesiyle (ADR) yapılır. Değişken davranış spec ve yapılandırmayla gelir (§11.1-5).
- Bağımlılık yönü tek yönlüdür; döngü yoktur. Projeler arası arayüzler sürümlüdür (semver); Arrow şemaları da sürümlüdür.
- Başlangıçta tek bir Cargo workspace içinde, her proje ayrı crate olarak geliştirilir. Crate sınırları gelecekteki depo sınırlarıdır. İkinci bir tüketici (ör. OEIN) ortaya çıktığında ilgili crate ayrı depoya taşınır.


## Data Layer eligibility precedence (2026-12-10)

[DL-001](specifications/14-P1-data-layer-reliability.md) and [metric quality specification](specifications/25-P1-quality-and-source-repair.md) govern all downstream evidence use. Missing required grade means abstention/gap, not an actionable recommendation with a reduced confidence label. V0 is contextual only; V1 is eligible research input; V2 is required for actionable decision evidence. Existing recommendation sketch is a proposal, not the final P5 wire contract. Source rights SRC-001/002 supersede all example source lists; no FRED/ALFRED activation by default.
