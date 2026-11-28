# InvestmentOS Research — Araştırma motoru ve istihbarat modülleri

> **Sürüm:** 0.1 · **Tarih:** 29 Kasım 2026
> **Durum:** Tasarım taslağı, doğrulanmamış
> **İlgili:** [Vizyon](Vision.md) §5–§12, §16–§17 · [Core](Core.md) · [Quant](Quant.md) · [AI](AI.md) · [DataLayer](DataLayer.md)

## 1. Amaç

Vizyondaki araştırma kabiliyetlerini uygulanabilir modüllere çevirir: ortak araştırma nesneleri, zamansal dünya modeli, araştırma modları, departman çerçevesi, ileriye dönük ve nedensel araştırma, likidite, beklentiler, piyasa davranışı, sosyal ve davranışsal istihbarat, olay takvimi, alternatif veri, meta-istihbarat ve RSI.

Ortak kurallar:

- Her modül sonucunu §2'deki Research Exchange nesneleri olarak yayımlar; serbest metin çıktı yoktur.
- Hesaplar deterministik araçlarda yapılır; AI planlar, yorumlar ve sentezler ([AI](AI.md) §1).
- Her modülün çıktısı karar katkısı ölçülene kadar düşük ağırlıkla girer (iç tahmin piyasası, Vizyon §12).
- Modüller kod değil, çekirdek üzerinde çalışan yapılandırma, spec ve araştırma işleridir (Core §11.1-5).

## 2. Research Exchange nesneleri

Departmanlar yöntemlerini serbestçe seçer, ama ortak nesne sözleşmesini kullanır. Nesneler append-only saklanır ve bitemporaldir.

| Nesne | Zorunlu alanlar | Core karşılığı |
| --- | --- | --- |
| `Evidence` | kaynak, `snapshot_id`, `valid_time`, `known_time`, birim, kalite (V0–V2), hesaplama referansı, `primary_source_id` | DataLayer `Record` + provenance |
| `Hypothesis` | iddia, mekanizma, varsayımlar, kapsam, destekleyen/çürüten `evidence_ref`, test planı, durum | Tez adayı |
| `Forecast` | hedef değişken, vade, olasılık/dağılım, yöntem, çözüm kriteri ve kaynağı | Core §3.5 tahmin kaydı |
| `ScenarioSet` | ayrık ve kapsayıcı senaryolar, olasılıklar (toplam 1), tetikleyiciler, erken uyarı göstergeleri, varlık etkileri | §6.4 |
| `Report` / `Signal` | bulgular, güven, bağımlılıklar, çelişkiler, önceki rapordan fark | — |
| `ResearchRequest` | alt problem, öncelik, Value of Information tahmini, veri ve yöntem gereksinimi, bütçe | Orchestrator görevi |
| `Decision` / `Thesis` | öneri, portföy etkisi, alternatifler, geçerlilik, risk | Core §3.4, §3.6 |

Bağımsızlık kuralı: aynı `primary_source_id`'ye dayanan kanıtlar ve raporlar sentezde bağımsız kanıt sayılmaz. Bu kural Validator ve iç tahmin piyasası ağırlıklarında uygulanır.

Zaman ölçeği kuralı: farklı vadelerdeki görüşler (ör. kısa vadede düşüş, uzun vadede yükseliş) çelişki sayılmaz; çelişki aynı hedef değişken ve aynı vade için tanımlıdır (Vizyon §19).

## 3. Zamansal dünya modeli (Temporal Knowledge Graph)

### 3.1 Model

| Öğe | İçerik |
| --- | --- |
| Varlık türleri | ülke, kurum (hükümet, merkez bankası, düzenleyici), şirket, kişi, sektör, ürün, tesis, enstrüman, politika, olay, taahhüt, kanıt |
| İlişki örnekleri | `issuer_of`, `subsidiary_of`, `supplier_of`, `customer_of`, `located_in`, `regulates`, `holds`, `member_of`, `committed_to`, `affects` |
| Zaman | Her düğüm ve kenarda `valid_from/valid_to` (dünyada geçerli olduğu) ve `known_time` (sistemin öğrendiği) |
| İddia türü | `observation`, `external_claim`, `forecast`, `causal_hypothesis`; türler birbirine karıştırılmaz |
| Çelişki | Çelişen iddialar silinmez; `contradicts` kenarıyla bağlanır ve kaynak güvenilirliğiyle birlikte görünür |
| Kimlik çözümü | Instrument kimlikleri (Core §3.1) ve kurum kimlikleri (ör. LEI, CIK) üzerinden; ticker/ISIN değişimi, birleşme, bölünme, delisting tarihli olaylardır |

### 3.2 Depolama kararı

Düğüm ve kenar tabloları Parquet/DuckDB'de bitemporal olarak tutulur; graf gezintisi Rust'ta yapılır. Ayrı bir graf veritabanı kullanılmaz. Yeniden açma koşulu: çok adımlı gezinti sorguları gecikme bütçesini karşılamazsa.

### 3.3 Aktarım zinciri

Vizyon §6'daki örnek (yaptırım → enerji arzı → fiyat → maliyet → marj → enflasyon beklentisi → tahvil → portföy) bir `Hypothesis` zinciri olarak tutulur. Her halka ayrı bir hipotezdir ve ayrı test edilir. Zincirin güveni, en zayıf halkadan yüksek olamaz.

## 4. Araştırma modları ve Recursive Research Engine

| Mod | Tetik | Bütçe sınıfı |
| --- | --- | --- |
| Reactive | Kullanıcı sorusu | Soruya göre; kullanıcı derinlik seçebilir |
| Proactive | Tetikleyiciler, takvim, veri sağlığı, tez durumu değişimi | Günlük üst sınır |
| Exploratory | Sistem kendi hipotezini üretir: anomali, açıklanamayan hareket, literatürde yeni yöntem | Haftalık sabit pay; boşa giden araştırma da ölçülür |

Recursive Research Engine kuralları:

- Problem alt problemlere (`ResearchRequest`) ayrılır; top-down ve bottom-up dallar açılır.
- Her dalın önceliği **Value of Information**'a göre belirlenir: yeni kanıtın mevcut bir kararı veya tahmini değiştirme olasılığı × kararın önemi ÷ beklenen maliyet.
- Durdurma kuralları: bütçe bitti, VoI eşiğin altına düştü, son N adım yeni kanıt üretmedi, derinlik sınırı aşıldı.
- Her araştırma karşıt hipotezi ve bağımsız doğrulamayı arar; bulunamadıysa bunu kaydeder.
- **Coverage audit:** Bir sorunun hangi departman, veri ve yöntemlerle incelendiği ve neyin incelenmediği rapora yazılır.
- **Research debt:** Ertelenen dallar kayıtlıdır ve daha sonra öncelik sırasına girer.
- **Knowledge decay:** Her bulgunun bir "taze kalma süresi" vardır; süresi geçen bulgu yeniden doğrulanmadan kullanılmaz.
- **Negative knowledge:** Çalışmadığı gösterilen yöntem, sinyal ve hipotezler gerekçesiyle saklanır; aynı fikir yeni kanıt olmadan tekrar denenmez.

## 5. Departman çerçevesi

Departman, kod değil yapılandırmadır:

```yaml
Department:
  id: global_liquidity
  version: 1
  scope: [central_bank_balance_sheets, treasury_cash, funding_markets, fund_flows]
  data: [source_id...]
  methods: [method_id...]               # Quant §2 yöntem kataloğu
  agents: [agent_id...]                 # AI §14
  forecast_targets: [target_id...]      # iç tahmin piyasasına katıldığı hedefler
  initial_weight: low
  owner_review: user
```

Yeni departman süreci: öneri (insan veya Meta Agent) → yapılandırma → değerlendirme seti ve shadow tahminler → düşük ağırlıkla katılım → ağırlığı tahmin performansıyla artar veya azalır.

Vizyon §5'teki birimlerin aşamalara eşlenmesi:

| Birim | Aşama | Not |
| --- | --- | --- |
| Makro ve mikroekonomi; para ve maliye politikası | 3 (nowcast/tahmin), 5 (departman) | Ekonometrik havuz Aşama 1'den |
| Global Liquidity & Capital Flow | 5 | §8 |
| Tahvil ve kredi; hisse ve şirket; ETF ve fon | 3 (Quant), 5 | |
| Emtia ve enerji; FX ve türevler; kripto | 3 (Quant), 5 | Opsiyon arşivi Aşama 1'den |
| Bankacılık ve gayrimenkul | 5 | |
| Jeopolitik ve hükümetler; ticaret ve üretim ağları | 5 | Bilgi grafiği §3 |
| Demografi; bilim ve teknoloji; iklim ve çevre | 5+ | Alternatif veri protokolü §14 |
| Alternatif veri ve OSINT | 5 | §14 |
| Piyasa davranışı ve teknik analiz | 3 (Quant) | §10 |
| Beklenti ve sosyal istihbarat | 5 | §9, §11 |
| Tarihsel ve nedensel araştırma | 3 (araçlar), 5 | §6.5, §7 |
| Forecasting & Quant; portföy, risk ve rekabet | 3 | [Quant](Quant.md) |
| Meta Research | 3 (Validator, Red Team), 6 | §15 |

## 6. İleriye dönük araştırma

### 6.1 Kabiliyetler

| Kabiliyet | Çıktı | Yöntem örnekleri |
| --- | --- | --- |
| Backcasting | Geçmiş olayın açıklaması (`Hypothesis` + `Evidence`) | Olay çalışması, nedensel analiz |
| Nowcasting | Henüz açıklanmamış verinin dağılımı | Dinamik faktör modelleri, bridge denklemleri, karma frekans (MIDAS) |
| Forecasting | Belirli vade için dağılım | Ekonometrik, ML, ensemble; Quant §2 |
| Foresight | `ScenarioSet` | Senaryo motoru §6.4 |
| Historical analogy | Benzer dönemler ve sonuç dağılımları | §6.5 |

### 6.2 Öncü göstergeler

Öncülük sabit bir etiket değildir. Her gösterge–hedef çifti için öncülük süresi ve gücü rejim bazında ve ileriye dönük olarak test edilir; sonuç rejim etiketiyle saklanır ve süresi dolunca yeniden test edilir.

### 6.3 Tahmin kuralları

- Her tahmin `Forecast` nesnesidir: dağılım veya aralık, çözüm kriteri, kaynak.
- Puanlama: Brier ve log loss (olasılık), CRPS (dağılım), aralık kapsaması; kalibrasyon eğrisi.
- Güncelleme Bayesci veya ensemble ağırlık güncellemesiyle yapılır; eski tahmin değiştirilmez, yeni sürüm eklenir.
- Her karmaşık tahmin modeli basit bir benchmark'a karşı (ör. rastgele yürüyüş, mevsimsel naif, konsensüs varsa konsensüs) ölçülür (Core ADR-011).

### 6.4 Senaryo motoru

```yaml
ScenarioSet:
  id, as_of, horizon
  question: "Önümüzdeki 6 ayda ABD enflasyon rejimi"
  scenarios:
    - id: disinflation_continues
      probability: 0.55
      conditions: [...]                 # tanımlayıcı koşullar (tez DSL ifadeleri)
      early_warnings: [...]             # erken uyarı göstergeleri
      asset_impacts: [{instrument_id, direction, distribution_ref}]
      actions: [...]                    # bu senaryoda değerlendirilecek eylemler
    - id: reacceleration
      probability: 0.30
    - id: other                         # kapsayıcılık için zorunlu artık senaryo
      probability: 0.15
  checks: {mutually_exclusive: true, exhaustive: true, sum_to_one: true}
  update_policy: bayesian
```

- Olasılıklar toplamı 1 olmak zorundadır; kapsayıcılık için "diğer" senaryosu zorunludur.
- Veri yoksa olasılık uydurulmaz: olasılık alanı aralık olarak verilir veya "belirsiz" işaretlenir.
- "Beklenen olay olmazsa, gecikirse veya zaten fiyatlanmışsa karar nasıl değişir?" sorusu her senaryo setinde ayrı bir bölümdür.
- Monte Carlo ve ensemble çalıştırmaları Quant §2 araçlarıyla yapılır.

### 6.5 Tarihsel benzerlik

- **Durum vektörü:** enflasyon, büyüme, faiz, borç, likidite, değerleme, emtia, jeopolitik ve pozisyonlanma göstergeleri; her biri o tarihte bilinen değerle (`as_of`).
- **Benzerlik:** standartlaştırılmış uzaklık; ağırlıklar soruya göre seçilir ve kaydedilir.
- **Çıktı:** en benzer dönemler, sonraki hafta/ay/çeyrek/yıl getirileri, düşüşleri ve toparlanmaları; örneklem büyüklüğü; bugünkü yapısal farklılıklar listesi.
- Küçük örneklem uyarısı zorunludur; benzerlik bir tahmin değil, tahmin için bir girdidir.

## 7. Nedensellik araç kutusu

| Yöntem | Ne zaman | Kritik varsayım | Zorunlu kontrol |
| --- | --- | --- | --- |
| Event study | Tarihli olayın fiyat etkisi | Olay penceresinde başka şok yok | Pencere duyarlılığı, placebo tarihleri |
| Difference-in-differences | Etkilenen ve etkilenmeyen gruplar varsa | Paralel eğilim | Olay öncesi eğilim testi |
| Synthetic control | Tek etkilenen birim | Donör havuzu uygunluğu | Placebo birimler |
| Instrumental variables | İçsellik şüphesi | Araç geçerliliği ve dışlama kısıtı | Zayıf araç testi |
| SVAR | Makro şokların aktarımı | Tanımlama kısıtları | Alternatif tanımlamalarla sağlamlık |
| Granger | Öngörülebilirlik | — | **Nedensellik kanıtı sayılmaz**; yalnızca öngörü iddiası olarak kaydedilir |
| Causal discovery (PC, FCI vb.) | Keşif | Nedensel yeterlilik vb. | Yalnızca hipotez üretir; tek başına sonuç değildir |
| SCM / Bayes ağları | Karşı-olgusal analiz | Grafın doğruluğu | Graf varsayımları açıkça kaydedilir |

Kurallar:

- Her nedensel iddia; tanımlama varsayımları, kullanılan veri, sağlamlık ve placebo sonuçlarıyla birlikte `causal_hypothesis` olarak saklanır.
- Karıştırıcı (confounder) adayları listelenir; listelenmemiş olması "yok" anlamına gelmez.
- Çok aşamalı etki (multi-order impact) zincir halinde tutulur (§3.3).

## 8. Global Liquidity & Capital Flow

Soru: hangi likidite nerede oluşuyor, hangi kanaldan geçiyor, nereye ulaşıyor, ne kadar kalıyor ve ne zaman geri çekilebilir?

| Kanal | Örnek veri (ABD, Aşama 1) |
| --- | --- |
| Merkez bankası bilançosu | Fed H.4.1 haftalık bilanço |
| Hazine nakdi | Daily Treasury Statement (TGA) |
| Para piyasası | New York Fed ON RRP ve referans oranlar |
| Hazine ihraç ve vade takvimi | Treasury ihale ve borç verileri |
| Banka kredisi ve rezervler | Fed H.8 |
| Fon ve ETF akışları | Herkese açık fon akış verileri (kaynak doğrulanacak) |
| Türev ve teminat | Vade takvimleri; CFTC pozisyon raporları |

Kurallar:

- **Stok ve akış ayrılır.** Her akış kaydı miktar, takvim, karşı taraf ve aktarım kanalını taşır.
- Çift sayım engellenir: aynı akış iki kanalda sayılmaz; piyasa değer artışı net sermaye girişi değildir; banka rezerv artışı doğrudan hisse piyasasına giren para sayılmaz.
- Vizyon §9'daki hedef çıktı tipi (belirli kanallardan beklenen likidite, destek penceresi, düzeltme riski penceresi, geçersizlik koşulları) bir `ScenarioSet` + `Forecast` kombinasyonu olarak üretilir. Örnek rakamlar her zaman "varsayımsal" etiketlidir.

## 9. Beklentiler ve fiyatlama

Dört katman ayrı tutulur: **gerçekleşen durum**, **konsensüs**, **fiyatın ima ettiği beklenti**, **sistemin bağımsız tahmini**.

| İma edilen beklenti | Kaynak türü |
| --- | --- |
| Faiz yolu | Fed funds vadeli işlemleri, OIS |
| Enflasyon beklentisi | Enflasyona endeksli tahvillerden breakeven |
| Getiri dağılımı | Opsiyon fiyatlarından risk-nötr dağılım (gerçek dünya olasılığı değildir; dönüşüm varsayımı kaydedilir) |
| Şirket beklentisi | Reverse DCF; ücretsiz konsensüs verisi varsa |
| Pozisyonlanma | CFTC COT, FINRA short interest, EDGAR Form 4 içeriden işlemler |
| Olay olasılıkları | Herkese açık tahmin piyasaları (kullanım şartlarına uygunsa) |

- **Expectation gap** = sistem tahmini − ima edilen beklenti; belirsizlik aralıklarıyla birlikte verilir.
- Fırsat yaşam döngüsü durum makinesidir: `discovered → validated → maturing → priced → exhausted`. Her geçişin kanıtı kaydedilir; alpha decay ve information half-life bu geçiş süreleri üzerinden ölçülür.
- Crowded trade, zorunlu akış (endeks değişimi, rebalancing, teminat çağrısı) ve reflexivity ayrı sinyal türleridir.

## 10. Piyasa davranışı ve teknik analiz

- Teknik göstergeler bildirimsel spec'tir (gösterge kütüphanesi); yeni gösterge eklemek derleme gerektirmez.
- Hiçbir gösterge baştan kabul veya reddedilmez. Test protokolü: varlık × vade × rejim bazında, maliyet sonrası, çoklu test düzeltmesiyle ([Quant](Quant.md) §4).
- Mikro yapı ve order flow verisi ücretsiz kaynaklarda sınırlıdır; erişilebilen kapsam kapsam beyanında gösterilir.
- Gamma exposure ve dealer hedge akışları tahmindir; varsayımlarıyla birlikte "tahmini" etiketi taşır, kesin bilgi olarak sunulmaz.

## 11. Sosyal ve kolektif istihbarat

- Yalnızca herkese açık kaynaklar ve kullanım şartlarına uygun erişim.
- Çıkarımlar: sentiment, anlatı takibi, dikkat, beklenti çıkarımı, kalabalık pozisyonlanması, bilgi yayılımı, manipülasyon işaretleri.
- Bot ve örneklem yanlılığı filtrelenir; sosyal medya tüm yatırımcıların temsilcisi sayılmaz.
- Kamuya açık tahmin yapan hesapların isabeti ölçülür ve kaynak güvenilirlik skoruna dönüşür.
- Sosyal sinyaller, karar katkısı ölçülene kadar V0 bağlam verisidir (DataLayer §6).

## 12. Davranışsal ve piyasa yapıcı istihbarat

| Bileşen | İçerik |
| --- | --- |
| Aktör profili | Ülke, hükümet, merkez bankası, şirket, yönetici, fon: geçmiş vaatler, gerçekleşme oranı, gecikme, kriz tepkisi, kısıtlar (hukuk, bütçe, siyasi baskı, fiziksel kapasite) |
| Tepki fonksiyonu | Merkez bankaları için politika tepki fonksiyonu tahmini; söylem–eylem uyumu |
| Konuşma analizi | Transkript; önceki söylemlerle metin farkı; piyasa beklentisine göre sürpriz; çapraz varlık tepkisi ve kalıcılığı (olay penceresi) |
| Taahhüt takibi | `committed_to` kenarları (§3); vade gelince gerçekleşme kaydı |

Profiller kalıcı karakter hükmü değil, güncellenebilir kanıta dayalı modellerdir. Gözlemlenemeyen pozisyonlar (ör. piyasa yapıcıların gerçek pozisyonu) kesin bilgi olarak sunulmaz.

## 13. Olay takvimi

```yaml
Event:
  event_id, type: rate_decision|data_release|earnings|auction|expiry|rebalance|election|...
  scheduled_time, actual_time           # planlanan ve gerçekleşen ayrı
  expectation: {consensus?, implied?, system_forecast_ref?}
  surprise_distribution_ref             # tarihsel sürpriz dağılımı
  historical_reaction_ref               # benzer olaylardaki fiyat tepkisi
  linked: {instruments: [...], theses: [...]}
  windows: {catalyst, impact, pricing, entry, exit, risk, invalidation}
```

- Takvim kaynaklardan otomatik keşfedilir (veri açıklama takvimleri, merkez bankası takvimleri, ihraççı bildirimleri, borsa ve endeks takvimleri).
- Kesin tarih zorunlu değildir; pencere ve koşul olarak tanımlanabilir.
- Yaklaşan olaylar tetikleyici motoruna (Core §3.3) bağlanır.

## 14. Alternatif veri

Her alternatif veri kaynağı aynı protokolden geçer:

1. Erişim ve hukuk: herkese açık mı, kullanım şartları, mahremiyet.
2. Temsil gücü ve örneklem yanlılığı.
3. Gecikme ve güncelleme sıklığı.
4. Tarihsel kapsam (yoksa kendi arşivinle ileriye dönük birikim).
5. Ölçüm hatası.
6. Ekonomik anlam: hangi değişkenin vekili, hangi mekanizmayla.
7. Maliyet sonrası tahmin katkısı (ileriye dönük test).

Katkı kanıtlanana kadar V0 bağlam verisidir. Aday kaynaklar Vizyon §21'dedir (Copernicus, NASA Earthdata, IMF PortWatch, GDELT vb.); her biri DataLayer kaynak kaydına bu protokolle girer. Atık su gibi dolaylı sinyallerden üretim veya sağlık çıkarımı ancak ölçüm ve ilişki doğrulandığında yapılır.

## 15. Meta Intelligence ve RSI

### 15.1 Meta Agent denetim listesi

Eksik araştırma, kaynak bağımsızlığı, nedensellik iddiaları, veri sızıntısı, hesap hatası, model yanlılığı, overfitting, fiyatlanma, zamanlama, karşıt görüş, fırsat maliyeti. Kullanıcının görüşü de test edilecek bir hipotezdir. Meta Agent, AI §14'teki `red_team` ajanının genişletilmiş halidir ve üreten modelden farklı bir modelle çalışır.

### 15.2 Post-mortem

Her çözülen tahmin ve kapanan pozisyon için kök neden sınıfı kaydedilir:

| Sınıf | Örnek |
| --- | --- |
| Veri | Yanlış veya gecikmiş veri, kaynak hatası |
| Araştırma | Eksik kapsam, kaçırılan kanıt |
| Nedensellik | Yanlış mekanizma |
| Tahmin | Doğru mekanizma, yanlış büyüklük |
| Zamanlama | Doğru yön, yanlış zaman |
| Karar | Doğru araştırma, yanlış pozisyon büyüklüğü veya IPS uyumsuzluğu |
| Şans | Karar o günkü bilgiyle doğru, sonuç kötü |

### 15.3 Research Tool Evolution Engine

Tekrarlanan araştırma işlemleri (ör. aynı sorgu + hesap dizisi) tespit edilir; sürümlü bir araca dönüştürülmesi önerilir. Yeni araç sandbox'ta test edilir, kaynak tüketimi ve lisansı kaydedilir, tool registry'ye girer ve AI §13 kataloğunda yayımlanır. Terfi AI §6 değerlendirme kapısından geçer.

### 15.4 RSI döngüleri

| Döngü | Ölçüm | Belge |
| --- | --- | --- |
| Adaptör onarımı | Kullanılabilirlik, doğrulanmış kayıt oranı | DataLayer §5 |
| Model ve prompt | Değerlendirme seti skorları, maliyet | AI §6 |
| Departman ağırlıkları | Tahmin puanları | Vizyon §12, bu belge §5 |
| Yöntem seçimi (meta-learning) | Hangi yöntemin hangi varlık, vade ve rejimde işe yaradığı | [Quant](Quant.md) §4 |
| Araç evrimi | Tekrar azaltma, süre ve maliyet | §15.3 |

Sınırlar Vizyon §17 ile aynıdır: sandbox, bağımsız test, kabul kriteri, sürümleme, audit log, geri alma, bütçe. Sistem başarı ölçütlerini kendi lehine değiştiremez.

## 16. Mimari kararlar (ADR)

| ADR | Karar | Gerekçe | Yeniden açma koşulu |
| --- | --- | --- | --- |
| ADR-RES-001 | Ortak Research Exchange nesneleri; serbest metin çıktı yok | Sentez, doğrulama ve ölçüm ortak sözleşme gerektirir | Yok |
| ADR-RES-002 | Bilgi grafiği DuckDB/Parquet tablolarında, gezinti Rust'ta | Ek veritabanı yok; bitemporal model zaten burada | Gezinti gecikme bütçesini aşarsa |
| ADR-RES-003 | Departmanlar yapılandırmadır; düşük ağırlıkla başlar | Kararlı çekirdek (Core ADR-014); ölçülmemiş görüşe ağırlık verilmez | Yok |
| ADR-RES-004 | Granger ve causal discovery nedensellik kanıtı sayılmaz | Metodolojik doğruluk | Yok |
| ADR-RES-005 | Senaryo setleri ayrık, kapsayıcı ve toplamı 1; "diğer" zorunlu | Sahte kesinliği önlemek | Yok |
| ADR-RES-006 | Alternatif ve sosyal veri, katkısı kanıtlanana kadar V0 | Gürültüye ağırlık verilmez | Yok |

## 17. Kararlar

| Konu | Karar | Yeniden açma koşulu |
| --- | --- | --- |
| Nowcast ilk hedefleri | ABD TÜFE, istihdam, GSYH büyümesi | Kullanıcı önceliği |
| Nowcast yöntemi | Dinamik faktör modeli + bridge denklemleri (Python işçisi, statsmodels); basit benchmark: son değer ve konsensüs (varsa) | Benchmark'ı geçemezse |
| Senaryo olasılıkları | Model tabanlı + yapılandırılmış uzman (AI) değerlendirmesi; ikisi ayrı gösterilir | Yok |
| Tarihsel benzerlik uzaklığı | Standartlaştırılmış Öklid + değişken ağırlıkları; Mahalanobis meydan okuyucu | İleri testte üstün olan kalır |
| Exploratory bütçe payı | Toplam araştırma bütçesinin sabit bir yüzdesi (başlangıç önerisi %10; kullanıcı tanımlı) | Keşif katkısı ölçülerek |
| Knowledge decay süreleri | Veri ailesine göre varsayılan (ör. piyasa: gün, makro: sonraki açıklama, yapısal: çeyrek); her bulguda değiştirilebilir | Yok |

## 18. Aşamalara eşleme ve kabul kriterleri

| Aşama (Core §10) | Kapsam |
| --- | --- |
| 2 | Research Exchange nesneleri, temel bilgi grafiği (enstrüman, ihraççı, olay), reactive mod, Validator + Red Team |
| 3 | Nowcast ve tahmin v1, senaryo motoru v1, tarihsel benzerlik, nedensellik araçları, olay takvimi v1, proactive mod |
| 5 | Departmanlar, likidite, beklentiler, davranış ve sosyal istihbarat, alternatif veri, exploratory mod |
| 6 | Tool Evolution Engine, meta-learning |

- [ ] Her modül çıktısı §2 nesnelerinden biri olarak şema doğrulamasından geçiyor.
- [ ] Aynı birincil kaynağa dayanan kanıtlar sentezde tek kanıt sayılıyor (test).
- [ ] Senaryo setlerinde toplam olasılık ve "diğer" senaryosu otomatik kontrol ediliyor.
- [ ] Her nedensel iddia varsayım ve sağlamlık sonuçlarıyla birlikte saklanıyor.
- [ ] Post-mortem kök neden sınıfları her çözülen tahmin için dolduruluyor.
