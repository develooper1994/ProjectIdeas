# Mobile Logic Simulator Game — Rakip, teknik altyapı ve fırsat araştırması

> **Tags:** `simulator`, `research`, `engineering`.
> Tarih: 28 Aralık 2026 · Durum: Masa başı araştırması; geliştirme kararı değil.
> Ana fikir: [Mobile Logic Simulator Game](logic_simulator_game.md).
> Kapsam: Mobil/masaüstü/tarayıcı oyunları, simülatörler, öğretim araçları, yeniden kullanılabilir kod, derleme, topluluk ve ticari riskler.
> Yöntem ve sınır: Ürün sayfaları, mağaza açıklamaları, geliştirici duyuruları, dokümantasyon ve kaynak depoları araştırıldı. Ürünler kurularak oynanmadı, kaynak kodun tamamı incelenmedi, Android/iOS benchmark veya lisans uyumluluk denetimi yapılmadı. İndirme eşikleri değişebilir; satış ve aktif kullanıcı sayısı değildir. Bütün dünya projelerinin tarandığı veya özgünlük kanıtlandığı iddia edilmez.

## 1. Sonuç

Mobil görev + sandbox + özel çip + kişisel kütüphane bileşimi **zaten mevcut**. Logic Gates Simulator en açık karşı örnek. LogicalArt ve Circuit Logic CPU'ya doğru eğitim sunuyor; Smart Logic Simulator gerçek telefon donanımını kullanabiliyor. DigitalLogicSimMobile Android/iOS'ta ücretsiz çevrimdışı özel çip tasarımı sunuyor. Masaüstünde Turing Complete, Hard Chip, Logic World ve Digital Logic Sim güçlü referanslar.

Derlenmiş/optimize edilmiş simülasyon yeni değildir. Turing Complete 2 güncellemesinde hız artışı ve derleme temelli test vurgulanıyor; Verilator ve GHDL derlemeli HDL simülasyonu, logicsim optimizasyonlu grafik örnekleri. Topluluk paylaşımı da yaygın. Circuit Scramble Playground sitesi kullanıcı görevleri ve sanal coin ekonomisi duyuruyor; işletim/ölçek veya gerçek para pazarı doğrulanmadı. 

Olası fırsat: telefonda gerçekten rahat tasarım + gitgide büyüyen, test edilebilir ve birbirine takılabilir modüller + devreleri somut, görsel aygıtlarda kullanmanın verdiği tatmin. Bu kombinasyonun benzersizliği ve ticari değeri henüz kanıtlanmamıştır. Ayrı teknik motor/araç olarak kullanılabilirlik değer yaratabilir ama tek başına oyun talebi kanıtı değildir.

## 2. Görsel referanslar

Harici ekran görüntüleridir, tasarım araştırması içindir. Kendi oyun varlığımız veya yeniden üretilecek arayüz değildir. Dış sunuculara bağlıdır.

[![Digital Logic Sim — özel bileşenler](https://img.itch.zone/aW1nLzQ3OTIzMzUucG5n/original/ATRkSs.png)](https://sebastian.itch.io/digital-logic-sim)
*Sebastian Lague Digital Logic Sim: tekrar kullanılabilir adder blokları, sinyal ve bağlantı okunabilirliği.*

[![Hard Chip — 3D devre](https://cdn.akamai.steamstatic.com/steam/apps/2844290/ss_e073599f7170abf3160aeb65f169f4bb3b113363.1920x1080.jpg?t=1711891186)](https://store.steampowered.com/app/2844290/Hard_Chip/)
*Hard Chip: fiziksel yerleşim ve sinyal gecikmesi ile ilgili oyun kararları.*

[![Virtual Circuit Board — 8 bit adder](https://images.steamusercontent.com/ugc/52459597942089101/8F2664CD4EC9B1DCCEC7991C545389F5EB3FFF95/?ima=fit&imcolor=%23000000&impolicy=Letterbox&imw=1024&letterbox=false)](https://steamcommunity.com/app/1885690)
*Virtual Circuit Board: geniş çizim alanı, sinyal ağı, kullanıcı topluluğu ekranı.*

[![DLS — dijital şema](https://img.itch.zone/aW1hZ2UvMzk3MTgvMTczNTgyNC5wbmc%3D/original/m%2FnyR5.png)](https://makingartstudios.itch.io/dls)
*Making Art Studios DLS: sandbox, analiz ve bileşen paketleri.*

[![Turing Complete — işlemci](https://cdn.cloudflare.steamstatic.com/steam/apps/1444480/ss_49556255a39a45d67e360f28b853643f05e19851.jpg)](https://steamdb.info/app/1444480/screenshots/)
*Turing Complete: daha büyük sistemlerin birleştirilmesi.*

[![EveryCircuit — mobil sinyal geri bildirimi](https://is1-ssl.mzstatic.com/image/thumb/Purple123/v4/de/6b/48/de6b4830-89db-1296-c5a5-7455a0ecca37/pr_source.png/576x768bb.png)](https://everycircuit.com/)
*EveryCircuit: mobilde animasyon ve etkileşimin önemi.*

[![CRUMB — mobil breadboard](https://static.wixstatic.com/media/172a29_38c3e4f4c51e42adbd63cb490d12d477~mv2.png/v1/fill/w_979%2Ch_524%2Cal_c%2Cq_90%2Cusm_0.66_1.00_0.01%2Cenc_auto/MainScreenShot_iphone13starlight_landscape_shadowed.png)](https://www.crumbsim.com/)
*CRUMB: fiziksel elektronik deneyimi. 3D zorunlu değil.*

Mobil ekran görüntülerinin diğer kaynakları: aşağıdaki mağaza bağlantıları (özellikle Logic Gates Simulator, LogicalArt, Smart Logic Simulator, Circuit Logic).

## 3. Mobil ve tarayıcı rakipleri

| Ürün | Doğrulanan özellikler | Mağaza göstergesi / model |
|---|---|---|
| [Logic Gates Simulator (iOS)](https://apps.apple.com/us/app/logic-gates-simulator/id6828790730) | 90 görev, ücretsiz workshop, özel çip ve kişisel kütüphane, doğruluk tablosu, ipucu | 10 ücretsiz görev, tek sefer ücretle diğer 80 ve çip sınırı kaldırılır. En doğrudan rakip. |
| [LogicalArt (iOS)](https://apps.apple.com/us/app/logicalart-digital-logic-sim/id1536767149?platform=vision) | Kapılardan işlemciye, canlı doğruluk tablosu, adder/mux/decoder/ALU görevleri | Uygulama içi satın alma. |
| [Circuit Logic Android](https://play.google.com/store/apps/details?id=com.beewist.circuitlogic) / [iOS](https://apps.apple.com/us/app/circuit-logic-logic-gates/id6795006416) | 95 Android / 115 iOS görev (farklı mağaza açıklamaları), doğruluk tablosu, kapı sayısına göre hedef, CPU bileşenleri | Android 5K+; reklam/IAP. Sürüm farkının nedeni test edilmedi. |
| [Logic Circuit Simulator Pro](https://play.google.com/store/apps/details?id=com.duracodefactory.logiccircuitsimulatorpro) | İç içe devre, import/export/share, eğitim | Android 1M+, reklam/IAP. |
| [Smart Logic Simulator](https://play.google.com/store/apps/details?id=com.tomaszczart.smartlogicsimulator) | Tekrar kullanılabilir IC, ışık/yakınlık sensörleri, flaş/titreşim, dijital devre | Android 500K+, reklam/IAP. |
| [Easy Logic Simulator](https://play.google.com/store/apps/details?id=com.mordiastudio.easylogicsimulator) | Alt devre, ALU, RAM/ROM, saat adımlama, undo/redo, çoklu seçim | Android 10K+. |
| [Logic Gates – Electronic Simul](https://play.google.com/store/apps/details?id=pl.cyfrogen.gates.android) | Kademeli görevler ve serbest devre kurucu | Android 100K+. |
| [DigitalLogicSimMobile Android](https://play.google.com/store/apps/details?id=com.DavidCarpenfelt.DigitalLogicSimMobile) / [iOS](https://apps.apple.com/us/app/digitallogicsimmobile/id6751604846) | Dokunmatik sandbox, özel çip, projeler, undo/redo, çevrimdışı | iOS ücretsiz. Sebastian Lague projesiyle bağlantının niteliği ayrıca doğrulanmalı; onun resmi mobil sürümü olarak sunulmamalı. |
| [Logic Sim](https://play.google.com/store/apps/details?id=com.revisitedlabs.logisim) | 4 durumlu motor, 32 bit bus, .circ, Karnaugh, truth-table sentezi; ücretli sürümde alt devre ve HDL export | Android Lite 1K+, reklam/IAP. |
| [Circuit Jam](https://play.google.com/store/apps/details?id=com.circuitjam) | 100+ analog bulmaca ve sandbox, Ohm/Kirchhoff | Android 1M+; mağazaya göre beş bulmaca koleksiyonu ücretsiz ve reklamsız. |
| [EveryCircuit](https://everycircuit.com/) / [Google Play](https://play.google.com/store/apps/details?id=com.everycircuit.free) | Analog/dijital canlı simülasyon, animasyon, paylaşım/keşif | Android 5M+; web/mobil erişim modeli. Güncel fiyat için resmî sayfa kontrol edilmeli. |
| [CRUMB](https://www.crumbsim.com/) / [iOS](https://apps.apple.com/us/app/crumb/id1639868071) | 3B breadboard, osiloskop, EEPROM/elektronik | Ücretli iOS sürümü. |
| [Circuit Scramble Playground](https://www.circuitscramble.com/) | PWA, kullanıcı görevleri, sonsuz bulmaca, değerlendirme, Logic Coins | Sitedeki iddialar; kullanıcı sayısı, ödeme ve gerçek para pazarı doğrulanmadı. Eski aynı adlı uygulama ile ilişkisi doğrulanmadı. |
| [NandGame](https://nandgame.com/) | Web; şartnameye göre bileşen kurup sonraki seviyede yapı taşı olarak kullanma | Tarayıcı oyunu; mobil ergonomi test edilmedi. |

## 4. Masaüstü oyunları

| Ürün | Özellik ve referans |
|---|---|
| [Turing Complete](https://store.steampowered.com/app/1444480/Turing_Complete/) | NAND'dan CPU, instruction set, assembly, ekran, klavye, özgür tasarım, görevler. Resmî mobil sürüm bulunamadı. |
| [Turing Complete 2 duyuruları](https://steamcommunity.com/app/1444480/announcements/) | Geliştirici hız artışı ve derleme/test geliştirmeleri bildiriyor; 100x iddiası bağımsız benchmark değil. |
| [Hard Chip](https://hardchip.io/) / [Steam](https://store.steampowered.com/app/2844290/Hard_Chip/) | Transistörden CPU, 3B yerleşim, gecikme, hız/hacim/karmaşıklık/transistör metrikleri, kampanya, sandbox, topluluk/gauntlet. |
| [Logic World](https://store.steampowered.com/app/1054340/Logic_World/) | Birinci şahıs 3B dijital logic sandbox, karmaşık makine tasarımı, ortak dünya. |
| [Virtual Circuit Board](https://store.steampowered.com/app/1885690/) | Çizim tabanlı sandbox, tick tabanlı hızlı simülasyon, özel assembly, sanal bellek. Eğitim/görev yok. |
| [Digital Logic Sim](https://sebastian.itch.io/digital-logic-sim) | Minimal NAND sandbox, özel çiplerle katmanlı büyüme; açık kaynak, erken geliştirme. |
| [DLS (Making Art Studios)](https://makingartstudios.itch.io/dls) | Truth table görevleri, sandbox, logic analyzer, glitch/delay, paketler. Geliştirme süresiz ertelenmiş. |
| [MHRD](https://store.steampowered.com/app/576030/MHRD/) | HDL ile işlemciye ilerleme, metin tabanlı. |
| [Boolean](https://store.steampowered.com/app/1212370/Boolean/) | Gerçek problem bulmacaları, sandbox, bileşen kaydetme, devreler ve minigames. |
| [LogiCircuit](https://store.steampowered.com/app/2088920/LogiCircuit/) | Mantık/IC ile bilgisayar ve program simülasyonu. |
| [SHENZHEN I/O](https://store.steampowered.com/app/504210/SHENZHEN_IO/) | Devre ve programlama görevleri, seviye editörü, Steam Workshop. |

Ek keşif indeksi (birincil doğrulama yerine geçmez): [Turing Complete benzer oyunlar](https://turingcomplete.wiki.gg/wiki/Similar_Games).

## 5. Eğitim ve mühendislik ürünleri

- [Logisim-evolution](https://github.com/logisim-evolution/logisim-evolution) — Java, GPL-3.0; dijital devre, hiyerarşi, timing, HDL/FPGA.
- [Digital](https://github.com/hneemann/Digital) — Java, GPL-3.0; dijital tasarım ve eğitim.
- [CircuitVerse](https://circuitverse.org/) / [repo](https://github.com/CircuitVerse/CircuitVerse) / [MIT lisansı](https://github.com/CircuitVerse/CircuitVerse/blob/master/LICENSE) — web, alt devre, multi-bit, testbench, zaman diyagramı, paylaşım/embed ve eğitim. Ana depo MIT; bütün bağımlılık/alt projeler ayrı kontrol edilmeli.
- [Nand2Tetris](https://www.nand2tetris.org/software) — kurs, HDL ve web tabanlı IDE, donanımdan yazılıma ilerleme; ilham, içerik kopyalanmamalı.
- [Wokwi Custom Chips](https://docs.wokwi.com/chips-api/getting-started) — mikrodenetleyici ve özel bileşen modeli, C/Rust/Wasm ve deneysel Verilog; kullanıcının programladığı çip zaten mümkün.
- [SimulIDE](https://simulide.com/p/) — analog/dijital, MCU, debugger, AGPLv3 (resmî site).
- [ngspice](https://ngspice.sourceforge.io/presentation.html) — analog/karma sinyal, XSPICE dijital event-driven; motor değerlendirmesinde lisans bileşenleri ayrı doğrulanmalı.
- [DigSim](https://github.com/freand76/digsim) — Python, Yosys ile Verilog, etkileşimli devre, 6502 örneği.

## 6. Motor adayları: teknik karar verilmeden önce

| Aday | Teknik kullanım | Risk / sınırlama |
|---|---|---|
| [SebLague Digital-Logic-Sim](https://github.com/SebLague/Digital-Logic-Sim) ([MIT lisansı](https://github.com/SebLague/Digital-Logic-Sim/blob/main/LICENSE)) | Özel çipli etkileşimli sandbox mimarisi, C#/Unity tabanlı değerlendirme | MIT kaynak lisansı, tüm kaynak/medya/bağımlılık hakları ve mobil performans ayrı incelenmeli; kendi arayüzü/levels. |
| [Gsim](https://github.com/Artentus/gsim) / [API](https://docs.rs/gsim/latest/gsim/) | Rust yüksek hızlı simülasyon kütüphanesi; C API dokümantasyonu iddiası, native motor adayı | Lisans tam metni, bakım, Android/iOS, hiyerarşi/semantik ve edit sonrası rebuild ölçülecek. |
| [logicsim](https://docs.rs/logicsim/latest/logicsim/) | Rust bağımlılık grafiği, sabit ve ölü kapı optimizasyonu | Grafiğin init sonrası değişmez olması; gecikme ve durum semantiği, lisans/olgunluk incelenmeli. |
| [DigitalJS](https://github.com/tilk/digitaljs) / [npm](https://www.npmjs.com/package/digitaljs) | JavaScript, Yosys JSON ile simülasyon, eğitim ve görselleştirme | Web/PWA için aday; mobil performansı, lisans ve UI bağımlılıkları. |
| [CircuitVerse](https://github.com/CircuitVerse/CircuitVerse) | Web simülatörü, hiyerarşi, test, topluluk | Motor ayırma maliyeti, mobil UX ve özgün tasarım. |
| [Verilator](https://verilator.org/guide/latest/overview.html) | Verilog/SystemVerilog -> C++/SystemC derlenmiş model | Anında kullanıcı editörü için doğrudan ideal değil; çevrimdışı derleme/test referansı ve semantik farklar. |
| [Yosys](https://github.com/YosysHQ/yosys) | HDL sentezi/optimizasyonu ve netlist dönüşümü | Sentez bir simülasyon motoru değildir. |
| [GHDL](https://github.com/ghdl/ghdl) | Derlemeli VHDL simülasyonu | Mobil gömme, derleme ve HDL semantiği. |
| [repath](https://github.com/Agustin-Delgado/repath) | Rust/Wasm analog/dijital tarayıcı simülatörü (MIT olarak duyurulmuş) | Yeni proje; model doğruluğu, bağımlılıklar ve testler incelenmeli. |
| [velitasali/circuitsimulator](https://github.com/velitasali/circuitsimulator) | Rust/QML, karma sinyal, MCU emülasyonu iddiası | Kaynak ve olgunluk doğrulaması yapılmadı. |

Pazara yönelik kapalı kaynak ürün düşünülürse copyleft ve bağımlılık yükümlülükleri entegrasyon öncesi ayrı değerlendirilmeli. Bu hukuki görüş değil.

## 7. Derlenmiş/optimize çip fikri

Teknik yöntemler uzun zamandır var: [Levelized Compiled and Event-Driven Simulation (1993)](https://www.fit.vut.cz/research/result/c191413/.en), Verilator, GHDL ve logicsim. Turing Complete 2 geliştirici notlarında derleme hızı ve genişletilmiş testler de var. Optimizasyon tek başına yenilik değil.

Önerilen çift temsil (tasarım kararı değil):
- Düzenlenebilir şema kaynak olarak saklanır. Bileşen portları, bit genişliği, bağlantılar, gecikme ve durum açıklanır.
- Netlist/IR hazırlanır; hiyerarşik bağımlılıklar doğrulanır, versiyon/hash üzerinden önbelleğe alınır.
- Kombinasyonel bloklarda topolojik sıra, constant folding, bit-parallel, sınırlı LUT; 2 durumlu n giriş için 2^n satır maliyeti nedeniyle LUT küçük bloklara. X/Z ve çoklu sürücü gerekiyorsa farklı temsil.
- Durumlu bloklarda örnek başına bağımsız register/bellek; saat/reset/feedback ve olay sırası korunur.
- Event queue: yalnızca değişen düğümleri değerlendir; osilasyon ve kombinasyonel döngü politikasını tanımla; glitch/g gecikme korunuyorsa optimizasyon bunu bozmamalı.
- Ayrıntılı ve optimize yürütme aynı semantik ve testte eşdeğer olmalı; sadece gözlenebilir çıktılar değil zamanlama ve durum da kapsam dahilinde.
- Oyun için güvenli veri/bytecode planı; kullanıcı paylaşımında native binary çalıştırmaya güvenme. iOS kuralları ve cihaz limitleri kontrol edilmeden JIT taahhüt edilmemeli ([Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)).
- Benchmark: 1K/10K/100K ölçekleri, tekrar eden çip, ripple carry, register, RAM, counter, edit sonrası derleme, bellek, termal ve batarya; gerçek orta segment telefonda, FPS ve simülasyon hızı ayrı. Hedef ölçüler deney sonrası.

## 8. Topluluk ve pazaryeri

Paylaşım, kullanıcı üretimi görev, topluluğun devrelerini keşfetme ve derecelendirme zaten var (EveryCircuit, CircuitVerse, Wokwi, Hard Chip ve Steam Workshop örnekleri). Circuit Scramble Playground sanal coin/creator ekonomisi duyuruyor; bu, gerçek parayla üçüncü taraf modüllerin satışını doğrulamıyor. 

Hipotez: hiyerarşik bileşenlerin paket olarak dağıtılması — port sözleşmesi, sürüm/bağımlılıklar, otomatik testler, gecikme/kapı sayısı gibi ölçüler, inspect/remix, attribution. Bunun belirli oyun segmentindeki yaygınlığı ve talebi ayrıca test edilmeli. Ücretli marketplace ile başlanmamalı; önce ücretsiz paylaşım, moderasyon, telif, zararlı/çok ağır devrelere kaynak sınırı, öğrenci erişimi ve platform ödeme kuralları. 

## 9. Oyunlaştırma fırsatları ve riskler

| Hipotez | Rekabet durumu |
|---|---|
| Telefon sensörünü/flaşını devreye bağlamak | Smart Logic Simulator zaten sunuyor. |
| Kapıdan CPU'ya görev | Çok sayıda örnek. |
| Kendi çipini yapmak ve optimize etmek | Var. |
| Sinyal animasyonu, logic analyzer, test | Var. |
| Kullanıcı topluluğu, görev oluşturucu | Var. |
| Çok metrikli yerleşim/gecikme/kapı sayısı skoru | Hard Chip ve diğer oyunlarda var. |
| Kendi yaptığı devreyi hareket eden araç/robot, ekran, asansör, sera vb. somut cihazda kullanmak | Sanal I/O ve benzer fikirler var; mobilde bütünleşik, tatmin edici özgün oyun döngüsü hipotezi. |
| Bileşen geliştirme, test, yeniden kullanma ve paylaşımı bir ilerleme döngüsü yapmak | Parçaları mevcut; bütünleşik deneyimin değeri test edilmeli. |

Oyun tasarımı önerisi: 'Devre tasarlamak için devre tasarlamak' yerine isteğe bağlı görevlerde gerçek bir aygıtın davranışını kontrol et; kullanıcı kendi devresini test eder ve ekranda gerçek sonucu görür. Örneğin bir asansörün kapısı/kat kontrolü, küçük robotun sensörü, dijital saat veya oyuncunun kendi mini oyun sistemi. Bu örnekler yeni kategori iddiası değil. Sandbox ayrı ve birinci sınıf olmalı. Tycoon/hikâye şart değil.

## 10. Doğrulama ve karar

1. Önce Logic Gates Simulator, LogicalArt, Smart Logic Simulator, Turing Complete, Digital Logic Sim ve Hard Chip'i aynı 3 devre göreviyle kullan: yarım toplayıcı, çok bitli sayaç ve alt devreli durum makinesi. Telefonda bağlantı hatası, işlem sayısı, görev süresi, öğrenme kolaylığı ve hata ayıklama ölç.
2. Gsim, Digital Logic Sim ve CircuitVerse/DigitalJS teknik incelemesi: lisans, motor izolasyonu, değişiklik sonrası yeniden derleme, doğruluk ve mobil performans. Kullanıcı kendi bileşenini düzenlediğinde cache invalidation ve ayrı instance state gerekliliği.
3. Android öncelikli küçük özgün vertical slice: dokunmatik bağlantı, zoom/pan, bus, undo, custom chip, test bench, 3 özgün görev, 1 somut sanal cihaz; çevrimdışı. UI örneği Fikir aşamasında sabitlenmez. iOS daha sonra değerlendirilir.
4. Gerçek kullanıcı testini yapmadan analog motor, tam CPU müfredatı, multiplayer, marketplace veya özel JIT inşa etme.
5. Mevcut ürün aynı UX'i yeterince sağlarsa geliştirme yerine mevcut açık kaynak altyapıya katkı/araç oluşturma daha mantıklı olabilir.

**Karar:** Fikir özgün değil, fakat bir mobil ürün ve özgün oyun deneyimi olarak potansiyeli tamamen elenmemeli. Teknik yapılabilirlik dijital kısımla sınırlandığında görece yüksek; ticari fark ve oyuncunun geri gelme nedeni belirsiz. Kod incelemesi ve prototip/oyuncu testi yapılmadan yatırım kararı verilmemeli.


## 11. Multi-domain extension — 2026-12-28

The user expanded the concept beyond schematic/logic to analog and mechanical simulation with diverse external inputs. Digital-only findings above are retained as a subsystem study. Analog, mechanics and external inputs are now concept requirements, not necessarily all in the first release.

### Closely related examples (initial targeted scan, not exhaustive)

| Product | Relationship |
|---|---|
| [PixPhys](https://store.steampowered.com/app/1558100/) | Physics sandbox with mechanical creations, engines and electronics/control circuitry; particularly relevant as a direct cross-domain game. |
| [Stormworks: Build and Rescue](https://store.steampowered.com/app/573090/) / [physics sensor update](https://store.steampowered.com/news/posts/?appids=573090&enddate=1677258053&feed=steam_community_announcements) | Mechanical vehicles, control systems, inputs from physics sensors; feedback between systems already exists. |
| [Scrap Mechanic](https://scrapmechanic.wiki.gg/wiki/Logic_Gate) | Logic gates with sensors, switches, timers and mechanical creations. |
| [Space Engineers](https://store.steampowered.com/app/244850/) | Physical engineering sandbox with mass, inertia and damage. |
| [Algodoo](https://www.algodoo.com/) | Interactive physics experiments, gears, motors and fluids. |
| [The Powder Toy](https://store.steampowered.com/app/1148350/) | Particle physics, heat, pressure, gravity and electronics in the same sandbox. |
| [EveryCircuit](https://everycircuit.com/) / [SimulIDE](https://simulide.com/p/) | Analog/digital interactive simulation; precedents for electronics. |
| [Smart Logic Simulator](https://play.google.com/store/apps/details?id=com.tomaszczart.smartlogicsimulator) | Actual mobile sensors and actuators as external inputs/outputs. |
| [Modelica Association](https://modelica.org/association/) / [OpenModelica](https://openmodelica.org/) / [FMI](https://fmi-standard.org/) | Technical references for multi-domain modeling and simulator interoperability; not games or a selected engine. |

### Visual references

[![Stormworks — connected control nodes and vehicle](https://newcdn.igromania.ru/mnt/game_screenshots_gallery/f/d/f/4/a/265299/723a287f05b4e7a4_original.jpg)](https://www.igromania.ru/game/43518/Stormworks_Build_and_Rescue.html)
*Control signals and physical construction in one environment.*

[![PixPhys — physical construction](https://mmo13.ru/download/content/202103/30/03/image_60626b6c48edc9.12321873.jpg)](https://mmo13.ru/games/58980_pixphys)
*Mechanical systems and sandbox experimentation.*

[![Algodoo — mechanisms and forces](https://sti.eduscol.education.fr/system/files/images/ressources/pedagogiques/4646/4646-paste-1403520413.png)](https://sti.eduscol.education.fr/ressources_pedagogiques/academie-de-versailles-presentation-du-logiciel-algodoo)
*Mechanics experiments, gears, springs and fluid behavior. External reference only.*

**Conclusion:** combining physics and electronic control has prior game examples, and general multi-domain simulation is established in engineering tools. The hypothesis to verify is a portable, approachable, integrated laboratory with circuit-level analog/digital behavior, visible mechanical outcomes, reusable components and configurable external inputs. A deeper competitor and technical evaluation is warranted if the idea moves forward; this targeted scan is not a full review of the expanded scope. Do not claim novelty on the basis of combining domains alone.
