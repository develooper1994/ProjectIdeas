# Economy Simulation Game — Rakipler, araştırma altyapıları ve özgünlük

> **Tags:** `simulator`, `research`, `economy`.
> **Category:** [Simulator](README.md).

> Tarih: 28 Aralık 2026 · Durum: Ön araştırma, tasarım kararı değil.
> Ana fikir: [Economy Simulation Game](economy_sim_game.md).
> Yöntem: Mağaza sayfaları, geliştirici dokümantasyonu, proje depoları ve akademik yayınların web üzerinden taranması. Oyunları kurup oynamadık; model doğruluğu, performans, lisans ve oyun kalitesi bağımsız test edilmedi. Aşağıdaki benzerlikler özellik açıklamalarına dayanır. Dünyadaki bütün projelerin tarandığı veya özgünlüğün kanıtlandığı iddia edilmez.

## 1. Sonuç

Fikrin ayrı ayrı bileşenleri (ülke yönetimi, şirket yönetimi, merkez bankası, finans piyasası, gerçek veriler, etkileşen ekonomik aktörler, çok oyunculu piyasa) zaten uygulanmıştır. Çoklu rol ve ortak simülasyon motoru da tek başına özgünlük sağlamaz. Özellikle Geo-Political Simulator, Capitalism Lab, Virtonomics, Civitis ve eRepublik güçlü karşı örneklerdir. Akademik tarafta DEPLOYERS ve BeforeIT.jl, gerçek veri temelli ABM altyapısı açısından dikkate değerdir. 

Araştırılmaya değer olası tasarım hipotezi: Oyun dünyasının oyuncudan bağımsız çalışması; oyuncunun sınırlı bilgiyle tek bir aktör olarak başlaması, ölçek değiştirdikçe aynı ekonomiye farklı yetki ve bilgi düzeyleriyle katılması; kararların mikro ve makro etkilerini izleyebilmesi. Bunun benzersizliğini veya eğlenceli olduğunu henüz doğrulamadık. Salt kapsam yarışı önerilmez.

## 2. Görsel referanslar

Harici oyun ekranlarıdır; kendi tasarımımız veya yeniden kullanılabilir oyun varlığı değildir. Görseller kaynak sunucularında barındırılır, bağlantılar ileride değişebilir.

[![Geo-Political Simulator — harita](https://geo-political-simulator-5.com/img/screenshot/en_6/t040_tdiplo.jpg)](https://www.geo-political-simulator-5.com/)
*Geo-Political Simulator — makro göstergeler ve dünya görünümü.*

[![Capitalism Lab — bankacılık](https://i.playground.ru/i/screenshot/186131/capitalism_lab.jpg)](https://www.playground.ru/gallery/capitalism_lab/)
*Capitalism Lab — banka yönetim paneli. Ürün: [Banking and Finance DLC](https://www.capitalismlab.com/banking-dlc/).*

[![Virtonomics — fabrika](https://virtonomics.com/i/app/virtonomica/misc/screenshots/desktop/en/3.png)](https://virtonomics.com/en/business-war/)
*Virtonomics — işletme ve üretim ayrıntısı.*

Diğer görseller: [Microlandia](https://explodi.itch.io/microlandia), [Prosperous Universe](https://prosperousuniverse.com/), [Wall Street Raider](https://store.steampowered.com/app/3525620/Wall_Street_Raider/), [Civitis](https://civitis.itch.io/civitis).

## 3. Ticari oyunlar ve eğitim simülasyonları

| Çalışma | Örtüşen özellikler | İncelenecek yön |
| --- | --- | --- |
| [Geo-Political Simulator 5 / 2027 Edition](https://www.geo-political-simulator-5.com/) ([GPS5 Steam](https://store.steampowered.com/app/3107770/GeoPolitical_Simulator_5/)) | Modern dünya, devlet, muhalefet ve çok uluslu şirket yönetimi | En yakın çağdaş ülke/şirket rakibi; 2027 sürümü 2026 sonunda yayımlanmış. |
| [Capitalism Lab](https://www.capitalismlab.com/) | Üretim, rekabet, şirketler, iştirakler, finans, şehir ekonomisi | En yakın şirket/holding rakibi. |
| [Capitalism Lab City Economic Simulation](https://www.capitalismlab.com/ces-dlc/build-new-city/) | Şirket üzerinden şehir kurma, siyasi parti, belediye | Roller arası geçiş zaten var. |
| [Capitalism Lab Banking & Finance](https://www.capitalismlab.com/banking-dlc/) | Banka, sigorta, tahvil, hisse, risk | Finansal derinlik karşılaştırması. |
| [Virtonomics](https://virtonomics.com/) | 200+ sektör, şirket, siyasi parti ve ülke yöneticiliği | Çok oyunculu şirket/devlet rollerinin birleşimi. |
| [Civitis](https://civitis.itch.io/civitis) | Vatandaş, şirket, üretim, oyuncu piyasası, seçim, vergi | Mikrodan siyasete geçişin yakın örneği; küçük projenin olgunluğu test edilmedi. |
| [eRepublik](https://wiki.erepublik.com/index.php/ERepublik) | Vatandaş, şirket sahipliği, parti, seçim, ülke | Çok rollü çevrimiçi dünya. |
| [Victoria 3](https://www.paradoxinteractive.com/games/victoria-3/about) | Nüfus grupları, ekonomi, sanayileşme, ticaret | Makro sistemler ve görselleştirme. |
| [Microlandia](https://store.steampowered.com/app/4094120/Microlandia/) | Bireysel vatandaş, iş, kira, şirket, sağlık, vergi, seçim | Mikro davranıştan şehir ekonomisine; simülasyonun sevimli görselle sunulması. |
| [Wall Street Raider](https://store.steampowered.com/app/3525620/Wall_Street_Raider/) | Şirket kontrolü, hisse, açığa satış, vadeli işlem, opsiyon | Sermaye piyasası oynanışı. |
| [Sim Companies](https://www.simcompanies.com/) | Oyuncu piyasası, üretim, sözleşmeler, karteller | Dinamik piyasa ve şirket rekabeti. |
| [Prosperous Universe](https://prosperousuniverse.com/about) | Oyuncu üretimi, kalıcı evren, lojistik, ticaret | Kapalı ekonomik döngü, kendiliğinden gelişen rekabet. |
| [Supreme Ruler 2030](https://store.steampowered.com/app/2093410/Supreme_Ruler_2030/) | Modern devlet, diplomasi, kaynak, ekonomi | Devlet simülasyonu, askeri ağırlık. |
| [Realpolitiks 3](https://store.steampowered.com/app/2298690/Realpolitiks_3%3A_Earth_and_Beyond/) | Günümüz ülkeleri, yönetim ve siyaset | Çağdaş grand strategy. |
| [Democracy 4](https://store.steampowered.com/app/1410710/Democracy_4/) | Politika, enflasyon, vatandaş tepkileri | Politika bağlantıları ve neden-sonuç arayüzü. |
| [Government Simulator](https://store.steampowered.com/app/731920/Government_Simulator/) | Gerçek istatistiklerle vergi, yasa, bütçe | Veri temelli ülke yönetimi. |
| [NationStates: Dominion](https://www.nationstates.se/) | Haneler, şirketler, enerji, tarım, vergi, ticaret, gerçek emtia verisi | Geliştiricinin açıkladığı özellikler; piyasaya çıkış/olgunluk doğrulanmadı. Klasik NationStates ile karıştırılmamalı. |
| [Workers & Resources: Soviet Republic](https://store.steampowered.com/app/784150/) | Planlı üretim, lojistik, nüfus, dış ticaret | Mal akışının fiziksel görünümü. |
| [Offworld Trading Company](https://offworldtradingcompany.stardock.com/) | Gerçek zamanlı piyasa, rakip satın alma, ekonomik rekabet | Ekonomiyi doğrudan oyun rekabeti yapmak. |
| [Econland](https://www.siminstitute.com/econland) | Para ve maliye politikası, senaryolar | Eğitim ve kısa oyun döngüsü. |
| [Central Bank Simulator](https://econ.academy/play/central-bank-simulator) | Faiz, enflasyon, istihdam, şoklar | Merkez bankası rolünün basit prototipi. |
| [Intertwined Economy Simulator](https://help.intertwinedfinance.com/en/articles/18314192-economy-simulator-teacher-guide) | Özel bankalar, merkez bankası, para arzı, rezerv | Sınıf içi çok aktörlü ekonomi. |

Not: GPS5'in Steam taramasındaki değerlendirmeleri çoğunlukla olumsuz; Microlandia ve Wall Street Raider çoğunlukla olumlu. Bunlar anlık mağaza gözlemleri ve farklı hedef kitle/sürüm örnekleridir, pazar büyüklüğü veya neden-sonuç kanıtı değildir.

## 4. Akademik modeller ve teknik altyapı

| Çalışma | Neden önemli? |
| --- | --- |
| [DEPLOYERS — çok ülkeli gerçek veri ABM](https://arxiv.org/abs/2409.04876) | İşçi, mal/hizmet şirketleri, devlet, merkez/özel bankalar, finans piyasası, dış sektör. SAM/SUT/IOT ile kalibrasyon; ülkeler arası etkileşim. |
| [DEPLOYERS v2 yazılım](https://zenodo.org/records/20667858) | 2026 paket yayını; FIGARO girdi-çıktı verilerini kullanır. Lisans ve entegrasyon ayrı doğrulanmalı. |
| [BeforeIT.jl](https://github.com/bancaditalia/BeforeIT.jl) · [makale](https://arxiv.org/abs/2502.13267) | İtalya Merkez Bankası araştırma biriminin Julia tabanlı ABM altyapısı; performans odaklı. |
| [Poledna vd. — Economic forecasting with an agent-based model](https://doi.org/10.1016/j.euroecorev.2022.104306) | Avusturya verileriyle kalibre edilen, milyonlarca heterojen aktörlü model. Oyun performansı veya tüm ülkelerde doğruluk sonucu çıkarılmaz. |
| [WIFO ABM](https://www.wifo.ac.at/en/research/models/abm/) | Firma ve hane ağlarından şokların yayılması. |
| [EURACE@Unibi](https://flame.ac.uk/pubs/pdf/eurace-unibi-model-2011-v1.pdf) | Tüketim/sermaye malları, işgücü, kredi ve finans piyasası, bankalar, devlet ve merkez bankası. |
| [JAMEL](https://github.com/pseppecher/jamel) | Java tabanlı parasal ekonomi ABM araştırma çerçevesi. |
| [AI Economist / Foundation](https://github.com/salesforce/ai-economist) | Modüler sosyoekonomik ortam; ajan ve devlet politikalarını RL ile deneyebilir. |
| [sfcr](https://joaomacalos.github.io/sfcr/) ve [godley](https://gamrot.github.io/godley/) | R ile stok-akım tutarlı makro modeller; muhasebe tutarlılığı ve senaryolar. |
| [Agents.jl](https://juliadynamics.github.io/Agents.jl/) | Genel amaçlı çok ajanlı simülasyon; hazır ekonomi modeli değil. |
| [GTAP](https://www.gtap.agecon.purdue.edu/products/default.asp) | Küresel ticaret/genel denge modelleri ve veri; veri erişimi/ücret koşulları ayrıdır. |
| [World Bank iSimulate](https://isimulate.worldbank.org/tour/page/1) | Tarayıcıdan deneysel makro modeller; güncel hizmet erişimi test edilmedi. |

## 5. Açık kodlu küçük prototipler ve oyun motorları

- [EconoSphere](https://github.com/ishaan1234/EconoSphere): ajanlar, merkez bankası, finans, çok ülkeli ticaret ve World Bank kalibrasyonu iddiası. Kod ve bilimsel doğruluk denetlenmedi.
- [Sovereign](https://github.com/thenicedoctor/thenicedoctor.github.io): tarayıcıda 204 ülke, aylık mali/para politikası, ticaret, şehir yönetimi; model sınırları belgeleniyor.
- [Econ-Engine](https://github.com/NeoLorenzo/Econ-Engine): 100 hane, 9 şirket ve devlet, deterministik ve incelenebilir. AGPL-3.0 olarak listeleniyor; entegrasyonda lisans incelemesi gerekli.
- [EconomicSimulation](https://github.com/chenz0902/EconomicSimulation): oyun benzeri serbest piyasa ABM prototipi.
- [OpenTTD](https://github.com/OpenTTD/OpenTTD): açık kaynak lojistik/ulaşım oyunu; makro motor değil.
- [EcoSim](https://krisairdancer.github.io/ecosim-docs/): Unity için dinamik oyun ekonomisi motoru; hazır dünya makroekonomisi değil.

## 6. Veri altyapısı

- [World Bank Indicator API](https://datahelpdesk.worldbank.org/knowledgebase/articles/898599-indicator-api-queries): GSYH, nüfus ve enerji gibi ülke göstergeleri.
- [OECD ICIO](https://www.oecd.org/en/data/datasets/inter-country-input-output-tables.html): ülke/sektörler arası girdi-çıktı ilişkileri.
- DEPLOYERS'ın kullandığı FIGARO tabloları: gerçek sektör bağlantılarına temel.
- Veriye dayalı başlangıç ile geleceğin tahmin edilmesi farklı işlerdir. Eksik tarih, sektör, şirket ve ticaret verisi sentetikle tamamlanırsa bu açıkça etiketlenmeli. Çözünürlükler arası tutarlı toplulaştırma ve veri kullanım hakları kontrol edilmeli.

## 7. Tasarım hipotezleri (kesinleşmemiş)

- Dünya oyuncudan bağımsız akar; oyuncu tüm ekonomiye erişemez, rolüne uygun verileri görür. Bilgi gecikmesi, revizyonu ve belirsizliği oynanışa dönüşebilir.
- Kararlar olay senaryolarıyla garantilenmez; haneler/firmalar/bankalar farklı davranır. Bir enerji şokunun maliyet, ücret, tüketim, kredi, iflas ve yeni girişimlere etkisi simülasyondan doğar.
- Dereceli çok ölçeklilik: tek işletme -> firma/holding -> bölgesel veya küresel faaliyet. Oyuncu devlet/merkez bankası/fon gibi rolleri ayrı senaryolarda da deneyebilir; rol geçişleri zorunlu değildir.
- İzlenebilir sonuçlar: iki aynı başlangıçtan farklı kararlarla dallanan senaryolar, kayıt ve olay zinciri görünümü. Bu yaklaşım açık kodlu projelerde kısmen mevcut; özgünlük iddiası değil.
- Restoran gibi diğer oyunların aynı çekirdeği kullanması uzun vadeli opsiyon. Ortak motoru erken zorunlu mimari yapmak risktir.
- Görsellik: şehir ve sektör görünümü, şirket panosu, dünya ticaret haritası; sadece gösterge tablosu olmamalı. Rakiplerin ekranları yalnızca referans.
- Bilimsel çekirdek ile oyun dengesi ayrı; InvestmentOS bağımsız kalır.

## 8. Uygulanabilirlik ve durdurma ölçütleri

En düşük riskli yol: Önce BeforeIT.jl, DEPLOYERS ve JAMEL üzerinde küçük teknik inceleme; lisans, deterministik çalıştırma, veri adaptasyonu, hızlı simülasyon, dışarıdan aktör kontrolü ve olay izlenebilirliği. Gerekirse basit bağımsız oyun prototipi.

İlk prototip önerisi: kurgusal iki bölge/ülke, 5–8 sektör, haneler (toplulaştırılabilir), firmalar, bankalar, kamu; tek oynanabilir girişimci rolü. Ücret, fiyat, üretim, stok, vergi, kredi ve talep etkileşimi. Faiz veya arz şoku; iflas ve yeniden giriş. Kesin kapsam değil.

- Muhasebe: çift kayıt, sektör bilançoları, stok/akış, karşılıklı alacak/borç; malzeme dengesi.
- Doğrulama: sabit tohumla tekrar, temel muhasebe invariants, şok testleri, ölçek/performans ölçümü.
- Oyun testi: bir oturumda anlamlı kararlar, oyuncunun sonuçları açıklayabilmesi, tek baskın strateji olmaması; oyun gerçekliğinin tahmin doğruluğuna eşit olmadığı anlatılmalı.
- Devam etme eşiği: Rakiplerin karşılamadığı belirgin oyuncu deneyimi ve prototipte tekrarlanabilir eğlence. Sadece daha çok sektör/ülke/rol hedefi yeterli değil.
- Eğer Geo-Political Simulator, Capitalism Lab, Virtonomics veya Microlandia aynı deneyimi yeterince sağlıyorsa yeni oyun geliştirmek yerine mevcut oyunu oynamak/modlamak daha rasyonel olabilir.

**Öneri:** Fikir arşivde kalsın. Tam ölçek geliştirmeye henüz başlanmasın. Bir sonraki tartışmada oyuncu hedefi, bilgi sınırı, ölçek ve neden-sonuç oynanışı somutlaştırılsın. Oyun motorlarından önce en yakın rakipler oynanarak kıyaslanmalı.
