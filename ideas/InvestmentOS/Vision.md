# InvestmentOS — Autonomous, Self-Evolving Global Intelligence & Investment Research System

> **Proje vizyonu ve araştırma taslağı**  
> **Sürüm:** 0.1 · **Tarih:** 28 Kasım 2026  
> **Durum:** Fikir / ön tasarım / doğrulanmamış Ar-Ge hedefleri  
> **İlgili:** [Core](Core.md) · [DataLayer](DataLayer.md) · [Research](Research.md) · [Quant](Quant.md) · [AI](AI.md) · [Edge](Edge.md) · [İzlenebilirlik](Traceability.md)

## 1. Çıkış noktası

Investing.com, Seeking Alpha, TradingView, Morningstar, Finviz, Koyfin ve benzeri platformlar yatırım araştırması için yararlı araçlar sağlar. Ancak kişisel kullanımda çok sayıda abonelik edinmek, platformlar arasında geçiş yapmak ve araştırmanın bütününü elle birleştirmek istenmemektedir.

Amaç bu platformlardan birinin kopyasını geliştirmek değildir. Amaç, bunların işlevlerini gerektiğinde karşılayabilen fakat önceden tanımlanmış veri kaynakları, analizler ve göstergelerle sınırlı olmayan **kişisel, otonom, yapay zekâ destekli, kendi araştırma kabiliyetlerini geliştirebilen ekonomik ve finansal istihbarat sistemi** oluşturmaktır.

> Dünyada ne olduğunu, neden olduğunu, bir sonraki gelişmenin ne olabileceğini, ne zaman gerçekleşebileceğini, kimin hangi koşullarda etkileneceğini ve mevcut fiyatların bunları ne ölçüde yansıttığını araştır. Kanıtları birleştir, alternatif gelecekleri test et ve sonuçları denetlenebilir yatırım kararlarına dönüştür.

InvestmentOS bir yatırım araştırma kuruluşunun, küresel ekonomik gözlemevinin, nicel araştırma laboratuvarının ve sistematik portföy yönetiminin yazılımsal karşılığıdır. Finansal terminal yalnızca kullanıcı arayüzlerinden biridir. Bu belge geliştirme taahhüdü, kesin teknoloji seçimi veya doğrulanmış yatırım performansı değildir.

## 2. Hedefler ve sınırlar

- Kullanıcı araştırmanın alt başlıklarını tek tek tanımlamadan derin, çok disiplinli araştırma yapmak; bilinmeyen araştırma sorularını keşfetmek.
- Sadece geçmişi açıklamak yerine öncü sinyaller, nowcasting, forecasting, senaryo ve zamanlama araştırmalarıyla ileriye bakmak.
- Nedensellik, aktör davranışları, ekonomik aktarım mekanizmaları ve fiyatlanan beklentileri birlikte incelemek.
- Kullanıcının görüşünü otomatik onaylamamak; karşıt görüşleri ve belirsizlikleri göstermek.
- Mevcut yatırım stratejilerini keşfetmek, yeniden üretmek, değerlendirmek ve yeni stratejiler geliştirmek.
- Sistematik, duygulardan arındırılmış portföy kararları; tavsiye ve kararları gerekçeleriyle geriye doğru izlemek.
- Ücretsiz ve hukuka uygun kaynaklardan azami fayda; ücretli kaynakları yalnızca değerleri gerekçelendirildiğinde kullanmak.
- Yeni veri, model, araç, bilimsel yöntem ve uzmanlık alanlarını doğrulayarak sisteme eklemek.
- Telefon başta olmak üzere farklı istemcilerden erişim; ağır hesaplamaları uygun sunucuya bırakmak.

İlk amaç kişisel araştırma ve karar desteğidir. Broker, borsa, üçüncü kişilere yatırım danışmanlığı veya otomatik gerçek para işlem platformu olmak zorunlu değildir. İleride emir yürütme istenirse ayrı, açıkça yetkilendirilmiş ve risk kontrollü bir katman olarak ele alınır.

**Kullanım modu:** Varsayılan kişisel kullanımdır. Önerilerin üçüncü kişilere sunulması yatırım danışmanlığı mevzuatına (Türkiye'de SPK) tabi olabilir; bu mod hukuki inceleme olmadan etkinleştirilmez. Ayrıntı: [Core](Core.md) §1.1.

## 3. Tasarım ilkeleri

| İlke | Anlamı |
| --- | --- |
| Research / Evidence First | İddiaları kaynak, veri, hesaplama ve yöntemle ilişkilendirmek. |
| Forward-Looking | Yalnızca dikiz aynasından bakmamak. |
| Causal / Temporal / Probabilistic | Neden, zaman ve belirsizliği birlikte değerlendirmek. |
| Multidisciplinary | Finans dışındaki bilimlerden ve verilerden yararlanmak. |
| Intellectual Independence | Kullanıcıya, popüler görüşlere ve önceki sonuçlara körü körüne bağlanmamak. |
| Open Source / OSINT / Free First | Hukuka uygun ücretsiz seçeneklerden azami fayda; ücretliyi gerektiğinde seçmek. |
| Source / Model / Technology Agnostic | Tek kaynak, model, framework veya dile bağımlı olmamak. |
| Local / Self-Hosted Friendly | Veriyi ve altyapıyı mümkün olduğunca kullanıcı kontrolünde tutmak. |
| API / MCP / CLI First | Araştırma motorunu arayüzden bağımsız kullanabilmek. |
| Reproducibility / Traceability | Araştırmaları tekrarlamak, karar zincirini denetlemek. |
| Adaptive / Resource Efficient | Göreve uygun efor, maliyet, zaman, bellek ve enerji kullanmak. |
| Controlled Self-Evolution | Yeni kabiliyetleri bağımsız testlerle, geri alınabilir biçimde eklemek. |
| Robust Decisions | Tek tahmine bağımlı kalmadan riskleri yönetmek. |
| Mobile Accessible | Her yerden sade arayüzle erişebilmek. |

Sermaye korunması, beklenen getiri, risk, likidite, vade, vergi, fırsat maliyeti ve araştırma maliyeti birlikte değerlendirilir. Öncelikleri kullanıcının yatırım politikası belirler; maksimum getiri tek hedef değildir.

## 4. Kavramsal mimari

```mermaid
flowchart TD
    U["Telefon / Web / Desktop / ChatGPT / Claude / CLI"] <--> A["Secure API / MCP / SDK"]
    A <--> O["Autonomous Research Orchestrator"]
    O <--> D["Independent Research Departments"]
    D <--> X["Research Exchange / Shared Evidence"]
    X <--> W["Temporal World Model"]
    W <--> F["Financial & Alternative Data Platform"]
    F <--> S["Open Data / OSINT / Optional Paid Sources"]
    X <--> Q["Quant & Strategy Laboratory"]
    X <--> T["Global Economic Digital Twin - R&D"]
    Q --> I["Investment Synthesis & Decision Engine"]
    T --> I
    X --> I
    I --> R["Portfolio Policy / Risk / Independent Audit"]
    R --> P["Reports / Recommendations / Model Portfolios"]
    P --> A
    P --> L["Decision Ledger / Outcomes"]
    L --> M["Meta Intelligence / Controlled RSI"]
    M --> O
    M --> D
    M --> Q
```

Ana sistemler bağımsız olarak gelişebilir. Her bölüm ilk günden ayrı servis veya LLM ajanı olmak zorunda değildir. Fiziksel mimari, prototipler ve ölçümlerle belirlenir.

## 5. Küresel araştırma evreni

Uzmanlık birimleri kendi kaynaklarını, araçlarını, modellerini, yöntemlerini, raporlarını ve araştırma gündemlerini kullanabilir.

| Birim | Araştırma konuları |
| --- | --- |
| Makro ve mikroekonomi | Büyüme, enflasyon, istihdam, verimlilik, arz-talep, fiyatlama gücü, döngüler. |
| Para ve maliye politikası | Faiz, QE/QT, para arzı, vergi, teşvik, bütçe, kamu harcaması, borç. |
| Global Liquidity & Capital Flow | Para, kredi, rezerv, repo, fonlama, teminat, küresel likidite, sermaye hareketi. |
| Tahvil ve kredi | Getiri eğrisi, duration, convexity, spread, temerrüt, ihraç, refinansman. |
| Hisse ve şirket | Finansallar, FCF, ROIC, büyüme, değerleme, rekabet, sermaye tahsisi. |
| ETF ve fon | Endeks metodolojisi, aktif/pasif, portföy içeriği, örtüşme, faktör, masraf, akış. |
| Emtia ve enerji | Petrol, gaz, metal, altın, tarım, stok, üretim, vadeli eğri, darboğaz. |
| FX ve türevler | Döviz, carry, opsiyon, vadeli işlem, volatilite, hedging. |
| Kripto | On-chain, likidite, piyasa yapısı, regülasyon. |
| Bankacılık ve gayrimenkul | Kredi döngüsü, sistemik risk, konut, mortgage, REIT. |
| Jeopolitik ve hükümetler | Ülkeler arası ilişkiler, ittifak, yaptırım, savaş, seçim, tarife, mevzuat, diplomasi. |
| Ticaret ve üretim ağları | İthalat/ihracat, tedarikçi/müşteri, girdi-çıktı, lojistik, ikame. |
| Demografi ve toplum | Nüfus, göç, yaşlanma, iş gücü, tüketim, kamuoyu. |
| Bilim ve teknoloji | AI, robotik, çip, ilaç, biyoteknoloji, nükleer, enerji, patent, bilimsel yayın. |
| İklim ve çevre | Afet, su, kuraklık, hava, tarım, enerji talebi. |
| Alternatif veri ve OSINT | Uydu, sensör, lojistik, iş ilanı, ihale, patent, sosyal medya. |
| Piyasa davranışı ve teknik analiz | Fiyat, hacim, psikoloji, trend, mikro yapı, order flow. |
| Beklenti ve sosyal istihbarat | Konsensüs, fiyatlanan beklenti, anlatı, duygu, dikkat. |
| Tarihsel ve nedensel araştırma | Krizler, tarihsel benzerlik, olay çalışması, neden-sonuç, koşullu test. |
| Forecasting & Quant | İstatistik, ekonometrik tahmin, ML, simülasyon, faktör, strateji. |
| Portföy, risk ve rekabet | Optimizasyon, stres, model portföy, dış benchmark. |
| Meta Research | Kanıt, karşıt hipotez, kapsam, güvenilirlik, verimlilik. |

Liste üst sınır değildir. Yeni ekonomik gelişme veya yöntem keşfedildiğinde yeni bir uzmanlık birimi oluşturulabilir.

## 6. Veri istihbaratı ve zamansal dünya modeli

> Uygulama tasarımı: [DataLayer](DataLayer.md) — API-first, kendini onaran adaptörler, bitemporal depolama, riske göre doğrulama.

Kaynak keşfi ve ETL/ELT sürekli genişleyebilir. Aynı veri için mümkünse bağımsız sağlayıcılar, yedek kaynaklar, maliyet, güvenilirlik ve güncellik karşılaştırması tutulur.

- Ham kaydın kaynağı, olay/yayın/alım zamanı, birimi, para birimi, lisansı ve revizyon geçmişi.
- Entity resolution, ticker/ISIN değişiklikleri, şirket birleşmeleri, bölünmeler, temettüler ve delisting.
- Finansal hesap, fiyat, zaman serisi, belge, metin, coğrafi veri ve görüntü normalizasyonu; orijinal kayıtların korunması.
- Eksiklik, gecikme, tutarsızlık, veri zehirleme, kaynak bağımlılığı ve tekrar kaydı denetimi.
- Kaynak kesilirse alternatif sağlayıcı; yoksa sonucun kapsam ve güvenilirliğini açıkça düşürme.
- Kamuya açık olma, scraping veya yeniden dağıtım izni anlamına gelmez; lisans, erişim ve gizlilik şartları gözetilir.

**Temporal Knowledge Graph / World State:** ülkeler, şirketler, kişiler, sektörler, ürünler, tesisler, varlıklar, politikalar, olaylar, taahhütler ve kanıtlar ortak zamansal modelde ilişkilendirilir. İlişkinin ne zaman geçerli olduğu ile ne zaman bilindiği ayrılır. Gözlem, dış kaynak iddiası, tahmin ve nedensel hipotez ayrı türlerdir; çelişkiler silinmez.

Örnek araştırma zinciri: yaptırım → enerji arzı → fiyat → üretim maliyeti → şirket marjı → enflasyon beklentisi → tahvil → portföy etkisi. Her bağlantı ayrıca sınanır.

### Alternatif veri

Hedge fonların ve bilimsel araştırmacıların kullandığı yöntemler araştırılabilir:

- Uydu optik/SAR/termal görüntüleri, gece ışıkları, petrol tankları, maden/fabrika, otopark ve inşaat faaliyetleri.
- NDVI, bitki sağlığı, toprak nemi, yağış, hasat ve tarımsal verim.
- AIS/gemi trafiği, limanlar, navlun, uçuş ve ticaret akışları.
- Elektrik, su, hava kirliliği, atık su ölçümleri; uygun kanıtla üretim ve toplum sağlığına ilişkin dolaylı sinyaller.
- İş ilanı, patent, bilimsel yayın, üretim izni, ihale, fiyat, stok, arama eğilimi.
- Sosyal medya, anket ve halka açık forumlar.

Erişim, temsil, gecikme, ölçüm hatası, tarihsel kapsama, ekonomik anlam ve maliyet sonrası tahmin katkısı test edilir. Her alternatif veri ekonomik sinyal değildir; atık sudan üretim çıkarımı ancak ölçüm ve ilişki doğrulandığında yapılabilir.

## 7. Forward-Looking & Causal Intelligence

| Kabiliyet | İşlev |
| --- | --- |
| Backcasting | Geçmişte ne olduğunu ve nedenlerini araştırma. |
| Nowcasting | Henüz resmi olarak açıklanmamış mevcut durumu tahmin etme. |
| Forecasting | Belirli vade için ölçülebilir tahmin ve dağılımlar. |
| Foresight | Alternatif gelecekler, yapısal dönüşümler ve belirsiz riskler. |
| Causal Intelligence | Mekanizmaları, koşulları ve alternatif açıklamaları test etme. |
| Historical Analogy | Tarihsel benzerlik, farklılık ve sonuç dağılımları. |

Öncü, eşzamanlı, gecikmeli, beklentiye dayalı ve alternatif göstergelerin hangi rejimde ne kadar erken sinyal verdiği araştırılır. Öncülük sabit bir etiket değildir.

Causal inference/discovery, structural causal models, Bayesian networks, Granger predictability, SVAR, difference-in-differences, synthetic control, instrumental variables, counterfactual analysis, event study, system dynamics ve ABM gibi yöntemler kullanılabilir. Granger testi gerçek nedensellik ispatı değildir. Confounder, varsayım, tanımlanabilirlik ve örneklem sınırları incelenir.

Tarihsel benzerlik araştırmaları enflasyon, büyüme, faiz, borç, likidite, değerleme, jeopolitik, emtia ve pozisyonları birlikte değerlendirir. Sonraki hafta, ay, çeyrek, yıl ve çok yıllı getiri, düşüş ve toparlanmalar incelenir. Bugünkü yapısal farklılıklar göz önünde tutulur.

Diğer alanlar: market regime, structural break, contagion, cross-asset, multi-order impact, reflexivity, incentive/constraint analysis, oyun teorisi, bottleneck, substitution, risk transmission, early warning, black swan ve unknown unknowns discovery.

## 8. Behavioral & Market-Moving Intelligence

Ülkeler, hükümetler, merkez bankaları, şirketler, yöneticiler, fonlar ve yatırımcıların söylemleri ile eylemleri aynı olmayabilir.

Davranış profilleri geçmiş vaatler, gerçekleşme oranları, gecikme, başarısızlık, risk iştahı, kriz tepkisi, çıkar, stratejik hedef, hukuk, bütçe, siyasi baskı ve fiziksel kapasite ile oluşturulabilir. Şirketlerin yatırım/sermaye tahsisi ve yönetimin tahminleri; merkez bankalarının politika tepki fonksiyonu ve söylem-eylem uyumu araştırılır. Bunlar değişmez karakter hükümleri değil, güncellenebilir kanıta dayalı modellerdir.

Market-Moving Intelligence; CEO, merkez bankası başkanı, düzenleyici, hükümet, fon yöneticisi, gerçek market maker ve dealer'ları takip eder. Faiz değişmediği halde FED açıklamasındaki bir kelime veya büyük bir teknoloji şirketinin CEO konuşması piyasayı hareket ettirebilir.

Konuşma/transkript, soru-cevap, önceki söylemler, piyasa beklentileri, yeni bilgi, zaman damgası, çapraz varlık tepkisi, alternatif haberler ve etkinin kalıcılığı incelenir. Bilinmeyen piyasa yapıcı pozisyonları kesin bilgi olarak sunulmaz.

## 9. Global Liquidity & Capital Flow Intelligence

Likidite bağımsız araştırma departmanıdır. Sadece artış/azalış değil, **hangi likidite nerede oluşuyor, hangi kanallardan geçiyor, nereye ulaşıyor, ne kadar kalıyor ve ne zaman geri çekilebilir?** soruları önemlidir.

Merkez bankası bilançosu, QE/QT, rezerv, swap hattı, para arzı; hazine hesabı, kamu harcaması, vergi, ihraç ve borç vadeleri; banka kredisi, repo/ters repo, teminat, kaldıraç ve fonlama; küresel dolar likiditesi; ETF/fon akışları ve ülke/sektör rotasyonları; spread, derinlik, fiyat etkisi; endeks değişimi, türev vadesi, hedge, teminat çağrısı ve likidasyon incelenir.

Stok-akış ayrımı, miktar, takvim, karşı taraf ve aktarım mekanizması gösterilir. Banka rezerv artışı doğrudan borsaya giren para sayılmaz. Piyasa değer artışı net sermaye girişi değildir; aynı akış iki kez sayılmaz.

Hedef çıktı örneği: yıl sonuna kadar belirli kanallardan beklenen likidite miktarı (örneğin varsayımsal 350 milyar dolar), geçici ralli ihtimali, desteğin sona erebileceği dönem, mart ayı gibi bir düzeltme riski penceresi ve senaryonun geçersizlik koşulları. Bu gerçek piyasa tahmini değil, amaçlanan çıktı tipidir.

## 10. Beklentiler, teknik analiz ve sosyal istihbarat

### Market Expectations & Pricing Intelligence

Gerçek durum, piyasa konsensüsü, fiyatın ima ettiği beklenti ve sistemin bağımsız tahmini ayrıştırılır. İyi gelişme zaten fiyatlanmış veya beklenenden zayıf olabilir.

Reverse DCF, analist tahmin ve revizyonları, OIS/faiz vadeli işlemleri, tahvil eğrisi, opsiyon ima edilen dağılımlar, prediction market, anket, CFTC pozisyonu, short interest, içeriden işlemler, fon akışları ve geçmiş tepkiler araştırılabilir. Risk-nötr olasılık gerçek dünya olasılığı değildir.

Expectation gap, information asymmetry, crowded trades, forced flow, reflexivity, alpha decay, information half-life ve fırsatın keşif-doğrulama-olgunlaşma-fiyatlanma-tükenme yaşam döngüsü takip edilir.

### Market Behavior & Technical Intelligence

Teknik analiz baştan reddedilmez veya kabul edilmez. Ortak seviyeleri takip eden yatırımcı ve algoritmalar kendini gerçekleştiren beklentiler oluşturabilir. Göstergeler, trend, formasyon, destek/direnç, momentum, mean reversion, hacim, order flow, mikro yapı, short squeeze, stop hareketi, opsiyon gamma exposure ve tahmini dealer hedge akışları incelenir.

Hangi göstergenin hangi varlık, vade ve rejimde maliyet sonrası avantaj sağladığı test edilir; yeni göstergeler geliştirilebilir.

### Social & Collective Intelligence

Halka açık Reddit, X, YouTube, forumlar, uygun açık kanallar, Google Trends ve anketlerden sentiment, narrative tracking, attention, expectation extraction, crowd positioning, bilgi yayılımı, karşıt sinyaller ve manipülasyon araştırılır. Kamuya açık tahminlerin başarısı ölçülebilir. Botlar ve örneklem yanlılığı ayıklanmaya çalışılır; sosyal medya tüm yatırımcıların temsilcisi değildir. Erişim ve gizlilik şartları gözetilir.

## 11. Global Event Calendar, vade ve senaryolar

Faiz kararları, tutanak, konuşma, TÜFE/PMI/istihdam, seçim, bütçe, oylama, anlaşma, yaptırım vadesi, ihale, borç refinansmanı, bilanço, ürün lansmanı, endeks/ETF rebalancing, türev vadesi, OPEC, enerji stokları, USDA, FDA, klinik çalışma, bilimsel konferans ve mevsimsellik gibi önemli tarihler kendiliğinden keşfedilir.

Her olayın beklentisi, sürpriz olasılığı, tarihsel etkisi, ilgili varlıklar ve mevcut tezlere etkisi araştırılır.

Catalyst, impact, pricing, entry, exit, risk ve invalidation window ayrıştırılır. Kesin tarih zorunlu değildir; zaman penceresi, koşul ve belirsizlik gösterilir.

Scenario Engine olası gelecekleri, koşullu olasılıkları, getiri dağılımlarını, riskleri, erken uyarı ve alternatif eylem planlarını üretir. Beklenen olay olmazsa, gecikirse veya önceden fiyatlanmışsa karar nasıl değişmeli? Ayrık ve kapsamlı senaryoların olasılıkları tutarlı olmalı; veri yoksa sahte kesinlik üretilmemelidir.

Bayesian updating, istatistiksel/ekonometrik modeller, piyasa verileri, Monte Carlo ve ensemble ile tahminler güncellenebilir. Brier score, log loss, kalibrasyon eğrisi ve tahmin aralığı kapsaması ölçülür. Eski tahminler sonuç açıklandıktan sonra değiştirilmez.

## 12. Otonom araştırma ve birimler arası iletişim

- **Reactive:** kullanıcı sorusuna göre derin araştırma.
- **Proactive:** soru beklemeden risk, fırsat ve dünyadaki değişimlerin keşfi.
- **Exploratory:** kendi sorusunu/hipotezini üretme, literatür keşfi, deney ve yeni yöntem.

Recursive Research Engine araştırmayı alt problemlere ayırır, top-down/bottom-up araştırma yapar, eksik veri ve araç bulur, yeni dallar açar, karşıt hipotez ve bağımsız doğrulama arar. Coverage audit, research debt, knowledge decay, negative knowledge ve bilinmeyen araştırma soruları takip edilir. Efor; önem, risk, Value of Information, bütçe ve yeni kanıtın kararı değiştirme ihtimaline göre belirlenir. Sonsuz döngüler engellenir.

### Research Exchange

Her departman kendi yöntemini seçebilir ancak ortak veri sözleşmesi kullanır.

| Nesne | Alanlar |
| --- | --- |
| Evidence | Kaynak, zaman, veri sürümü, birim, kalite, hesaplama referansı. |
| Hypothesis | İddia, neden, varsayım, kapsam, destekleyen/çürüten kanıt. |
| Forecast / Scenario | Hedef, zaman, olasılık/dağılım, yöntem, çözüm kriteri. |
| Report / Signal | Bulgular, güvenilirlik, bağımlılık, çelişki, değişiklikler. |
| Research Request | Alt problem, öncelik, veri ve yöntem gereksinimi. |
| Decision / Thesis | Tavsiye, portföy etkisi, alternatif, geçerlilik, risk. |

Birimler birbirini tetikleyebilir: jeopolitik → emtia → enflasyon → tahvil → portföy. Event-driven iletişim, ortak evidence store ve zamansal grafik tekrarları azaltır. Aynı birincil kaynağa dayanan raporlar bağımsız kanıt sayılmaz.

Chief Research Officer/Orchestrator görev dağılımı ve adaptif eforu yönetir. Cross-Department Synthesis çelişkileri değerlendirir, önemli karşıt görüşleri korur. Meta Agent/Red Team ve Risk Manager nihai kararı bağımsız denetler. Karar basit çoğunlukla değil, kanıt kalitesi, uzmanlık, geçmiş güvenilirlik, bağımlılıklar ve yatırım politikasıyla verilir.

### İç tahmin piyasası

Sentezdeki "geçmiş güvenilirlik" ölçülebilir bir sayıdır:

- Her departman tahminlerini olasılık veya dağılım olarak, çözüm kriteriyle birlikte yayımlar.
- Tahminler çözüldüğünde proper scoring rule (log score veya Brier) ile puanlanır. Departmanın güvenilirlik puanı alan, vade ve rejim bazında ayrı ayrı güncellenir.
- Sentez ağırlıkları bu puanlardan türetilir (performans ağırlıklı ensemble). Yeni departmanlar düşük başlangıç ağırlığıyla girer ve ağırlığını kazanır.
- Aynı birincil kanıta dayanan departmanların tahminleri korelasyonlu kabul edilir; ağırlıklar bağımsızlığa göre düzeltilir.
- Puanlama kuralları departmanlar ve Meta Agent tarafından değiştirilemez (§17).

Bu mekanizma RSI'ın ikinci somut döngüsüdür; ilki veri adaptörlerinin kendini onarmasıdır ([DataLayer](DataLayer.md) §5).

## 13. Quantitative & Strategy Laboratory

LLM problemi tanımlar, yöntem seçer, deney tasarlar, araç geliştirir ve sonuç yorumlar; matematik doğrulanmış özel araçlarda yürütülür.

| Alan | Örnek yöntemler |
| --- | --- |
| Zaman serisi | ARIMA, GARCH, VAR, state space, Kalman, nowcasting. |
| Rejim | HMM, change point, anomali, structural break. |
| Olasılık | Bayesian, MCMC, Monte Carlo, ensemble. |
| Risk | CVaR, extreme value, copula, mutual information, stres testi. |
| Optimizasyon | Mean-variance, Black-Litterman, HRP, robust, convex/nonlinear. |
| Türev/tahvil | Black-Scholes, Heston, yield curve, duration, kredi modelleri. |
| Sinyal/ağ | Fourier, wavelet, graph theory, GNN. |
| Öğrenme | Gradient boosting, neural networks, RL, symbolic regression, genetic programming. |
| Fiziksel model | Computer vision, geospatial, enerji, üretim, iklim. |
| Karar | Expected utility, oyun teorisi, agent-based simulation. |

Akademik ve profesyonel çalışmalar yeniden üretilir. FCF, dividend growth, value, quality, momentum, faktör, trend following, risk parity, global macro, tactical, sektör rotasyonu, carry, istatistiksel arbitraj ve hedging gibi mevcut stratejilerin uygulanmaya değip değmediği araştırılır; yeni stratejiler, göstergeler ve kombinasyonlar keşfedilir. Kapasite, alpha decay, işlem maliyeti ve kırılganlık test edilir.

### Backtesting

Strategy, portfolio, event, regime-based, conditional, causal hypothesis, forecast ve decision backtesting; counterfactual simulation, walk-forward, out-of-sample ve forward test ayrı kabiliyetlerdir.

Faiz indirimi örneğinde resesyon, bankacılık krizi, düşen enflasyonla güçlü büyüme, yüksek değerleme, likidite genişlemesi ve önceden fiyatlanmış beklenti ayrı koşullardır. Her koşul için getiri/risk dağılımı, zaman, örneklem ve nedenler araştırılır. Koşullu backtest nedenselliği tek başına ispatlamaz.

### Point-in-Time World State Reconstruction

Geçmiş bir tarihte yalnızca o tarihte yayımlanmış finansallar, revize edilmemiş makro veriler, haberler, piyasa beklentileri, delist edilenler dahil yatırım evreni, fon içerikleri ve işlem koşullarıyla araştırma ve karar mekanizması replay edilebilir.

Look-ahead, survivorship, selection bias, data snooping, overfitting ve multiple testing denetlenir. Veri/model/prompt/araç sürümleri sabitlenir. Spread, komisyon, vergi, slippage, likidite, işlem saati ve kapasite dahil edilir. LLM'nin eğitiminden geçmiş sonucu biliyor olabilmesi ayrıca leakage problemidir; replay bunu tamamen çözmeyebilir. Kör testler, gerçek zamanlı tahmin ve karar kayıtları önemlidir.

Başarısız deneyler saklanır. Yeni yöntemler paper trading ve forward test ile denenir; çok sayıda deneyden tesadüfen başarılı olanların seçilmesi engellenir. Gerçek portföye geçiş ayrı risk ve doğrulama gerektirir.

## 14. Sistematik portföy yönetimi ve rekabet

Araştırma ile yatırım kararı ayrıdır. Ekonomik tahmin doğru olsa bile fiyatlama ve zamanlama yanlış olabilir. Portfolio Decision Engine kullanıcının hedef, vade, risk, nakit ihtiyacı, para birimi, vergi ve izinli araç politikasına göre karar verir.

Varlık, ülke, sektör, faktör maruziyeti; ETF look-through; korelasyon, konsantrasyon, kaldıraç, likidite, drawdown, tail risk, stres, hedging, vergi/kur/enflasyon sonrası getiri, fırsat maliyeti ve yeniden dengeleme araştırılır. FOMO, panik, anchoring, kayıptan kaçınma ve gereksiz işlemler azaltılır. İşlem yapmamak, nakit tutmak, beklemek ve görüş değiştirmek geçerli kararlardır. Risk politikası model tarafından kontrolsüz değiştirilemez.

### Model portföyleri

Global defensive, tactical, all-weather, FCF, dividend growth, deep value, quality, thematic, global macro, alternative data, AI-discovered, crisis opportunity, dynamic hedge ve kişiselleştirilmiş portföyler oluşturulabilir. Hisse, ETF, tahvil, emtia, döviz, nakit ve uygun türev ürünler araştırma evrenindedir.

Bileşen, ağırlık, seçim/elenme gerekçesi, vade, değişim koşulu, performans ve risk geçmişi saklanır.

### External Intelligence & Competitive Benchmarking

Yatırım platformlarının erişilebilir öneri/model portföyleri, hedge fonları, profesyonel yatırımcılar, fon yöneticileri, yatırım bankaları, analistler, sosyal medya tahminleri, akademik stratejiler, endeksler ve diğer AI sistemleri takip edilir.

Yayın zamanı, vade, gerekçe, revizyon ve gerçekleşme kaydedilir. 13F gibi gecikmeli/kısmi açıklamalar güncel tam portföy değildir. Ücretli içerik erişim kısıtları aşılmaz.

Aynı dönem, para birimi, kaldıraç, risk ve işlem maliyetiyle karşılaştırma yapılır. CAGR, Sharpe, Sortino, max drawdown, turnover, tracking error ve uygun pasif benchmark'lar kullanılır. Neden iyi/kötü performans gösterildiği ve başarılı dış yöntemlerin yeniden üretilebilirliği araştırılır.

## 15. Global Economic Digital Twin — bağımsız uzun vadeli Ar-Ge

Hava tahmininde atmosferin sayısal simülasyonu gibi dünya ekonomisinin gerçek verilerle sürekli güncellenen, çok disiplinli, yüksek kapsamlı bir simülasyonu araştırılabilir. Amaç birkaç makro değişken veya basit bir oyun değil; ekonomi ve finansal piyasalar arasındaki ilişkileri modelleyebilen genişletilebilir hesaplamalı dünya modelidir.

InvestmentOS bu simülasyonun başarıyla geliştirilmesine bağımlı olmamalıdır.

### Bilimsel yaklaşım

Agent-Based Computational Economics (ACE), Agent-Based Models (ABM), Complexity Economics, Stock-Flow Consistent (SFC), Computable General Equilibrium (CGE), DSGE, input-output networks, system dynamics, network economics, econometrics ve data-driven ML ayrı veya birlikte değerlendirilebilir. Tek bir model yerine doğrulanmış modellerin oluşturduğu sistem uygun olabilir.

### Alt modeller

- Hükümet, maliye, vergi, harcama, borç ve siyasi kısıtlar.
- Merkez bankası, bankalar, bilanço, para, kredi, rezerv ve likidite ağları.
- Şirket, üretim, kapasite, sermaye, yatırım, iş gücü, stok ve kârlılık.
- Hanehalkı, tüketim, tasarruf, gelir, demografi ve göç.
- Uluslararası ticaret, üretim ağları, lojistik, emtia, enerji, fiziksel kaynaklar.
- Teknoloji, inovasyon, verimlilik, ikame, iklim.
- Finansal piyasalar, fiyatlama, beklentiler, yatırımcı psikolojisi, risk, zorunlu akış.
- Jeopolitik, oyun teorisi, stratejik etkileşim ve adaptasyon.

Muhasebe ve stok-akış tutarlılığı, fiziksel kapasite, alt modeller arası zaman adımları ve veri sözleşmeleri kontrol edilir. Aynı etkinin iki kez sayılması engellenir.

```mermaid
flowchart LR
    W["Gerçek dünya gözlemleri"] --> A["Data assimilation / Kalibrasyon"]
    A --> E["Economic model ensemble"]
    E --> P["Alternatif ekonomik gelecekler"]
    P --> F["Varlık ve portföy etkileri"]
    E --> V["Hindcast / Forward test / Validation"]
    V --> A
```

Alternatif başlangıç koşulları, parametreler, politika ve arz şokları, aktör davranışlarıyla çok sayıda simülasyon yürütülebilir. Counterfactual, adversarial simulation, sensitivity, uncertainty propagation ve emergent behavior discovery uygulanabilir.

Atmosfer kendisi hakkındaki tahmini okuyup davranışını değiştirmez, ekonomik aktörler ise değiştirebilir. Veri gecikmesi, gözlemlenemeyen davranış, yapısal kırılma ve hesaplama maliyeti nedeniyle yüksek doğrulukta dünya ekonomisi simülasyonu çözülmüş bir problem değildir. Karmaşıklık tahmin başarısını garanti etmez. Basit benchmark, hindcast ve gerçek ileri test karşısında ölçülmelidir.

Aşamalar: mevcut modelleri çalıştır ve karşılaştır; seçili ülke/sektörleri kalibre et; para/kredi/üretim/ticaret ağlarını bağla; davranış ve beklentiyi ekle; çok ülkeli ensemble ve finansal aktarımı test et; sürekli güncellenen dijital ikizi geliştir.

Milyonlarca aktörün her birini LLM ile çalıştırmak gerekmez. Optimize matematik, paralel hesaplama, sparse graph, uygun çözünürlük ve donanım kullanılabilir. LLM model keşfi, deney ve yorumlamaya yardımcı olur.

### Kapsam dışı olası yan projeler

Bağımsız simülasyon motoru yeterince gelişirse ekonomi/strateji oyunu, politika simülatörü, eğitim veya bilimsel araştırma altyapısına dönüşebilir. Oyun fikri InvestmentOS gereksinimi veya geliştirme taahhüdü değildir. Oyun mekaniği bilimsel model doğruluğuyla karıştırılmamalıdır.

## 16. Model mimarisi ve araç setleri

| Model / araç | Görev |
| --- | --- |
| GPT / Claude / Gemini vb. | Derin araştırma, muhakeme, sentez ve eleştiri. |
| Yerel / küçük LLM | Düşük maliyetli sürekli görev, sınıflandırma, gizlilik. |
| Coding agents | Araç, adaptör, deney ve analiz kodu. |
| Embedding / reranking | Semantik arama, belge ve kaynak keşfi. |
| Computer vision / geospatial | Uydu, belge, görüntü, coğrafi veri. |
| Time series / econometric / graph / ML | Tahmin, risk, faktör, aktarım, anomali. |
| Deterministik araçlar | SQL, ETL, finansal hesaplama, istatistik, optimizasyon, simülasyon. |

Adaptive Model Router görev zorluğu, uzmanlık, geçmiş başarı, maliyet, gizlilik, gecikme ve donanıma göre model/efor seçer; alt ajanlar için de geçerlidir. Kritik araştırmalar bağımsız model veya yöntemlerle denetlenir. Sohbet abonelikleri ayrı API maliyetini otomatik karşılamaz.

Research Tool Evolution Engine tekrarlanan işlemleri doğrulanmış, sürümlü araçlara dönüştürür; tool registry, test, kaynak tüketimi, lisans, güvenlik ve kullanım geçmişi tutulur. Yeni araçlar sandbox'ta sınanıp doğrulandıktan sonra kullanıma alınır.

> Uygulama tasarımı: [AI](AI.md).

## 17. Decision Lineage, Meta Intelligence & RSI

```mermaid
flowchart TD
    E["Ham veri / Kanıt"] --> H["Hipotez / Nedensellik"]
    H --> R["Departman raporları"]
    R --> F["Tahmin / Senaryo / Test"]
    F --> D["Tavsiye / Karar / Portföy"]
    D --> O["Gerçekleşen sonuç"]
    O --> P["Post-mortem / Kök neden"]
    P --> M["Meta-Agent / RSI"]
    M --> T["Yeni yöntem / Araç / Model"]
    T --> V["Bağımsız validasyon"]
    V --> R
```

Her araştırma, tahmin, öneri ve portföy kararı zaman damgalı, sürümlü ve gerekçeli kaydedilir. Geçmiş bir ETF seçiminin nedeni, kanıtı, alternatifleri, tezin değişimi ve sonucu geriye doğru izlenebilmelidir. Sonuç bilindikten sonra eski kayıtlar değiştirilmez.

Meta Agent eksik araştırma, kaynak bağımsızlığı, nedensellik, veri sızıntısı, yanlış hesap, model yanlılığı, overfitting, fiyatlanma, zamanlama, karşıt görüş ve fırsat maliyetini denetler. Kullanıcının görüşü de test edilecek hipotezdir.

| Ölçüm | Amaç |
| --- | --- |
| Research / Causal Accuracy | Bilgi ve açıklamanın geçerliliği. |
| Forecast / Timing Accuracy | Tahmin ve vade başarısı. |
| Probability Calibration | Olasılıkların gerçekleşme oranıyla uyumu. |
| Decision Quality | O günkü bilgiyle karar uygunluğu. |
| Risk / Investment Performance | Maliyet ve risk sonrası sonuç. |
| Research Efficiency | Süre, token, hesaplama, maliyet ve karar katkısı. |

Recursive Self-Improvement (RSI): yeni kaynak, yöntem, model, araç, strateji ve birim keşfi; karşıt hipotez ve deney; negatif bilginin saklanması; meta-learning ile hangi yöntemin nerede çalıştığının öğrenilmesi. Hatalı veri, nedensellik, tahmin, zamanlama ve karar hataları ayrı kök nedenlere ayrılır.

RSI sınırsız değişiklik değildir. Sandbox, bağımsız test, kabul kriteri, sürümleme, audit log, rollback, bütçe ve güvenlik politikasıyla kontrol edilir. Sistem başarı ölçütlerini kendi lehine değiştiremez.

## 18. Kullanıcı deneyimi ve raporlama

Derin araştırma ile kullanıcıya sunulan ayrıntı bağımsızdır. Varsayılan kısa çıktı: öneri, gerekçe, vade, risk, belirsizlik ve görüşü değiştirecek koşul. İstendiğinde departman raporu, kaynak, kanıt, grafik, kod, ham veri ve hesaplamaya kadar inilebilir.

Örnek soru: "Önümüzdeki 12 ay için dünyada yatırım fırsatları nerede?" Sistem kapsamı kendisi belirleyerek makro, likidite, tahvil, emtia, hisse, döviz, sektör, ülke, teknoloji, jeopolitik, tarihsel koşullar, fiyatlanan beklentiler, takvim, senaryolar, portföy ve riskleri inceler.

Markdown/PDF/HTML, etkileşimli grafik, tablo, takvim ve dashboard; yaşayan yatırım tezleri, olay bazlı güncelleme, önceki rapordan fark; günlük/haftalık brifing, önemli bildirimler, gerçek/sanal portföy, araştırma arşivi, tahmin günlüğü; mobil sesli istek ve dinlenebilir raporlar desteklenebilir. Kullanıcı istemedikçe ayrıntı ve bildirim yağmuru olmaz.

## 19. Deployment ve mühendislik

> Uygulama tasarımı: [Edge](Edge.md) (istemciler ve AI uygulamaları), [Core](Core.md) §11 (teknik mimari).

Telefon en çok kullanılan istemci olabilir; bütün sistemin telefonda çalışması gerekmez. Web, desktop, mobil, ChatGPT, Claude, CLI ve ajanlar güvenli API/MCP/SDK üzerinden yerel bilgisayar, ev/ofis sunucusu, VPS, hybrid veya gerektiğinde harici GPU/compute servislerine bağlanabilir.

Kişisel ölçekli basit self-hosted kurulumdan başlanabilir; dağıtık servisler ihtiyaca göre ayrılır. Zaman ölçekleri saniye/dakikadan yıllara kadar değişir; batch, event-based scheduler, cache ve artımlı veri kullanılır. Kısa/uzun vadeli görüşlerin farklı olması otomatik çelişki değildir.

Mevcut projeleri doğrudan kullanmak, adaptörle bağlamak, kütüphane/fork/modül olarak almak, gerekiyorsa başka dile taşımak sıfırdan geliştirmeye tercih edilir. Python, C, C++, Rust, Go, Kotlin, Julia, R, SQL, CUDA vb. gerektiğinde kullanılabilir. Dil/framework kısıtı yoktur; optimizasyon profiling ve benchmark ile yapılır. Vektörizasyon, derlenmiş çekirdek, paralellik, streaming, columnar storage ve küçük modeller değerlendirilebilir.

Kişisel portföy ve kimlik verisi ayrılır; şifreleme, secret yönetimi, erişim kontrolü, backup, audit ve recovery; harici modele veri gönderimini sınırlandırma; prompt injection, veri zehirleme ve araç yetkisi kontrolleri uygulanır. Güvenilmeyen kaynak metinleri ajan talimatı değildir.

Observability ile birim/model bazında maliyet, hata, süre, güncellik, performans ve karar katkısı ölçülür. Kesintilerde retry, circuit breaker, alternatif sağlayıcı ve graceful degradation uygulanabilir.

## 20. Free First maliyet politikası

Yasal ve ücretsiz yapılabilecekler azami ölçüde gerçekleştirilir. Açık veri, OSINT, açık kaynak kod ve araştırmalar yeniden kullanılır. Ücretli veri yalnızca anlamlı kalite, tarihsel kapsama, hız, erişim veya lisans açığını kapatıyorsa alınır; ek değeri sürekli ölçülür. LLM, depolama, enerji, ağ ve sunucu maliyeti de hesaba katılır.

Küresel gerçek zamanlı veri, geçmiş opsiyonlar, piyasa derinliği, analist konsensüsü, detaylı tedarik ağı ve tüm alternatif verilerin ücretsiz edinilebileceği garanti değildir.

## 21. Başlangıç kaynakları ve mevcut projeler

Aşağıdaki kaynaklar değerlendirme adaylarıdır; lisans, bakım, erişim, sürüm, performans ve bağlantıların geçerliliği geliştirme öncesinde doğrulanmalıdır.

### Açık kaynak ve araştırma araçları

| Proje | Potansiyel kullanım |
| --- | --- |
| [OpenBB](https://github.com/OpenBB-finance/OpenBB) | Finansal veri ve adaptörler. |
| [Fincept Terminal](https://github.com/Fincept-Corporation/FinceptTerminal) | Terminal ve arayüz. |
| [Dexter](https://github.com/virattt/dexter) | Otonom finansal araştırma. |
| [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot) | Şirket analizi ve ajanlar. |
| [TradingAgents](https://github.com/TauricResearch/TradingAgents) | Çok ajanlı yatırım araştırması. |
| [Qlib](https://github.com/microsoft/qlib) / [RD-Agent](https://github.com/microsoft/RD-Agent) | Nicel araştırma, faktör, otomatik Ar-Ge. |
| [Lightweight Charts](https://github.com/tradingview/lightweight-charts) | Grafik. |
| [FinanceToolkit](https://github.com/JerBouma/FinanceToolkit) | Finansal hesaplama. |
| [vectorbt](https://github.com/polakowo/vectorbt) / [LEAN](https://github.com/QuantConnect/Lean) | Backtest. |
| [Riskfolio-Lib](https://github.com/dcajasn/Riskfolio-Lib) / [QuantStats](https://github.com/ranaroussi/quantstats) | Portföy, risk ve performans. |
| [yfinance](https://github.com/ranaroussi/yfinance) | Kişisel finansal veri; sağlayıcı şartlarına bağlı. |
| [QuantLib](https://github.com/lballabio/QuantLib) | Tahvil ve türev modelleme. |

### Veri

- [SEC EDGAR](https://www.sec.gov/edgar), şirket IR ve fon sağlayıcıları: finansallar, XBRL, fon bildirimi.
- [FRED](https://fred.stlouisfed.org/), [ALFRED](https://alfred.stlouisfed.org/): makro zaman serileri ve geçmiş vintages.
- [BIS](https://data.bis.org/), [IMF](https://www.imf.org/en/Data), [World Bank](https://data.worldbank.org/): kredi, borç, ülkeler ve finansal sistem.
- [ECB](https://data.ecb.europa.eu/), [Eurostat](https://ec.europa.eu/eurostat), [TCMB EVDS](https://evds2.tcmb.gov.tr/), [TÜİK](https://data.tuik.gov.tr/), [KAP](https://www.kap.org.tr/), [TEFAS](https://www.tefas.gov.tr/).
- [CFTC](https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm), [EIA](https://www.eia.gov/opendata/), [USDA](https://www.usda.gov/): pozisyon, enerji, tarım.
- [UN Comtrade](https://comtradeplus.un.org/), [OECD ICIO](https://www.oecd.org/en/data/datasets/inter-country-input-output-tables.html): ticaret ve girdi-çıktı.
- [GDELT](https://www.gdeltproject.org/), [IMF PortWatch](https://portwatch.imf.org/): olay ve lojistik.
- [Copernicus Data Space](https://dataspace.copernicus.eu/), [NASA Earthdata](https://www.earthdata.nasa.gov/): uzaktan algılama ve çevre.
- [OpenAlex](https://openalex.org/), [arXiv](https://arxiv.org/), [PubMed](https://pubmed.ncbi.nlm.nih.gov/): bilimsel literatür.

Borsalar, broker/kripto API'leri, Stooq, resmi gazeteler, kamu istatistikleri, patent ofisleri, RSS, haber ve sosyal medya da değerlendirilebilir. Liste bir sınır değildir.

### Ekonomik simülasyon

- [BeforeIT.jl](https://github.com/bancaditalia/BeforeIT.jl) ve [ABCredit.jl](https://github.com/bancaditalia/ABCredit.jl): ajan tabanlı makroekonomi ve kredi.
- [Oxford INET — Complexity Economics](https://www.inet.ox.ac.uk/research/programmes/complexity-economics): hesaplamalı karmaşık ekonomi.
- [IMF GIMF](https://www.elibrary.imf.org/view/journals/001/2013/055/article-A001-en.xml): küresel para/maliye modeli.
- [GTAP](https://www.gtap.agecon.purdue.edu/): çok bölgeli ve sektörlü ekonomi.
- [GEM-E3](https://web.jrc.ec.europa.eu/policy-model-inventory/explore/models/model-gem-e3/): ekonomi/enerji/çevre.
- [OpenSourcedMacroModels](https://github.com/dkgaraujo/OpenSourcedMacroModels): model keşfi.

Model erişimi ve modelin dayandığı veri lisansı ayrı incelenir.

## 22. Diğer proje fikirleriyle ilişki

[Open Economic Intelligence Network](../etl_pipeline/open-economic-intelligence-concept.md) ortak OSINT, veri keşfi, ETL ve ekonomik ilişki altyapısı için doğal adaydır. [AI Holding](../ai_holding.md) ortak orkestrasyon, adaptif efor, Meta-Agent, güvenilirlik, connector discovery ve RSI için adaydır. Dinamik GUI ve diğer AI istemcileri ortak araç altyapısından faydalanabilir.

Projeler birbirlerine zorunlu olarak bağımlı değildir.

## 23. Aşamalı geliştirme ve doğrulama

| Aşama | Hedef |
| --- | --- |
| Keşif | Açık kaynak adayları, veri koşulları, örnek araştırma ve benchmark. |
| Financial Data Core | Ücretsiz veri, point-in-time, kalite, provenance, ortak API. |
| Research Toolkit | Hisse, ETF, tahvil, makro, teknik, portföy, mevcut stratejiler. |
| Deep Research | Model router, departmanlar, kanıtlı rapor, kısa özet, karşıt kanıt. |
| Forecast & Quant Lab | Koşullu/causal backtest, canlı tahmin, senaryo ve kalibrasyon. |
| Global Intelligence | Likidite, davranış, jeopolitik, beklenti, olay, alternatif veri, dünya modeli. |
| Portfolio & Competition | Model portföy, dış benchmark, forward test, sistematik karar. |
| Continuous Intelligence | Olay tabanlı araştırma, yaşayan tez, proaktif fırsat, mobil. |
| Controlled RSI | Yeni araç/model/birim, bağımsız denetim ve ölçülmüş iyileşme. |
| Paralel Ar-Ge | Global Economic Digital Twin, ana sistemin önkoşulu değil. |

Sıra bağlayıcı değildir. İlk teslimat vizyonu sınırlamaz; kapsamı ve kabul kriterleri [Core](Core.md) tarafından tanımlanır. Uygulama aşamaları ve çıkış kriterleri: [Core](Core.md) §10. Başarı kriterleri: tekrarlanabilir kaynaklı analiz, as-of backtest, kanıttan karara ve sonuca geri izleme, gerçek zamanlı tahmin kalibrasyonu, maliyet sonrası benchmark, kısa gerekçeli çıktı, otomatik kapsam genişlemesi ve ölçülmüş kaynak tasarrufu.

## 24. Açık araştırma problemleri

Bunlar gerçek araştırma problemleridir ve kesin cevapları ölçümle ortaya çıkacaktır. Her biri için ilk sınanacak yaklaşım tanımlıdır:

| Problem | İlk yaklaşım | Belge |
| --- | --- | --- |
| Ücretsiz, yasal ve yeterince güncel veriyle ne kadar kapsam sağlanabilir? | ABD çok varlıklı kapsamla başla; her çıktıda kapsam beyanı zorunlu; kendi point-in-time arşivini ilk günden biriktir | [DataLayer](DataLayer.md) §4, [Core](Core.md) §1.2 |
| Fiyatlanmış beklentiler, nedensellik ve gözlemlenemeyen aktör davranışları ne ölçüde tanımlanabilir? | Yöntemleri önce iyi belgelenmiş tarihsel olaylarda event study, placebo ve falsification testleriyle doğrula; fiyatlanan beklentiyi piyasa ima edilen değerlerden (OIS, vadeli, opsiyon) ayrı ölç | §7, §10 |
| Karmaşık modeller basit benchmark'ları out-of-sample ve risk sonrası geçebilir mi? | Her karmaşık model basit bir modelin meydan okuyucusu olarak girer; yalnızca ileri testte üstünse terfi eder | [Core](Core.md) §9, ADR-011 |
| LLM tarihsel bilgi sızıntısı, multiple testing, yapısal kırılma ve revizyon nasıl yönetilir? | Bitemporal store; deneme sayısının kaydı; performans kanıtı yalnızca ileriye dönük kayıttan | [Core](Core.md) §5, [DataLayer](DataLayer.md) §4 |
| Aynı kanıta dayanan ve farklı zaman ölçeklerinde çalışan birimler nasıl sentezlenir? | İç tahmin piyasası; bağımsızlık düzeltmeli ağırlıklar | §12 |
| Alternatif verilerin temsil, mahremiyet, maliyet ve tahmin katkısı ne kadar yeterli? | Her alternatif veri, karar katkısı ölçülene kadar V0 bağlam verisi olarak kalır | [DataLayer](DataLayer.md) §6 |
| Ekonomik dijital ikiz hangi çözünürlük, maliyet ve sorularda işe yarar? | Ana sistemin önkoşulu değil; §21'deki açık kaynak modellerle sınırlı ve ölçülü denemeler | §15 |
| Otonom araç/model geliştirme nasıl güvenli, yasal, geri alınabilir ve ölçülebilir tutulur? | İlk RSI döngüsü dar kapsamlı: adaptör onarımı, net metrik, shadow run, tek komutla geri alma | [DataLayer](DataLayer.md) §5 |
| Başarı/başarısızlık veri, araştırma, tahmin, zamanlama ve karar katmanlarına nasıl ayrıştırılır? | Defterde ayrı kayıt türleri ve post-mortem kök neden sınıfları | [Core](Core.md) §3.5 |

Karmaşık araştırma doğru tahmin garantisi değildir; tahmin başarısı yatırım başarısı değildir. Sistem sınırlamalarını bilmeli, yeterli kanıt yoksa bunu söylemeli ve doğru zamanda işlem yapmamayı önerebilmelidir.

## 25. Nihai vizyon

InvestmentOS dünyayı gözlemler, nedenleri araştırır, geçmişten öğrenir, alternatif gelecekleri simüle eder, beklentiler ile fiyatları karşılaştırır, zaman ve belirsizliği hesaba katar, mevcut stratejileri değerlendirir, yeni yöntem ve fırsatlar keşfeder, araştırmaları denetlenebilir tavsiyelere dönüştürür ve sonuçlarından kontrollü biçimde öğrenir.

Kullanıcı her şeyi araştırmak zorunda değildir; sistem daha fazlasını araştırmalı ancak kullanıcıya gerektiği kadarını anlatmalıdır.

**Uzun vadeli amaç, kişisel ve mümkün olduğunca bağımsız bir ekonomik ve finansal araştırma kuruluşunun yazılımsal karşılığını oluşturmaktır.**
