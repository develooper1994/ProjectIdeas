# Şaşırtıcı algılama ve yan kanal projeleri

Bu belge, sıradan sinyallerden beklenmedik bilgi çıkaran 52 projeyi ve bunlardan doğan fikirleri topluyor. Başlamak için en kolay üç aday: CREDO (telefon), doppler.js (laptop) ve The Sound of Water (telefon kaydı ve Python).

Kodların hiçbiri çalıştırılmadı. Doğruluk oranlarının çoğu laboratuvar koşullarından.

- **Projeler:** etiketlerin anlamı, etikete göre liste, bağlantılı katalog, mağaza ve yasa uyarıları
- **Arka plan:** viral iddialar ve time reversal
- **Fikirler:** gürültüyü öğrenme, canlı öğrenme kaynakları, yön bulma, ikisinin birleşimi, sesle hız sensörü, sensör birleştirme ve uç fikirler
- **Deney:** ham mikrofon kanalları ve ilk deney planı

## Etiketlerin anlamı

| Etiket | Anlamı |
| --- | --- |
| #evde | Telefon, laptop ve sıradan çevre birimleri yeterli |
| #telefon, #laptop | Kullanılan cihaz; ikisi birden varsa genelde kayıt telefonda, işleme laptopta |
| #model | Belirli bir cihaz, çip veya işlemci modeli ister |
| #ekdonanım | Anten, radyo alıcısı, lazer veya beyin tarayıcısı gibi ek donanım ister |
| #yama | Firmware yaması ister |
| #kod | Kaynak kodu açık. Etiket yoksa kod bulunamadı veya kısmen açık |
| #makale | Araştırma makalesi var |
| #uygulama | Kuruluma hazır uygulama veya çalıştırılabilir sürüm var |
| #güvenlik | Dinleme veya veri çıkarma türünde; yalnızca kendi cihazınızda deneyin |
| #ucuz | Ucuz ve yapımı kolay donanım ister; hedef parça maliyeti yaklaşık 100 doların altı |

Kalan etiketler konuyu (#ses, #görüntü, #hareket, #radyo, #dalga, #işlemci, #ağ, #beyin) ve amacı (#sağlık, #konum, #doğa) gösterir.

## Etikete göre projeler

Birden çok etiketi birlikte aramak için katalogdaki etiket sütununu kullanın.

**Gereken**

- `#evde` (25): CREDO Detector, BirdNET, The Sound of Water, Eulerian Video Magnification, rPPG-Toolbox, ENF analizi, Klavye sesi, Gyrophone, UbiTap, Pocket Schlieren, ELF-SLAM, SonarBeat, Android deprem ağı, Ekrana dokunma sesi, SpiKey, PrintListener, Side Eye, doppler.js, WebGazer, pyroomacoustics, k-Wave, TideMirror, Cup Echo, Vesuvius Challenge, Whisper Leak
- `#telefon` (22): CREDO Detector, BirdNET, The Sound of Water, Eulerian Video Magnification, rPPG-Toolbox, ENF analizi, Klavye sesi, Gyrophone, UbiTap, Pocket Schlieren, ELF-SLAM, SonarBeat, Android deprem ağı, Ekrana dokunma sesi, SpiKey, PrintListener, Side Eye, CamEar, Pixnapping, LiDAR ile köşe arkası, Nexmon CSI, Güç LED’i
- `#laptop` (22): The Sound of Water, Eulerian Video Magnification, rPPG-Toolbox, ENF analizi, Klavye sesi, Gyrophone, doppler.js, WebGazer, pyroomacoustics, k-Wave, TideMirror, Cup Echo, Vesuvius Challenge, Whisper Leak, PIXHELL, Seeing the World through Your Eyes, ORCa, gr-tempest, Hidrojen teleskobu, Mic-E-Mouse, Hertzbleed, GoFetch
- `#ucuz` (8): ESPectre, ESP32 ile ses yönü, Lazer mikrofon, Dokunmatik masa, gr-tempest, Hidrojen teleskobu, TinyLev, CosmicWatch
- `#model` (7): Mic-E-Mouse, Hertzbleed, GoFetch, CamEar, Pixnapping, LiDAR ile köşe arkası, Nexmon CSI
- `#ekdonanım` (9): Deep-TEMPEST, EM Eye, InjectEave, Brain2Qwerty, MindEye2, Vital-Radio, Güç LED’i, Light Commands, RAMBO
- `#yama` (1): Nexmon CSI

**Açıklık**

- `#kod` (30): CREDO Detector, BirdNET, The Sound of Water, Eulerian Video Magnification, rPPG-Toolbox, ENF analizi, Klavye sesi, Gyrophone, doppler.js, WebGazer, pyroomacoustics, k-Wave, TideMirror, Cup Echo, Vesuvius Challenge, Seeing the World through Your Eyes, ESPectre, ESP32 ile ses yönü, Lazer mikrofon, Dokunmatik masa, gr-tempest, CosmicWatch, Mic-E-Mouse, Hertzbleed, GoFetch, Nexmon CSI, Deep-TEMPEST, EM Eye, Brain2Qwerty, MindEye2
- `#makale` (48): CREDO Detector, BirdNET, The Sound of Water, Eulerian Video Magnification, rPPG-Toolbox, ENF analizi, Klavye sesi, Gyrophone, UbiTap, Pocket Schlieren, ELF-SLAM, SonarBeat, Android deprem ağı, Ekrana dokunma sesi, SpiKey, PrintListener, Side Eye, doppler.js, WebGazer, pyroomacoustics, k-Wave, Vesuvius Challenge, Whisper Leak, PIXHELL, Seeing the World through Your Eyes, ORCa, ESP32 ile ses yönü, Dokunmatik masa, gr-tempest, Hidrojen teleskobu, TinyLev, CosmicWatch, Mic-E-Mouse, Hertzbleed, GoFetch, CamEar, Pixnapping, LiDAR ile köşe arkası, Nexmon CSI, Deep-TEMPEST, EM Eye, InjectEave, Brain2Qwerty, MindEye2, Vital-Radio, Güç LED’i, Light Commands, RAMBO
- `#uygulama` (4): CREDO Detector, BirdNET, Eulerian Video Magnification, Android deprem ağı

**Konu**

- `#ses` (25): BirdNET, The Sound of Water, ENF analizi, Klavye sesi, Gyrophone, UbiTap, ELF-SLAM, SonarBeat, Ekrana dokunma sesi, SpiKey, PrintListener, Side Eye, doppler.js, pyroomacoustics, k-Wave, Cup Echo, PIXHELL, ESP32 ile ses yönü, Lazer mikrofon, Dokunmatik masa, TinyLev, Mic-E-Mouse, CamEar, InjectEave, Light Commands
- `#görüntü` (15): CREDO Detector, Eulerian Video Magnification, rPPG-Toolbox, Pocket Schlieren, Side Eye, WebGazer, Cup Echo, Vesuvius Challenge, Seeing the World through Your Eyes, ORCa, gr-tempest, LiDAR ile köşe arkası, EM Eye, MindEye2, Güç LED’i
- `#hareket` (8): Eulerian Video Magnification, Gyrophone, Android deprem ağı, doppler.js, ESPectre, Mic-E-Mouse, CamEar, Nexmon CSI
- `#radyo` (9): ESPectre, gr-tempest, Hidrojen teleskobu, Nexmon CSI, Deep-TEMPEST, EM Eye, InjectEave, Vital-Radio, RAMBO
- `#dalga` (3): k-Wave, TideMirror, TinyLev
- `#işlemci` (3): Hertzbleed, GoFetch, Pixnapping
- `#ağ` (1): Whisper Leak
- `#beyin` (2): Brain2Qwerty, MindEye2

**Amaç**

- `#sağlık` (4): Eulerian Video Magnification, rPPG-Toolbox, SonarBeat, Vital-Radio
- `#güvenlik` (21): Klavye sesi, Gyrophone, Ekrana dokunma sesi, SpiKey, PrintListener, Side Eye, Whisper Leak, PIXHELL, Lazer mikrofon, gr-tempest, Mic-E-Mouse, Hertzbleed, GoFetch, CamEar, Pixnapping, Deep-TEMPEST, EM Eye, InjectEave, Güç LED’i, Light Commands, RAMBO
- `#konum` (6): UbiTap, ELF-SLAM, pyroomacoustics, ESP32 ile ses yönü, Dokunmatik masa, LiDAR ile köşe arkası
- `#doğa` (5): CREDO Detector, BirdNET, Android deprem ağı, Hidrojen teleskobu, CosmicWatch

## Proje kataloğu

Sıra dört kademeli: önce telefon, sonra bilgisayar, sonra ucuz donanım, en son özel model veya pahalı donanım.

### 1 ve 2. kademe: telefon, sonra bilgisayar

| Proje | Ne yapıyor | Not | Etiketler |
| --- | --- | --- | --- |
| [CREDO Detector](https://mdpi.com/2073-8994/12/11/1802) | Kapatılmış kamera sensöründe kozmik ışın ve radyasyon izi yakalıyor | Android ve iOS | #evde #telefon #uygulama #kod #makale #görüntü #doğa |
| [BirdNET](https://github.com/birdnet-team/BirdNET-Analyzer-Sierra) | Kuşu sesinden tanıyor | 6.000’den fazla tür; [çevrimdışı tarayıcı sürümü](https://birdnet.cornell.edu/app/) | #evde #telefon #uygulama #kod #makale #ses #doğa |
| [The Sound of Water](https://arxiv.org/abs/2411.11222) | Dökülen suyun sesinden seviyeyi, kap şeklini ve dolma süresini buluyor | [Model ve kod](https://huggingface.co/bpiyush/sound-of-water-models) | #evde #telefon #laptop #kod #makale #ses |
| [Eulerian Video Magnification](https://people.csail.mit.edu/mrub/evm) | Videodaki görünmez nabız ve hareketi büyütüyor | Hazır sürümü var | #evde #telefon #laptop #uygulama #kod #makale #görüntü #hareket #sağlık |
| [rPPG-Toolbox](https://github.com/ubicomplab/rPPG-Toolbox) | Kameradan nabız ölçüyor | Python | #evde #telefon #laptop #kod #makale #görüntü #sağlık |
| [ENF analizi](https://www.npmjs.org/package/openenf) | Şebeke uğultusundan kaydın zamanını buluyor | En az 3 dakika kayıt; [makale](https://arxiv.org/pdf/2011.00176.pdf); Türkiye için denenmedi | #evde #telefon #laptop #kod #makale #ses |
| [Klavye sesi](https://arxiv.org/abs/2308.01074) | Tuş sesinden basılan harfi tahmin ediyor | Tek laptopta %95; [KRAMS kodu](https://github.com/moahmed0987/KRAMS) bağımsız uygulama | #evde #telefon #laptop #kod #makale #ses #güvenlik |
| [Gyrophone](https://crypto.stanford.edu/gyrophone) | Jiroskopu mikrofon gibi kullanıyor | 2014 kodu; tek kişide rakam tanıma %65 | #evde #telefon #laptop #kod #makale #hareket #ses #güvenlik |
| [UbiTap](https://www.microsoft.com/en-us/research/?p=498140) | Sert yüzeyi cihazın kendi mikrofonlarıyla dokunmatik yapıyor | Dokunmatik masa fikrine en yakın çalışma | #evde #telefon #makale #ses #konum |
| [Pocket Schlieren](https://arxiv.org/pdf/2404.16060) | Yükselen sıcak havayı kamerayla görünür kılıyor |  | #evde #telefon #makale #görüntü |
| [ELF-SLAM](https://arxiv.org/pdf/2210.08493v1.pdf) | Yankıdan iç mekân haritası çıkarıyor |  | #evde #telefon #makale #ses #konum |
| [SonarBeat](https://eng.auburn.edu/~szm0001/papers/ACMTCH2021.pdf) | Nefes hızını temassız ölçüyor | Yöntemi makalede anlatılıyor | #evde #telefon #makale #ses #sağlık |
| [Android deprem ağı](https://research.google/blog/android-earthquake-alerts-a-global-system-for-early-warning/) | İvmeölçerlerle deprem algılıyor | Android’de yerleşik | #evde #telefon #uygulama #makale #hareket #doğa |
| [Ekrana dokunma sesi](https://eprints.soton.ac.uk/500795/1/1903.11137v1.pdf) | Sesten ekranda nereye basıldığını tahmin ediyor |  | #evde #telefon #makale #ses #güvenlik |
| [SpiKey](https://www.schneier.com/?p=62102) | Kilit sesinden anahtar şeklini tahmin ediyor | İdeal koşullarda | #evde #telefon #makale #ses #güvenlik |
| [PrintListener](https://www.arxiv.org/pdf/2404.09214) | Sürtünme sesinden parmak izi özelliği çıkarıyor |  | #evde #telefon #makale #ses #güvenlik |
| [Side Eye](https://www.kaspersky.com/blog/side-eye-attack/49361/) | Sessiz videodan ses bilgisi çıkarıyor | Basit görevlerde denenmiş | #evde #telefon #makale #görüntü #ses #güvenlik |
| [doppler.js](https://github.com/danielrapp/doppler.js) | Duyulmayan sesle el hareketini algılıyor | [SoundWave](https://www.microsoft.com/en-us/research/publication/soundwave-using-doppler-effect-sense-gestures/) makalesinin bağımsız uygulaması | #evde #laptop #kod #makale #ses #hareket |
| [WebGazer](https://webgazer.cs.brown.edu/) | Web kamerasından bakılan yeri tahmin ediyor | Hata yaklaşık 4 derece | #evde #laptop #kod #makale #görüntü |
| [pyroomacoustics](https://pyroomacoustics.readthedocs.io/) | Mikrofon dizisi, yön bulma ve oda simülasyonu | Python kütüphanesi | #evde #laptop #kod #makale #ses #konum |
| [k-Wave](https://k-wave-python.readthedocs.io/en/latest/reconstruction/time_reversal.html) | Kayıttan başlangıç dalgasını geri çıkarıyor | Ses dalgası için; Python sürümü var | #evde #laptop #kod #makale #ses #dalga |
| [TideMirror](https://github.com/wangjiajie265-svg/TideMirror) | Tarayıcıda dalgayı geri oynatıyor | Simülasyon; makalesi yok | #evde #laptop #kod #dalga |
| [Cup Echo](https://github.com/JB243/cup-echo) | Bardaktaki zarı ses ve hareketten tahmin ediyor | 30 sentetik atışta 9 doğru; makalesi yok | #evde #laptop #kod #ses #görüntü |
| [Vesuvius Challenge](https://scrollprize.org/firstscroll) | Kapalı papirüsü açmadan okuyor | [Kod](https://github.com/ScrollPrize/villa) ve veri açık; güçlü ekran kartı kolaylaştırır | #evde #laptop #kod #makale #görüntü |
| [Whisper Leak](https://arxiv.org/abs/2511.03675) | Şifreli yapay zekâ sohbetinin konusunu tahmin ediyor | Paket boyutu ve zamanlamasından | #evde #laptop #makale #ağ #güvenlik |
| [PIXHELL](https://arxiv.org/html/2409.04930v1) | Ekranın çıkardığı sesle veri sızdırıyor | Bilgisayarda zararlı yazılım gerektirir | #laptop #makale #ses #güvenlik |
| [Seeing the World through Your Eyes](https://world-from-eyes.github.io) | Göz yansımasından bakılan sahneyi 3 boyutlu kuruyor | Net kamera; güçlü ekran kartı muhtemelen gerekir | #laptop #kod #makale #görüntü |
| [ORCa](https://arxiv.org/abs/2212.04531) | Parlak nesnenin yansımasından çevreyi kuruyor | Güçlü ekran kartı muhtemelen gerekir | #laptop #makale #görüntü |

### 3. kademe: ucuz ve yapımı kolay donanım

Kolaydan zora sıralı; zorluk mühendislik yargısı. Fiyatlar yurt dışı kaynaklardan, Türkiye fiyatı ve kargo dahil değil.

| Proje | Ne yapıyor | Gereken ve maliyet | Yapım | Etiketler |
| --- | --- | --- | --- | --- |
| [ESPectre](https://github.com/francescopace/espectre) | WiFi dalgalarındaki bozulmadan hareketi algılıyor; dalgalar duvardan da geçiyor | Bir ESP32 kartı (yaklaşık 7 $) ve evdeki WiFi modemi | Çok kolay, lehim yok. Benzer bir proje [nefesi de ölçtüğünü](https://github.com/heyfinal/wifi-ghost) bildiriyor | #ucuz #kod #radyo #hareket |
| [ESP32 ile ses yönü](https://github.com/EkinUgurr/sound-localization-esp32) | İki mikrofonla sesin geliş yönünü gerçek zamanlı buluyor | ESP32 ve iki I2S mikrofon; yaklaşık 25 $ | Kolay. [Benzer sistemin makalesi](https://researchportal.uc3m.es/display/act534045) var. Ham kanal sorununu da çözer | #ucuz #kod #makale #ses #konum |
| [Lazer mikrofon](https://ece4760.github.io/Projects/Spring2025/asc269_nh325/website.html) | Sesle titreşen yüzeye lazer tutup sesi geri çıkarıyor | Lazer, fotodiyot, Pi Pico; toplam 53 $ | Orta: basit analog devre. Ses boğuk ve 1 metreden sonra zayıf. Lazeri göze tutmayın, yalnızca kendi ortamınızda deneyin | #ucuz #kod #ses #güvenlik |
| [Dokunmatik masa](https://github.com/cansik/sonic-touch-localization) | Masaya takılan dört mikrofonla dokunma yerini buluyor | Dört temas mikrofonu ve çok kanallı ses girişi; toplam maliyet doğrulanmadı | Orta. [ALTo makalesinde](https://export.arxiv.org/abs/2108.06837) hata 1,5-2,7 cm | #ucuz #kod #makale #ses #konum |
| [gr-tempest](https://github.com/git-artes/gr-tempest) | Ekran kablosunun sızdırdığı radyo sinyalinden görüntüyü çıkarıyor; [TempestSDR](https://github.com/martinmarinov/TempestSDR) aynı işin önceki sürümü | RTL-SDR alıcı (30-85 $) ve anten | Orta: donanım kolay, ayarı zahmetli. RTL-SDR görüntüsü pahalı alıcılardan zayıf. [Makalesi](https://ieeexplore.ieee.org/document/10022149/figures) var. Yalnızca kendi ekranınızda | #ucuz #laptop #kod #makale #radyo #görüntü #güvenlik |
| [Hidrojen teleskobu](https://arxiv.org/abs/2411.00057) | Samanyolu’ndaki hidrojenin radyo sinyalini alıp dönüşünü ölçüyor | RTL-SDR, yükselteç ve [WiFi ızgara anteni](https://www.rtl-sdr.com/?p=62774); toplam maliyet doğrulanmadı | Orta. Makaleyi bir lise öğrencisi yazmış | #ucuz #laptop #makale #radyo #doğa |
| [TinyLev](https://doi.org/10.1063/1.4989995) | Ses dalgasıyla su damlası ve küçük cisimleri havada tutuyor | Arduino, 72 ultrasonik verici, 3B baskı gövde; [hazır kiti](https://instructables.com/Acoustic-Levitator) var, fiyatı doğrulanmadı | Orta: çok sayıda lehim | #ucuz #makale #ses #dalga |
| [CosmicWatch](https://arxiv.org/abs/2508.12111) | Kozmik müonları yakalayan cep boyu dedektör; CREDO’nun donanımlı hali | Yaklaşık 100 $ | Zor: küçük parça lehimi. Önceki sürüm için yaklaşık 4 saat bildirilmiş | #ucuz #kod #makale #doğa |

### 4. kademe: özel model veya pahalı donanım

| Proje | Ne yapıyor | Not | Etiketler |
| --- | --- | --- | --- |
| [Mic-E-Mouse](https://github.com/AICPS/Mic-E-Mouse) | Fare sensöründen konuşma çıkarıyor | 4 kHz ve 16.000 DPI üstü fare | #model #laptop #kod #makale #hareket #ses #güvenlik |
| [Hertzbleed](https://github.com/FPSG-UIUC/hertzbleed) | Frekans değişiminden şifreleme anahtarı çıkarıyor | Kod tek bir Intel modelinde test edilmiş | #model #laptop #kod #makale #işlemci #güvenlik |
| [GoFetch](https://gofetch.fail/) | Apple M serisi işlemcide anahtar çıkarıyor | Çekirdek eklentisi gerekip gerekmediği doğrulanmadı | #model #laptop #kod #makale #işlemci #güvenlik |
| [CamEar](https://arxiv.org/pdf/2611.27964) | Kamera verisindeki jiroskoptan hoparlördeki konuşmayı çözüyor | En iyi sonuç altı yeni Android modelinde | #model #telefon #makale #hareket #ses #güvenlik |
| [Pixnapping](https://www.malwarebytes.com/pt/blog/news/2025/10/pixel-stealing-pixnapping-attack-targets-android-devices) | Başka uygulamaların piksellerini zamanlamadan okuyor | Pixel ve Galaxy S25’te denenmiş | #model #telefon #makale #işlemci #güvenlik |
| [LiDAR ile köşe arkası](https://cornar.media.mit.edu/) | Köşenin arkasındaki nesneyi takip ediyor | Telefon sınıfı LiDAR | #model #telefon #makale #görüntü #konum |
| [Nexmon CSI](https://github.com/seemoo-lab/nexmon_csi) | WiFi ile hareket algılamanın ham verisini çıkarıyor | Birkaç Broadcom çipi; telefonda root ister | #model #yama #telefon #kod #makale #radyo #hareket |
| [Deep-TEMPEST](https://arxiv.org/html/2407.09717v1) | HDMI sızıntısından ekranı okuyor | Anten ve radyo alıcısı | #ekdonanım #kod #makale #radyo #güvenlik |
| [EM Eye](https://emeyeattack.github.io/Website) | Elektromanyetik sızıntıdan kamera görüntüsünü çıkarıyor | Ekipman 3.000 doların altında | #ekdonanım #kod #makale #radyo #görüntü #güvenlik |
| [InjectEave](https://arxiv.org/pdf/2609.04785) | Kulaklık sesini 30 metreye kadar dinliyor | Kodu kısmen açık | #ekdonanım #makale #radyo #ses #güvenlik |
| [Brain2Qwerty](https://ai.meta.com/blog/brain2qwerty-brain-ai-human-communication/) | Beyin kaydından yazılan cümleyi çözüyor | MEG; kelime doğruluğu %61 | #ekdonanım #kod #makale #beyin |
| [MindEye2](https://arxiv.org/pdf/2403.11207v2) | Beyin taramasından görülen resmi çiziyor | fMRI | #ekdonanım #kod #makale #beyin #görüntü |
| [Vital-Radio](https://people.csail.mit.edu/fadel/papers/vitalradio-paper.pdf) | 8 metreden nefes ve nabız ölçüyor |  | #ekdonanım #makale #radyo #sağlık |
| [Güç LED’i](https://eprint.iacr.org/2023/923) | LED titremesinden şifreleme anahtarı çıkarıyor | Kart okuyucu, 65 dakikalık kayıt | #ekdonanım #telefon #makale #görüntü #güvenlik |
| [Light Commands](https://arxiv.org/abs/2006.11946) | Lazerle sesli asistana komut veriyor | Göz için tehlikeli | #ekdonanım #makale #ses #güvenlik |
| [RAMBO](https://arxiv.org/pdf/2409.02292) | Belleği radyo vericisine çevirip veri sızdırıyor | Bilgisayarda zararlı yazılım gerektirir | #ekdonanım #makale #radyo #güvenlik |

## Mağaza ve yasa uyarıları

Sorun çoğu zaman tekniğin kendisi değil, nasıl kullanıldığı. Aynı mikrofon kodu kuş sesi tanırsa sorunsuz olabilir, başkasını gizlice dinlerse hem mağazadan döner hem suç oluşturabilir.

Bu bölüm uyarı amaçlıdır, hukuki görüş değildir. Kaynaklara 24 Aralık 2026’da bakıldı. Yayından önce güncel kural metnini, ticari işlerde bir avukatı kontrol edin.

### Kullanıma göre uyarılar

Sağdaki değerlendirmeler, aşağıdaki kurallardan çıkarılan yorumdur; mağazaların bu projeler için verdiği kararlar değildir.

| Tür | Örnekler | Dikkat |
| --- | --- | --- |
| Doğa, ölçüm, oyun, eğitim | BirdNET, CREDO, The Sound of Water, doppler.js, Pocket Schlieren, TideMirror | Genelde yayınlanabilir görünüyor. Mikrofon veya kamera izninin nedenini açıkça yazın |
| Nabız ve nefes | rPPG-Toolbox, Eulerian Video Magnification, SonarBeat | Tıbbi iddia varsa takılabilir. “Tıbbi cihaz değildir” uyarısı ve sağlık beyanı gerekir |
| Sürekli dinleyen uygulamalar | Alışılmadık ses yakalama, gürültüyü canlı öğrenme, toplantı mikrofonu | Görünür bildirim ve rıza olmadan yayınlanması zor. Sesi cihazda işleyip kaydetmemek riski azaltır |
| Evde kişi takibi | Kamerasız ev içi takip, ESPectre, Nexmon CSI | Başkasını habersiz izlemek için sunulursa yayınlanamayabilir. Evdekilerin bilgisi gerekir |
| Dinleme ve veri çıkarma gösterileri | Klavye sesi, Gyrophone, PrintListener, SpiKey, Side Eye, CamEar, Pixnapping | Bu haliyle mağazada doğrudan yayınlanması beklenmez. Kendi cihazında çalışan eğitim veya savunma aracı olarak yeniden tasarlanırsa şansı artar |
| Bilgisayar ve donanım araştırmaları | gr-tempest, lazer mikrofon, Hertzbleed, GoFetch, RAMBO | Mağaza konusu değil, ama başkasının cihazında veya konuşmasında denemek suç olabilir |

### Mağazaların kuralları

| Mağaza | Öne çıkan kısıt |
| --- | --- |
| Google Play | [İzleme uygulamaları](https://support.google.com/googleplay/android-developer/answer/9888380) yalnızca ebeveynin çocuğunu veya kurumun çalışanını izlemesi için kabul ediliyor; eş gibi başka bir yetişkini izlemek rızası olsa bile yasak. Kabul edilenlerde kalıcı bildirim şart |
| Google Play | [Güvenlik açığından yararlanan kod](https://support.google.com/googleplay/android-developer/answer/9888379?hl=en) ve hack yöntemi öğreten uygulamalar yasak |
| Google Play | [Sağlık uygulamaları](https://support.google.com/googleplay/android-developer/answer/16679511?hl=en) beyan formu, gizlilik politikası ve tıbbi cihaz değilse bunu söyleyen bir uyarı istiyor |
| Android sistemi | Uygulama arka plandayken [mikrofon servisi başlatılamıyor](https://developer.android.com/develop/background-work/services/fgs/restrictions-bg-start); istisnalar sınırlı |
| Apple App Store | [Kural 2.5.14](https://developer.apple.com/app-store/review/guidelines/): kayıt için açık rıza ve görünür veya sesli işaret gerekiyor. Kural 1.4.1: yalnızca telefon sensörüyle tansiyon, ateş, kan şekeri veya kan oksijeni ölçtüğünü söyleyen uygulamalar yasak |
| Samsung Galaxy Store | [Rehber](https://developer.samsung.com/galaxy/distribute/distribution-guide) rızasız veri erişimini ve gereksiz izni yasaklıyor; yayınlanan her ülkenin yasasına uyum istiyor |
| Huawei AppGallery | [Politika sayfası](https://developer.huawei.com/consumer/en/doc/start/policycenter-0000001053129900) gizliliği tehdit eden gereksiz izinleri ve kendiliğinden açılan arka plan servislerini yasaklıyor. Ayrıntılı inceleme kuralları okunamadı |
| F-Droid | [Uygulamanın tamamı açık kaynak olmalı](https://www.f-droid.org/en/docs/Inclusion_Policy/); gizliliği etkileyen özellikler uyarı etiketiyle gösteriliyor |

**Mağaza dışından APK dağıtmak:** Google, sertifikalı Android cihazlarda [geliştirici doğrulaması](https://developer.android.com/developer-verification) istemeye başladı. Uygulama Eylül 2026’da dört ülkede başladı, 2027’de dünyaya yayılacak. Türkiye için ayrı bir tarih bulunamadı. [ADB ile kurulum muaf](https://blog.ostorlab.co/android-requires-developer-verification-starting-from-2026.html), yani kendi cihazınızda deneme yapmayı engellemiyor.

### Ülkelerin yasaları

| Yer | Öne çıkan kısıt |
| --- | --- |
| Türkiye, konuşma kaydı | [TCK 133](https://or.av.tr/mevzuat/tck-madde-133-kisiler-arasindaki-konusmalarin-dinlenmesi-ve-kayda-alinmasi/): başkalarının özel konuşmasını aletle dinlemek veya kaydetmek 2-5 yıl hapis. Katıldığınız konuşmayı diğerlerinin rızası olmadan kaydetmek de suç: 6 ay-2 yıl hapis veya adli para cezası |
| Türkiye, araçlar | [TCK 245/A](https://av-saimincekas.com/kanun/turk-ceza-kanunu/madde-245a-tck/): yalnızca bilişim suçu işlemek için yapılmış program veya cihazı üretmek, satmak, hatta bulundurmak suç. Meşru kullanımı olan araçların durumu somut olaya göre tartışılıyor |
| Türkiye, kişisel veri | [KVKK](https://www.kvkk.gov.tr/Icerik/8184/Ozel-Nitelikli-Kisisel-Verilerin-Islenmesine-Iliskin-Rehber): sağlık ve biyometrik veri özel nitelikli sayılıyor. Nabız ve parmak izi gibi veriler için açık rıza veya kanundaki başka bir şart gerekir |
| Avrupa Birliği | Uygulama tıbbi amaçla sunulursa [tıbbi cihaz](https://www.ibanet.org/digital-biomarkers-wearable-health-technology) sayılabilir. İşyerinde ve okulda [duygu tanıyan yapay zekâ](https://cms.law/en/bgr/legal-updates/eu-commission-issues-guidelines-on-prohibited-ai-practices-part-ii) tıbbi ve güvenlik istisnaları dışında yasak |
| Almanya | Fark ettirmeden ses veya görüntü kaydedip kablosuz aktaran [cihazlar yasak](https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/EN/2024/20241129_Spionagegeraete.html). ESP32 ile yapılan gizli bir dinleyici de bu kapsama girebilir |
| ABD | Asıl amacı gizli dinleme olan cihazların [üretimi, satışı ve reklamı yasak](https://www.law.cornell.edu/uscode/text/18/2512). Federal yasada [taraflardan birinin rızası](https://www.law.cornell.edu/uscode/text/18/2511) kayıt için yetiyor; bazı eyaletler herkesin rızasını istiyor |

Bu liste bütün ülkeleri kapsamıyor. Türkiye’de radyo alıcısıyla (RTL-SDR) dinlemenin sınırları da doğrulanamadı; radyo projelerinden önce BTK kurallarına bakılmalı.

### Yayından önce kontrol listesi

- Yalnızca kullanıcının kendi cihazını ve kendi ortamını ölçün.
- Ham sesi ve görüntüyü cihazda işleyin; gerekmiyorsa kaydetmeyin ve göndermeyin.
- Kayıt sürerken bunu ekranda gösterin.
- İzni isterken nedenini açıkça yazın; gizlilik politikasını ekleyin.
- Tanıtımda “gizli”, “casus”, “dinle” gibi ifadelerden kaçının; işlev de gerçekten gizli olmamalı.
- Sağlık ölçümünde tıbbi iddia kurmayın.

## Viral iddialar: zar ve su

**Bardaktaki zar.** GPT-6.3 Astra videolarında model, çarpma seslerinden ve fizik simülasyonundan sonucu tahmin ediyor. [Bağımsız, kontrollü bir deney yok](https://medium.com/arabianpost/gpt-6-3-astra-models-hidden-dice-movements-from-recordings-091d2536943a). Açık kaynak denemesi [Cup Echo](https://github.com/JB243/cup-echo), 30 sentetik atışta 9 doğru bildi; şansla beklenen 5.

**Sudaki yazı.** [Bir videoda](https://www.youtube.com/shorts/Gk6T5lx8qNI) Astra, parmak çekildikten sonraki bir saniyelik dalga görüntüsünden harfi tahmin ediyor. Kişisel bir deneme, makalesi veya kodu bulunamadı. Fiziği zardan sağlam: küçük dalgalar neredeyse doğrusal davranır ve başlangıç şeklinin bilgisini bir süre taşır.

**Rulet.** [2012 tarihli çalışma](https://www.arxiv.org/abs/1204.6412) topun ve çarkın hareketinden en az %18 beklenen getiri bildirdi, ama yalnızca 22 denemeyle.

## Time reversal

Dağılan dalga kaydedilip tersten geri yollanırsa çıktığı noktada yeniden toplanır.

- **Suda:** [Nature Physics, 2016](https://www.nature.com/articles/nphys3810). Kap aniden sarsılınca dağılan şekiller geri belirdi.
- **Dokunmatik yüzey:** [Tek sensörle](https://physicsworld.com/?p=22038) vuruşun yeri ses imzasından bulunuyor.
- **Odada ses odaklama:** [Bir hoparlör ve mikrofonla](https://physics.byu.edu/docs/publication/3070) sınıfta gösterildi.
- **Simülasyon:** [TideMirror](https://github.com/wangjiajie265-svg/TideMirror) (tarayıcı) ve [k-Wave](https://k-wave-python.readthedocs.io/en/latest/reconstruction/time_reversal.html) (Python).
- **Laboratuvar işi:** [sesle alev söndürme](https://pmc.ncbi.nlm.nih.gov/articles/PMC11615315) (odada 130 dB, evde denemeyin), [doku içinde ışık odaklama](https://source.washu.edu/2011/02/guide-star-lets-scientists-see-deep-into-human-tissue/), [deprem kaynağı bulma](https://arxiv.org/pdf/2210.06636).

## Şehir gürültüsünde çalışmak

Çevre gürültüsünü sürekli öğrenme fikri işe yarar ve matched filter ile birleşir. Gürültü beyaz değilse en iyi matched filter, gürültünün spektrumunu da bilmek zorundadır: önce öğrenilen spektrumla sinyal beyazlatılır, sonra bilinen desen aranır.

Önerilen sıra (mühendislik yargısı, test edilmedi):

1. Mümkünse bilinen bir sinyal yollayın, örneğin 18-20 kHz bandında bir chirp. Şehir gürültüsünün enerjisi çoğunlukla daha alçak frekanslardadır.
2. Bant geçiren filtre uygulayın.
3. Gürültü spektrumunu sürekli güncelleyin. [Minimum statistics](https://www.iks.rwth-aachen.de/publikationen/publications-detail//martin94b/) bunu sessizlik beklemeden yapıyor.
4. Beyazlatma ve matched filter uygulayın.
5. Korna gibi ani sesleri ayıklayın: o anı atın, ölçümü tekrarlayıp ortalayın.

[RNNoise](https://GitHub.com/xiph/rnnoise) hafif ve açık kaynak, ama konuşma için eğitilmiş. Masaya vuruş veya chirp gibi sinyalleri gürültü sanıp silebilir.

## Fikir: gürültüyü canlı öğrenen sistem

Sistem ortamı sürekli dinler ve her gürültü türü için bir kalıp tutar. İlk kornayı kaçırabilir; aynı korna tekrarlandıkça kalıp netleşir ve bastırma iyileşir.

- **Yöntem:** online NMF (negatif olmayan matris ayrıştırma). Spektrum kalıplara ayrılır, yeni gürültü kütüphaneye eklenir, tekrar eden gürültünün kalıbı güncellenir. Gürültü kalıplarını [kayıt sürerken öğrenen](https://arxiv.org/pdf/1709.05362) ve [değişken gürültüde kare kare çalışan](https://www.mit.edu/~paris/pubs/duan-interspeech2012.pdf) örnekleri var. İkisi de konuşma için geliştirilmiş, masaya vuruşta denenmeli.
- **Risk:** kendi sinyaliniz de gürültü sanılıp öğrenilebilir. Ölçüm sırasında öğrenmeyi dondurun.
- **Sınır:** hiç duyulmamış, tek seferlik bir ses ilk gelişinde bastırılamaz.

**Elektromanyetik gürültüye taşımak.** Aynı yaklaşım tek boyutlu her sinyale uyarlanabilir. Şebekenin 50 Hz’i ve harmonikleri gibi periyodik gürültülerde kalıp daha çabuk oturur. İki fark var: radyo sinyalinde faz önemlidir, klasik NMF ise yalnızca genlikle çalışır; bu yüzden adaptif filtre veya karmaşık sayılı sözlük öğrenme gerekir. Ayrıca radyo frekansını örneklemek için ses kartı yetmez, radyo alıcısı gerekir.

## Canlı öğrenme kaynakları

Canlı öğrenme bu belgedeki birçok fikrin ortak parçası. Tek bir yöntem değil; literatürde beş ayrı adla geçiyor. Doğru adı seçmek aramayı ve kod bulmayı kolaylaştırır. Kodların yayımlandığı görüldü, hiçbiri çalıştırılmadı.

### Hangi fikirde hangisi

| Fikir | Uygun yöntem | Başlangıç noktası |
| --- | --- | --- |
| Sürekli uğultu, şebeke sesi | Adaptif filtre | padasip |
| Korna gibi tekrar eden sesler | Online NMF | GCC-NMF |
| Alışılmadık ses yakalama | Akan veride anormallik bulma | River |
| Yeni ses türünü birkaç örnekle ekleme | Az örnekle artımlı öğrenme | FCAC |
| Kameradan nabız | Çalışırken uyum (test-time adaptation) | Bi-TTA makalesi |
| Gergin mi, sakin mi | Kişinin sakin haline göre kalibrasyon | Kişiye özel stres çalışması |

### Kaynaklar ve kodlar

| Yöntem | Kaynak | Kod | Not |
| --- | --- | --- | --- |
| Adaptif filtre | [padasip](https://pypi.org/pypi/padasip) | [GitHub](https://github.com/matousc89/padasip) | Python. LMS, NLMS ve yenilik algılama; örnek örnek besleniyor |
| Adaptif filtre | [pyaec](https://github.com/joeoct93/pyaec) | Aynı adres | Python. Yankı silme için sade örnekler; öğrenmek için uygun |
| Online NMF | [Ses temizlemede online NMF](https://arxiv.org/pdf/2110.03114) | Kod aranmadı | Gürültü sözlüğünü kayıt sürerken öğreniyor; fikre en yakın makale |
| NMF ve yön | [RT-GCC-NMF](https://export.arxiv.org/pdf/1904.03130) | [gcc-nmf](https://github.com/audiobucket/gcc-nmf) | Gerçek zamanlı örnekleri var; sözlük önceden öğreniliyor |
| Akan veriden öğrenme | [River makalesi](https://arxiv.org/pdf/2012.04740) | [River](https://github.com/online-ml/river) | Python. Her veriyle güncellenen modeller, anormallik ve değişim algılama |
| Unutmadan öğrenme | [Avalanche](https://arxiv.org/pdf/2302.01766.pdf), [unutma sorununun temel makalesi](https://arxiv.org/pdf/1612.00796) | [Avalanche](https://github.com/ContinualAI/avalanche) | PyTorch. Araştırma ve karşılaştırma için |
| Az örnekle yeni ses | [FCAC](https://arxiv.org/pdf/2305.19539v1.pdf), [cihazda artımlı ses tanıma](https://arxiv.org/abs/2512.17932) | [FCAC](https://github.com/vinceasvp/FCAC) | Eski sesleri unutmadan yenisini ekliyor |
| Çalışırken uyum | [Kapsamlı tarama](https://arxiv.org/html/2303.15361v2), [tuzakları](https://ar5iv.labs.arxiv.org/html/2306.03536) | [test-time-adaptation](https://github.com/mariodoebler/test-time-adaptation), [TTAB](https://github.com/lins-lab/ttab) | Etiketsiz veriyle uyum; örnekler çoğunlukla görüntü |
| Kameradan nabızda uyum | [Bi-TTA](https://arxiv.org/html/2409.17316v1), [PhysRAP](https://arxiv.org/html/2510.01282v1) | PhysRAP kodunun açık olduğunu yazıyor; adresi doğrulanmadı | Işık ve ortam değişince modeli yerinde uyarlıyor |
| Kişiye göre stres | [Kişiye özel kalibrasyon](https://arxiv.org/abs/1910.01770) | Makale açık kaynak diyor; adresi doğrulanmadı | 100 kalibrasyon örneğiyle %95,2 doğruluk bildiriyor. Ses veya kamera değil, giyilebilir sensör türü veriler |

### Cihaz üzerinde eğitim

| Hedef | Araç | Not |
| --- | --- | --- |
| Android | [LiteRT cihazda eğitim](https://developers.google.com/edge/litert/conversion/tensorflow/build/ondevice_training) | Java veya C++ ile kullanılabiliyor |
| Android | [ONNX Runtime eğitim örneği](https://onnxruntime.ai/docs/tutorials/on-device-training/android-app.html) | Hâlâ geliştirilip geliştirilmediğini başlamadan kontrol edin |
| Mikrodenetleyici | [tiny-training](https://github.com/mit-han-lab/tiny-training), [makalesi](https://arxiv.org/abs/2206.15472v2) | 256 KB bellekte eğitim |
| Mikrodenetleyici | [AIfES](https://github.com/Fraunhofer-IMS/AIfES_for_Arduino), [TinyOL](https://arxiv.org/pdf/2103.08295) | TinyOL C++ ile yazılmış, yeni veriyi tek tek öğreniyor; TinyOL kodu bulunamadı |

### Dikkat edilecekler

- **Yanlış şeyi öğrenmek:** Sistem hedef sesi gürültü sanıp silebilir. Ölçüm sırasında öğrenmeyi dondurun. Sesle hız sensörü simülasyonunda da yanlış öğrenme hatayı büyüttü.
- **Unutmak:** Yeni sesi öğrenirken eskisini kaybedebilir. Küçük bir örnek deposu veya ayrı kalıplar tutun.
- **Yavaş kayma:** Kişi uzun süre gergin kalırsa sistem bunu “normal” sayabilir. İlk sakin ölçümü saklayıp onunla da karşılaştırın.
- **Geri dönüş:** Son iyi modeli saklayın; hata artarsa ona dönün.

### Önerilen başlangıç

Derin öğrenmeden başlamayın. İlk sürüm için sinyal işleme ve küçük bir istatistik modeli yeter: adaptif filtre sürekli gürültüyü bastırır, River geri kalanında alışılmadık olanı işaretler. Bu ikisi yetmezse online NMF, en son cihazda eğitim denenir. Bu sıra mühendislik yargısıdır, ölçülmedi.

## Fikir: sesin yönünü bulmak

Ses, dizideki her mikrofona biraz farklı zamanda ulaşır. Bu farktan (TDOA) kaynağın yönü, uygun yerleşimde konumu bulunur. Yaygın yöntem [GCC-PHAT](https://speechbrain.readthedocs.io/en/v1.0.2/tutorials/preprocessing/multi-microphone-beamforming.html). Açık kaynak [pyroomacoustics](https://pyroomacoustics.readthedocs.io/) ile önce simülasyonda denenebilir; [makalesi](https://arxiv.org/pdf/1710.04196) de var.

Birçok laptop ve telefonda birden fazla mikrofon bulunur, ama işletim sistemi çoğu zaman tek ve işlenmiş bir kanal verir. **İlk iş, ham kanallara ayrı ayrı erişilip erişilemediğini kontrol etmek.**

## İki fikrin birleşimi: gürültünün neye benzediğini ve nereden geldiğini öğrenmek

Sistem kornanın hem sesini hem yönünü öğrenir, o yönü bastırıp hedefi dinler.

- **En yakın çalışma:** [RT-GCC-NMF](https://export.arxiv.org/pdf/1904.03130). İki mikrofonla ve gerçek zamanlı olarak NMF kalıplarını sesin geliş yönüyle birleştiriyor. Farkı, kalıpları önceden öğrenmesi; sizin fikriniz bunları ortamda canlı öğreniyor.
- **Klasik yol:** MVDR beamformer. Gürültünün mikrofonlar arasındaki ilişkisini (uzaysal kovaryans) öğrenip o yönleri bastırır. Ani değişen gürültüde [eski yönleri bastırmaya devam edebiliyor](https://arxiv.org/html/2605.08554); aynı çalışma, değişimi yakalayıp öğrenmeyi sıfırlayan bir çözüm öneriyor.
- **Sınır:** az sayıda ve birbirine yakın mikrofonla, özellikle alçak frekanslarda yön ayrımı zayıf kalır.

### Buradan çıkabilecek projeler

Bunlar beyin fırtınası fikirleri; hiçbiri denenmedi.

| # | Fikir | Ne yapar | Not | Etiketler |
| --- | --- | --- | --- | --- |
| 1 | Şehirde çalışan dokunmatik masa | Sokak yönünü bastırır, vuruşun yerini bulur | İlk deney için önerilen | #evde #telefon #laptop #ses #konum |
| 2 | Akustik kamera | Odanın ses haritasını ekrana bindirir, vızıldayan cihazı gösterir | İyi çözünürlük için daha çok mikrofon gerekir | #ekdonanım #ses #görüntü #konum |
| 3 | Alışılmadık ses yakalama | Odanın normalini öğrenir; cam kırılması veya damlayan musluğu fark eder | En ilgi çekici bulunan | #evde #telefon #laptop #ses |
| 4 | Toplantı mikrofonu | Konuşana yönelir, kimin ne zaman konuştuğunu ayırır | Katılanların bilgisi ve izni gerekir | #evde #laptop #ses #konum |
| 5 | Kamerasız ev içi takip | Ayak ve kapı sesinden hareketi izler, düşmeyi fark eder | Evdekilerin izni gerekir; tek başına güvenlik sistemi sayılmaz | #evde #laptop #ses #sağlık #konum |
| 6 | Arıza teşhisi | Kombi veya rulmanın sesindeki değişimi yeriyle bulur | Sağlam haldeki sesin kaydı gerekir | #evde #telefon #laptop #ses #konum |
| 7 | Doğa sesi takibi | BirdNET ile birleşip kuşun hangi yönde öttüğünü bulur | Açık alanda rüzgâr sorun olur | #evde #laptop #ses #doğa #konum |
| 8 | Seçici kulaklık | Trafiği kısar, yanınızdaki kişiyi bırakır | Çok düşük gecikme gerekir | #model #ses |
| 9 | Parazit bulucu | Anten dizisiyle parazit yayan cihazın yönünü bulur | Ek donanım: antenler ve çok kanallı radyo alıcısı | #ekdonanım #radyo #konum |
| 10 | Sesle hız sensörü | Telefon hareket ederken yankılardan kendi hızını ölçer, ivmeölçerin kaymasını azaltır | Ayrıntısı ve uç durumları aşağıda | #evde #telefon #ses #hareket #konum |

1 ve 3 aynı altyapıyı paylaşıyor: ortamı öğrenen model kurulunca ikisi de denenebilir.

### Fikirlerin makaleleri ve kaynak kodları

Bunlar fikirlerin kendisi değil, dayanabilecekleri en yakın çalışmalar. Kodların yayımlandığı görüldü, hiçbiri çalıştırılmadı.

| # | Fikir | Makale | Kaynak kod | Eksik kalan |
| --- | --- | --- | --- | --- |
| 1 | Dokunmatik masa | [ALTo](https://export.arxiv.org/abs/2108.06837), [MM-Tap](https://island520.github.io/pdf/MM-Tap.pdf) | [sonic-touch-localization](https://github.com/cansik/sonic-touch-localization) (bağımsız proje) | Üçü de yüzeye takılan ek sensör kullanıyor. Cihazın kendi mikrofonlarını kullanan UbiTap’in kodu bulunamadı |
| 2 | Akustik kamera | [Acoular makalesi](https://doi.org/10.1016/j.apacoust.2016.09.015) | [Acoular](https://github.com/acoular/acoular) | Çok kanallı mikrofon dizisi kaydı ister |
| 3 | Alışılmadık ses yakalama | [DCASE anomali temel sistemi](https://arxiv.org/abs/2303.00455) | [Temel sistem kodu](https://github.com/nttcslab/dcase2023_task2_baseline_ae); ev sesleri için [DESED](https://github.com/DCASE-REPO/DESED_task) | Anomali kodu makine sesleri için; ev ortamına uyarlanmalı |
| 4 | Toplantı mikrofonu | [Çok kanallı DiariZen](https://arxiv.org/html/2510.14551v1), [pyannote.audio](https://arxiv.org/pdf/1911.01255) | [DiariZen](https://github.com/BUTSpeechFIT/DiariZen), [pyannote.audio](https://github.com/pyannote/pyannote-audio) | Konuşana yönelme ayrıca eklenmeli |
| 5 | Kamerasız ev içi takip | [Ayak sesi algılama](https://kar.kent.ac.uk/91424), [sesten düşme algılama](https://arxiv.org/abs/2208.10659), [duyulmayan sesle düşme algılama](https://doi.org/10.1145/3478094) | Bu makalelerin kodu bulunamadı. Yön ve takip için [ODAS](https://github.com/introlab/odas) | 2022 tarihli makaleye göre herkese açık sesli düşme veri kümesi yoktu |
| 6 | Arıza teşhisi | [DCASE 2025 görev tanımı](https://export.arxiv.org/pdf/2506.10097) | 3 numaradaki temel sistem; yer bulmak için Acoular | İkisini birleştiren hazır bir proje aranmadı |
| 7 | Doğa sesi takibi | [HARKBird](https://www.isca-archive.org/interspeech_2016/suzuki16b_interspeech.html), [OpenSoundscape](https://par.nsf.gov/biblio/10441480) | [OpenSoundscape yer bulma örneği](https://opensoundscape.readthedocs.io/en/latest/tutorials/acoustic_localization.html) | OpenSoundscape zaman eşlemeli birden çok kayıt cihazı ister |
| 8 | Seçici kulaklık | [Semantic Hearing](https://arxiv.org/pdf/2311.00320), [Look Once to Hear](https://arxiv.org/abs/2405.06289) | [Look Once to Hear kodu](https://github.com/vb000/LookOnceToHear); [Semantic Hearing proje sayfası](https://semantichearing.cs.washington.edu) | İki kulakta mikrofonu olan kulaklık ister |
| 9 | Parazit bulucu | [KrakenSDR ile GNSS paraziti bulma](https://doi.org/10.3390/s24010072) | [krakensdr\_doa](https://github.com/krakenrf/krakensdr_doa) | Beş kanallı radyo alıcısı ister |

Birkaç fikirde ortak altyapı olarak [ODAS](https://github.com/introlab/odas) kullanılabilir ([makalesi](https://arxiv.org/abs/2103.03954)): C ile yazılmış, ucuz gömülü donanım için tasarlanmış, MIT lisanslı bir ses yönü bulma ve takip kütüphanesi.

## Fikir: sesle hız sensörü

Telefon duyulması zor bir ses yollar ve yankısını dinler. Telefon hareket edince yankının frekansı kayar; bu kaymadan telefonun çevresine göre hızı bulunur. Amaç, iç mekânda konum bulurken ivmeölçerin biriken hatasını azaltmak. Denizaltılardaki Doppler hız ölçerin (DVL) havadaki karşılığıdır.

Telefon duvara saniyede 0,5 metre hızla yaklaşırsa 20 kHz’lik ses yaklaşık 58 Hz kayar. Hoparlörden mikrofona doğrudan gelen seste kayma olmaz, çünkü ikisi birlikte hareket eder.

- **Neyi düzeltir:** hız hatasının birikmesini ve “şu an duruyorum” bilgisini. Konum hatası yine büyür, ama çok daha yavaş.
- **Neyi düzeltmez:** yönü. Manyetometrenin yerini tutmaz.

### Uç durumlar

Hesaplar basit fizik modelinden; hiçbiri telefonda ölçülmedi.

| Durum | Ne olur | Sistem ne yapmalı |
| --- | --- | --- |
| Boşluk: duvar da zemin de yok | Yankı yok, çevreye göre hız ölçülemez. Geriye doğrudan ses kalır; onun varış süresi havanın akışıyla değişir. 15 cm aralıkta 1 m/s hava akışı yaklaşık 1,3 mikrosaniye, yani 20 kHz’de 9 derece faz farkı yapar | Hız sensörü susar, rüzgâr ölçere dönüşür. 1 derece sıcaklık değişimi de yaklaşık 6 derece faz yaptığı için iki zıt yönde ölçüm gerekir |
| Açık alan: yalnızca zemin var | Zemin yankısı dikey hızı verir. Yatay hız, ancak pürüzlü zeminden eğik dönen zayıf yankılardan çıkar. DVL’nin deniz tabanında yaptığı budur | Zemine yönelmek; güven düşükse GPS’e geçmek |
| Tek duvar | Yalnızca duvara doğru veya duvardan uzağa olan hız görünür. Duvara paralel yürümek kayma üretmez | O tek yönü düzeltmek, diğerlerini ivmeölçere bırakmak |
| Uzun koridor | Yan duvarlar ilerleme hızını göstermez; uçtaki duvar da uzaksa yankısı zayıftır | Kapı ve köşe gibi çıkıntıların yankısını kullanmak |
| Normal oda | Farklı yönlere bakan en az üç yüzey varsa hızın üç bileşeni de bulunabilir | En iyi çalışma bölgesi |
| Kalabalık veya hareketli eşya | Yürüyen insan, telefon hareket ediyormuş gibi kayma üretir | Çoğunlukla uyuşmayan yankıyı atmak |
| Kullanıcının eli ve gövdesi | Telefonla birlikte hareket eder, kayması sıfıra yakındır; sahte bir “duruyorum” bilgisi verebilir | En yakın yankıları ayıklamak |
| Kutu içinde, telefon kutuda serbest | Yankı çok güçlü ama iç içe: 15 cm’deki duvarın yankısı 0,9 milisaniyede döner. 4 kHz’lik bir chirp yaklaşık 4 cm’den yakın yüzeyleri ayıramaz | Tek tek yankı yerine kutunun genel ses imzasına bakmak |
| Kutu içinde, telefon kutuya sabit | Kutu taşınsa bile hiç kayma olmaz. Sonar “duruyorum” der, ama telefon gidiyordur | Tehlikeli durum: ivmeölçerle çelişkiyi aramak, sonar güvenini düşürmek |
| Cep, çanta, sünger | Ses emilir, yankı kaybolur veya hep aynı kalır | Sonarı kapatmak |

### Çıkan ders

Sensör mutlak hızı değil, **sesin çarptığı yüzeylere göre hızı** ölçer. Kapalı kutu, asansör ve otobüs bu yüzden aynı problemdir: içeride her şey birlikte gider. Sabit hızda ivmeölçer de bir şey hissetmediği için bu iki sensör kutunun hareketini tek başına anlayamaz; hızlanma ve yavaşlama anları yakalanabilir. Barometre asansörde, GPS otobüste yardımcı olur.

İki uç arasındaki belirleyici, kaç farklı yönden temiz yankı geldiğidir: sıfır yönde hız yok, bir yönde tek bileşen, üç bağımsız yönde tam hız. Bu yüzden sistem hızla birlikte her yön için bir **güven değeri** üretmeli ve birleştirme filtresi (ör. Kalman) ivmeölçere ne kadar dayanacağını buna göre seçmeli.

### Benzer çalışmalar

Fikir tümüyle yeni değil. Yeni olabilecek dar kısım aşağıdaki akademik sınavda ayrıştırıldı.

| Çalışma | Yaptığı |
| --- | --- |
| [BatTracker](https://zhoubinwy.github.io/pdf/battracker.pdf) | En yakın örnek: telefonun ivmeölçer hatasını çevredeki nesnelere olan ses mesafesiyle düzeltiyor |
| [IALoc](https://www.researchgate.net/publication/373530497_IALoc_Audio_Chirp_based_Indoor_Tracking_System-Free_from_IMU_Sensors_Dependence) | Chirp ile iç mekân takibinde Doppler hız tahmini kullanıyor; tam metin okunamadı |
| [Kapı ve duvar işaretleri, 2026](https://www.frontiersin.org/journals/computer-science/articles/10.3389/fcomp.2026.1834280/full) | Telefonun hoparlörüyle kapı ve duvarları tanıyıp yürüyüş hatasını düzeltiyor |
| [ELF-SLAM](https://arxiv.org/pdf/2210.08493) | Yankıyı yer imzası olarak kullanıp aynı yere dönüldüğünü anlıyor |
| [BatDeck](https://arxiv.org/html/2412.10048v1) | Mini drone’da zemine bakan iki ultrasonik sensörle hız ölçüyor; ortalama karesel hata 0,019 olarak bildirilmiş |

Telefon için hazır bir açık kaynak kod bulunamadı.

### Akademik sınav

**Karar:** Fizik fikri öldürmüyor, ama “yeni bir sensör” iddiası bu haliyle hakemden geçmez. Savunulabilir iddia daha dar: değiştirilmemiş bir telefonda, her yön için kalibre edilmiş belirsizlik veren ve güvenemediği anda susan bir ses hız ölçeri.

| İtiraz | Neden ciddi | Çözüm | Durum |
| --- | --- | --- | --- |
| Bu zaten yapılmış | BatTracker kendi yankılarıyla ivmeölçer kaymasını düzeltiyor. [iIPT](https://www.mdpi.com/1424-8220/19/11/2458) bunu yanından geçen başka bir telefonun tonuyla yapıyor. Belirsiz yönleri tanıma lidar ve radarda biliniyor | İddiayı yön başına güven ve susma üzerine kurmak | Bunu telefonda yapan çalışma bulunamadı; arama sınırlıydı |
| Öğrenen ivmeölçer yöntemleri zaten iyi | [RoNIN](https://ar5iv.arxiv.org/html/1905.12853) bir dakikada yaklaşık 3,6-4,4 birim hata yapıyor (tabloda birim yazılmamış, metre varsayıldı). Normal yürüyüşte sonarın katkısı az olabilir | Bu yöntemlerin zorlandığı hareketleri hedeflemek: tekerlekli sandalye, market arabası, yan yan yürüme | Denenmedi. En güçlü itiraz bu |
| Yürüme hızı belirsizleşiyor | 40 ms aralıklı darbelerde faz yalnızca ±0,11 m/s içinde tek anlamlı. Yürüme 1,4 m/s | Önce mesafe değişiminden kaba hız, sonra fazdan ince hız | Simülasyonda çalıştı |
| Yankının yönü bilinmiyor | Bir iki mikrofon hangi yankının hangi duvardan geldiğini doğrudan söylemez | Odanın dik açılı olduğunu varsaymak, jiroskopla izlemek, ham mikrofon kanallarını kullanmak | Çözülmedi; asıl araştırma sorusu |
| Menzil kısa | BatTracker 3 metreden sonra yankıları sık kaçırıyor | Sürekli değil, fırsat buldukça düzeltme yapmak | Tasarım kararı |
| Araba, asansör, kutu | Sonar “duruyorum” der, konum hatası büyür | Hızlanma anında ivmeölçerle çelişkiyi yakalamak | Sabit hızda ilkesel olarak yakalanamaz |
| Ses gerçekten duyulmaz mı | [30 cihazlık bir testte](https://people.cs.umass.edu/~dli/papers/MobiCom22_Experience.pdf) bazı telefonlar duyulur ses sızdırmış | Düşük ses seviyesi, tek ton yerine chirp | Telefon başına ölçülmeli |

### Simülasyon sonuçları

Sensör hataları varsayım, gerçek telefon verisi yok. Amaç fikrin nerede kırıldığını görmekti.

**60 saniyelik, 74 metrelik yürüyüşte ortanca konum hatası:**

| Durum | Hata |
| --- | --- |
| Yalnızca ivmeölçer | 99 m |
| İvmeölçer ve iki eksende sonar | 0,14 m (yön ve yankı eşleştirmesi kusursuz sayıldığı için fazla iyimser) |
| Tek duvar | 60 m |
| Taşınan kutu, sonara körü körüne güven | 69 m |
| Taşınan kutu, basit aykırı değer filtresi | 382 m |

Son satır önemli: basit filtre durumu kötüleştirdi. Önce yanlış “duruyorum” bilgisine inanıp ivmeölçerin hatasını yanlış öğrendi, sonra bütün ölçümleri reddetti.

**Hız belirsizliği, 5 x 4 metrelik sanal odada:**

- Yalnız faz: ivmeölçerin ön tahmini 0,1 m/s yanılınca ölçümlerin yaklaşık %60’ı yanlış çıktı.
- Eşit olmayan darbe aralığı (40/45 ms): bu haliyle işe yaramadı, %56-98 yanlış.
- Mesafe eğimi ve faz birlikte: ortanca hata 0,01 m/s’nin altında, yanlış oranı %4-10. Sabit hız ve doğru başlatılmış yankı takibi varsayıldı.

**Taşınan ortamı yakalama:** Son iki saniyedeki hız değişimini ivmeölçerle karşılaştıran test, ivmelenen otobüsü ilk 10 saniyenin %96’sında yakaladı. Sabit hıza geçince oran %1’e, yani yanlış alarm düzeyine indi. Bu yüzden sistem kararı aklında tutmalı: araç modu bir kez açılınca, durma anı görülmeden kapanmamalı.

### Çok cihaz yan yana

- **Girişim:** [MilliSonic](https://arxiv.org/pdf/1901.06601) beş telefona kadar aynı anda çalıştı; doğruluk dörtte korundu, beşte hafif düştü. Alıcısı telefon değil, dört mikrofonlu bir diziydi. Birden çok telefonun aynı anda kendi yankısını dinlediği bir makale bulunamadı.
- **Fırsat:** Telefonlar arası mesafe çözülmüş sayılır; [BAIR](https://zaoanhh.github.io/assets/pdf/BAIR.pdf) 10 metreye kadar 11 cm hata bildiriyor.
- **Sınır:** Telefonlar yalnızca birbirine göre konumu ölçer. Hepsi aynı otobüsteyse ortak hareket yine görünmez.
- **Saat farkı:** Tek yönlü Doppler’de 50 ppm saat hatası yaklaşık 1,7 cm/s sahte hız üretir. İki yönlü ölçüm bunu giderir.
- **Önerilen tasarım:** Sıra Bluetooth ile verilir, her an tek telefon çalar, hepsi dinler. Aynı chirp çalana yankı, diğerlerine mesafe ölçümü olur. 100 ms’lik sıralarla 10 telefonda saniyede bir ölçüm düşer.

### Makale olması için gerekenler

1. **Geç-kal testi:** telefonu ray üzerinde duvara doğru, sonra duvara paralel hareket ettirin. Paralel hız çıkmıyorsa “DVL karşılığı” iddiasından vazgeçin, “fırsat buldukça düzelten yardımcı” olarak sunun.
2. En az 3-5 telefon modeli; elde ve cepte; oda, koridor, açık salon, asansör, araç.
3. Karşılaştırma: yalnız ivmeölçer, adım sayma, RoNIN ve yeniden yazılmış BatTracker. Yalnızca çift integralle karşılaştırmak yetmez.
4. Asıl ölçüt: verilen güven değeri gerçek hatayla uyuşuyor mu ve kaç kez yanlış “duruyorum” dedi?

Ticari kullanım düşünülürse bu alanda patentler de var; durumları incelenmedi.

### İlk deney

1. Telefonu masada sabit tutun; kaymanın sıfır çıktığını doğrulayın.
2. Cetvel boyunca duvara doğru bilinen hızla itin; ölçülen hızı karşılaştırın.
3. Aynı hareketi duvara paralel yapın; kaymanın kaybolduğunu görün.
4. Telefonu bir kutuya sabitleyip kutuyu taşıyın; sahte “duruyorum” sonucunu yakalayın.

## Fikir: sensörleri birleştirmek

Kazanç sensör sayısından değil, farklı şekilde yanılan sensörlerden gelir. Benzer çalışmalar henüz araştırılmadı.

| Fikir | Birleşen sensörler | Neden işe yarar | Sınır |
| --- | --- | --- | --- |
| Gürültüye dayanıklı dokunmatik masa | Mikrofon, ivmeölçer | Korna havadan gelir ve masayı pek sallamaz; vuruş ikisinde birden görünür | İki sensörün saati eşleşmeli |
| Montaj yakalayıcı | Ses, görüntü | Şebeke izi sese uğultuyla, videoya lamba titremesiyle girer; uyuşmazlık sonradan eklenen sesi ele verebilir | Lamba titremiyorsa veya uğultu yoksa çalışmaz |
| Motor doktoru | Ses, titreşim, şebeke frekansı | Asenkron motor yük arttıkça şebekenin daha gerisinde döner | İnverterli motorda geçmez |
| İç mekân konumu | Sesle hız, ivmeölçer, barometre | Çelişki, araçta veya asansörde olunduğunu gösterir | Sabit hızda çelişki oluşmaz |
| Gerginlik ölçer | Ses, kameradan nabız, kişinin sakin hali | İki işaret birlikte yükselirse güven artar | Heyecanla gerginliği ayıramaz |
| Hareketliyken nabız | Kamera, ivmeölçer | Bilinen sallantı görüntüden çıkarılır | Işık değişimini düzeltmez |

### Projeleri konuşurken çıkan küçük fikirler

Hiçbiri denenmedi; benzerleri araştırılmadı.

| Çıktığı proje | Fikir | Not |
| --- | --- | --- |
| CREDO | Sıcak pikselleri canlı öğrenip ayıklamak | Gerçek parçacık izini sahte parlamadan ayırmayı kolaylaştırır |
| Eulerian Video Magnification, rPPG | Lamba titremesini öğrenip görüntüden çıkarmak | Türkiye’de önce basit ayar: 50 Hz titreme önleme, 25 veya 50 kare/s, 10 ms’nin katı pozlama |
| ENF analizi | Priz trafosu ve ses kartıyla kendi şebeke frekansı kaydedicisini kurmak | Şebeke gerilimi tehlikeli; yalnızca hazır, yalıtımlı düşük gerilim adaptörü kullanın |
| ENF analizi | Farklı şehirlerdeki kaydedicilerle şebeke olayının yerini bulmak | FNET’in yaptığı iş; mikrofon dizisiyle yön bulmanın şebekedeki karşılığı. GPS saati gerekir |
| Klavye sesi | Yeni klavyeye kullanıldıkça uyum sağlamak ve dil bilgisiyle tahmini düzeltmek | Yalnızca kendi klavyenizde deneyin |
| Gyrophone | Jiroskop ve ivmeölçeri farklı anlarda örnekleyip daha yüksek hıza yaklaşmak | İki sensör titreşime aynı tepkiyi vermez; önce kalibrasyon gerekir |
| WebGazer | Etiketi kullanıcıdan istemeden davranıştan toplamak | Tıklanan yer, bakılan yer sayılıyor; canlı öğrenmenin başka fikirlere taşınabilecek kısmı |
| The Sound of Water | Yapay zekâ olmadan, yalnızca perde formülüyle bardağın dolmasına kalan süreyi söylemek | Denenmedi. Düz silindir bardakta kolay; daralan bardakta ve gürültüde model gerekir. Görme engelliler için “dolmak üzere” uyarısı olabilir, ama kaynar suda tek başına güvenilmemeli |
| BirdNET | Modelin çıkardığı ses özetini (embedding) kullanıp birkaç örnekle ev ve makine seslerini öğretmek | Denenmedi. Canlı öğrenmeye hazır bir temel olabilir; model kuş sesine göre eğitildiği için önce genel bir ses modeliyle karşılaştırılmalı. Model lisansı ticari kullanıma izin vermiyor |
| BirdNET | Mikrofon dizisiyle kuşun hem türünü hem yönünü bulmak | Yakın çalışma var: [yönlü dinleme (beamforming) BirdNET güven puanını yükseltmiş](https://dael.euracoustics.org/confs/fa2025/data/articles/000339.pdf) |
| UbiTap | Vuruş sesinin yayılmasından yüzeyin kendisini tanımak: kalınlık, arkası boş fayans, çatlak | Denenmedi; benzer çalışma aranmadı. Vuruş yeri biliniyorsa aynı fizik tersten kullanılır. Sağlam bir bölgeyle karşılaştırma gerekir |

## Fikir: filmin sinemada kamerayla çekildiğini anlamak

Bir film dosyasına bakıp perdeden kaydedilip kaydedilmediğini bulmak. Etiketler: #evde #laptop #görüntü #ses #güvenlik

Fikrin temeli daha önce çalışılmış. Yeni olabilecek kısım, aşağıdaki izleri tek bir kararda birleştirmek ve her izin ne kadar güvenilir olduğunu söylemek; bunu yapan bir çalışma aranmadı.

| İz | Neden oluşur | Durum |
| --- | --- | --- |
| Tek kameranın gürültü izi | Gerçek filmde sahneler farklı kameralarla çekilebilir. Perdeden kayıtta bütün sahnelerde aynı sensörün izi vardır | [Yayımlanmış, 400 kayıtla denenmiş](https://doi.org/10.1186/s13640-015-0096-z) |
| Geometri bozukluğu | Kamera perdeye yandan bakar; görüntünün iç geometrisi normal bir kamerayla uyuşmaz | [Yayımlanmış](https://farid.berkeley.edu/downloads/publications/ih08.pdf) |
| Parlaklık dalgası | Projektörün yenilenmesiyle kameranın kare hızı uyuşmaz; araba tekerleğinin ters dönmesi gibi yavaş bir dalga çıkar | Öneri, denenmedi |
| Salonun sesi | Yankı, öksürük, gülme ve şebeke uğultusu orijinal ses kanalında bulunmaz | Öneri, denenmedi |
| Salon filigranı | Dijital sinema standardı görüntü ve sese gizli işaret konmasını istiyor; [en az 35 bit, bunun 16 biti zaman damgası](https://uweb.engr.arizona.edu/~bilgin/publications/ISCAS2006.pdf) | Kullanımda; okumak için yetkili çözücü gerekir |

**Koltuğu bulmak:** Osaka Üniversitesi, hoparlörlere ayrı filigranlar koyup varış farklarından kayıt yerini [ortalama 0,44 m hatayla](https://search.isc.ac/inventory/49/1154195.htm) buldu. Mikrofon dizisiyle yön bulmanın tersi: orada çok mikrofon ve tek kaynak, burada tek mikrofon ve çok hoparlör var.

**Zayıf noktalar:** Sıkıştırma sensör izini siler. Bazı filmler bilerek titrek veya elde çekilmiş görünür. Ses başka bir kaynaktan alınıp eklenmiş olabilir; bu durumda ses ile görüntünün uyuşmaması da bir izdir. Görüntü izinin yakın akrabası olan ekrandan çekim için [açık kod ve veri](https://github.com/tju-chengyijia/VD_raw) var, ama amacı tespit değil, deseni temizlemek.

**İlk deney:** Kendi çektiğiniz bir videoyu televizyonda veya projektörde oynatıp telefonla yeniden kaydedin. İki dosyada kare parlaklığı dalgasını ve ses yankısını karşılaştırın. Sinemada kayıt yapmak gerekmez; birçok ülkede yasaktır.

## Fikir: sesle mesajlaşmak

Telefonların internet, Bluetooth ve eşleştirme olmadan, hoparlör ve mikrofonla birbirine yazı göndermesi. Etiketler: #telefon #laptop #ses #kod #makale

Temeli hazır: açık kodu da makaleleri de var. Yeni olabilecek kısım, bu belgedeki diğer fikirlerle birleştirmek.

| Çalışma | Ne yapıyor | Hız ve mesafe |
| --- | --- | --- |
| [ggwave](https://github.com/ggerganov/ggwave) | Açık kodlu kütüphane; duyulan ve ultrasona yakın sesle, hata düzeltmeli | Saniyede 8-16 bayt; yaklaşık 1 m |
| [AquaApp](https://underwatermessaging.cs.washington.edu/) | Telefonla su altında mesajlaşma, kodu açık | 30 m’de saniyede 100 bit-1,8 kbit; 100 m’de 10-20 bit |
| [BatComm](https://doi.org/10.1145/3384419.3430773) | Mikrofonun doğrusal olmayan tepkisini kullanan, duyulmayan iletişim | 10 cm’de 47 kbit/s üzeri |
| [Uzun menzilli chirp](https://personalpages.surrey.ac.uk/w.wang/papers/Shi%20et%20al_PhysicalCommunication_2023.pdf) | Android telefonda, kapalı alanda, duyulmayan sesle | En az 85 m; hızı özetten okunamadı |

**Ana kural:** Mesafe arttıkça hız düşer. Bu yüzden ses, dosya için değil kısa mesaj, anahtar ve konum için uygundur.

### Birleşimler (öneri, denenmedi)

- **Gürültüye saklanan mesaj:** Bit dizisi, ortam gürültüsünün altında kalan uzun bir koda yayılır. Alıcı kodu bildiği için matched filter ile bulur. Bedeli çok düşük hızdır.
- **Yalnızca bir noktada okunan mesaj:** Time reversal ile ses odanın tek bir noktasında toplanır. Birkaç hoparlör ve odanın ölçülmesi gerekir; oda değişince bozulur.
- **Elden ele mesaj:** Her telefon duyduğunu bir kez tekrarlar. Afet anında şebeke yokken işe yarayabilir. Çakışma ve sonsuz tekrar önlenmelidir.
- **Mesaj gönderirken ölçmek:** Aynı chirp hem veri taşır hem mesafe ve hız ölçer; sesle hız sensörüyle aynı sinyali paylaşır.

### Zayıf noktalar

- Telefon hoparlörleri 18 kHz üstünde zayıftır ve modele göre değişir.
- Yankı bitleri birbirine karıştırır; yürürken Doppler frekansı kaydırır.
- Telefonun gürültü engelleme ve yankı silme işlemleri sinyali silebilir; ham mikrofon kanalı gerekir.
- Çocuklar ve evcil hayvanlar 18-20 kHz’i duyabilir; ses düzeyi düşük tutulmalıdır.
- Menzildeki herkes duyar. Şifreleme ve tekrar saldırısına karşı sayaç gerekir.

**Uyarı:** Kullanıcının haberi olmadan arka planda sinyal dinlemek mağaza kuralları ve gizlilik yasaları açısından sorun olabilir. Açık izinle ve görünür biçimde kullanın.

**İlk deney:** İki telefonda ggwave ile aynı 20 baytlık mesajı 0,5, 1, 3 ve 5 metrede, sessiz ve gürültülü ortamda yirmişer kez gönderin. Kaç mesajın hatasız ulaştığını yazın.

## Uç fikirler: ileri fizik ve bilim kurgu

Gerçeğe yakın olandan bilim kurguya doğru sıralı. Sayılar kaba hesap; telefonda hiçbir şey denenmedi.

| Fikir | Arkasındaki bilim | Gerçeklik |
| --- | --- | --- |
| **Gürültüyle görmek:** hiç ses çıkarmadan, yalnızca şehir gürültüsünden duvarları ve köşe arkasını bulmak | Gürültü ilişkilendirmesi, Green fonksiyonu | [Laboratuvarda yapıldı](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10043274/): köşe arkasındaki insan, denetlenmeyen gürültü kaynaklarıyla takip edildi. Çok sayıda mikrofonla |
| **Denklem yazan kamera:** izlediği sarkacın veya yayın hareket denklemini kendisi bulması | Seyrek denklem keşfi (SINDy), Takens teoremi | [Sarkaç videosunda gösterildi](https://arxiv.org/html/2501.13329v1). Gündelik, karmaşık sahnelerde açık problem |
| **Odanın dijital ikizi:** bir el çırpmasından odanın 3 boyutlu modelini kurmak | Türevlenebilir dalga simülasyonu, ters problem; depremde yer altını görüntülemenin aynısı | Kaba şekil mümkün görünüyor. Tek mikrofonla birden çok oda aynı sesi verebilir |
| **Sesten baloncuk:** stadyumdaki telefonların sesi tek koltukta toplaması | Time reversal, faz dizisi | 1 kHz’de odak yaklaşık 17 cm. Telefonların mikrosaniyeler düzeyinde eşlenmesi gerekir |
| **Gezegen boyu kulak:** telefon barometreleriyle atmosferin tomografisi | Dalga tomografisi | [Telefonlar 2022 Tonga patlamasını](https://www.soest.hawaii.edu/soestwp/announce/news/tonga-blast-recorded-by-smartphones/) binlerce km öteden kaydetti. Tomografi kısmı fikir |
| **Duvarlar konuşsa:** az önce söylenen sözü odadaki yankıdan geri çıkarmak | Time reversal, bilgi kaybı | Sıradan odada ses 0,25-0,5 saniyede gürültüye gömülür. Dünkü konuşma fiziksel olarak geri gelmez |
| **Depremi ışık hızında duymak:** sarsıntıdan önce gelen kütleçekim değişimini telefonlarla yakalamak | [Elasto-gravite sinyalleri](https://www.ipgp.fr/~vallee/PUBLICATIONS/2017_Vallee_et_al_PromptElastoGravity_Science_AcceptedVersion_and_Suppmat.pdf); 2011 Tohoku depreminde hassas aletlerle görüldü | Kaba hesapla en iyi durumda 10 milyar hareketsiz telefon gerekir. Bilim kurgu |

### Gürültüyle görme simülasyonu

İki mikrofon arası 10 m, duvara uzaklık 6 m. Kaynaklar rastgele gürültü; sistem kaynakların ne çaldığını bilmiyor. Duvar yankısının beklenen gecikmesi 45,54 ms.

| Durum | Bulunan yankı | Arka plana göre güç |
| --- | --- | --- |
| Her yönden gürültü, 10 s | 43,42 ms | 3 kat, güvenilmez |
| Her yönden gürültü, 60 s | 45,55 ms | 6 kat |
| Her yönden gürültü, 300 s | 45,52 ms | 15 kat |
| Tek yönden gürültü (tek yol), 300 s | 46,94 ms | Arka plandan ayrılmadı |

Tek rastgele deneme, tek duvar, kusursuz eşlenmiş mikrofonlar. Sonuç: yeterince uzun dinlemek ve gürültünün birçok yönden gelmesi şart.

## Ham mikrofon kanallarına erişmek

Yön bulmak için mikrofonların ayrı kanallar olarak gelmesi gerekir. Linux en açık yol; Windows sürücüye, Android üreticiye bağlı.

| Sistem | Yol | Sınır |
| --- | --- | --- |
| Linux | ALSA donanım cihazını doğrudan açmak. SOF kullanan laptoplarda [önerilen test](https://thesofproject.github.io/latest/getting_started/intel_debug/suggestions.html): `arecord -Dhw:0,6 -c4 -r48000 -fS32_LE -d 10 test.wav`. Cihaz numarası için önce `arecord -l` | PipeWire cihazı tutuyorsa önce bırakması gerekir. Bazı kanallar boş veya işlenmiş olabilir |
| Windows | WASAPI’de [RAW akış seçeneği](https://learn.microsoft.com/windows/win32/api/audioclient/ne-audioclient-audclnt_streamoptions) | Sürücü ve donanımdaki sürekli açık işlemler atlanamaz; sürücü kanalları birleştirmiş olabilir |
| Android | [UNPROCESSED](https://developer.android.com/reference/android/media/MediaRecorder.AudioSource) ses kaynağı. İkiden fazla kanal için [kanal indeks maskesi](https://source.android.com/docs/automotive/audio/microphone-input) | Destek yoksa sessizce DEFAULT kaynağa döner. Önce [PROPERTY\_SUPPORT\_AUDIO\_SOURCE\_UNPROCESSED](https://android.googlesource.com/platform/compatibility/cdd/+/refs/tags/android-9.0.0_r9/5_multimedia/5_11_unprocessed-audio.md) sorgulanmalı |

**Kabul testi:** Her mikrofonun yanına ayrı ayrı hafifçe vurun. Kanalların seviyesi ve varış zamanı değişiyorsa kanallar gerçekten ayrıdır. Kanallar birbirinin aynısıysa yön bulunamaz.

## Sıradaki deney için öneri

Telefonla dokunmatik masa: her noktaya birkaç kez vurup sesi kaydedin, yeni vuruşu bu kayıtlarla karşılaştırın. Yeni donanım gerektirmez, başarısı sayıyla ölçülür ve gürültü yöntemini denemek için de uygundur.

Aşamalar:

1. Tek mikrofon, sessiz oda: vuruş yerini tanıma başarısını ölçün.
2. Aynı kayıtlara şehir gürültüsü ekleyin, başarının ne kadar düştüğüne bakın.
3. Canlı gürültü öğrenmeyi açın, 2. aşamayla karşılaştırın. Kornanın tekrarlandıkça daha iyi bastırılıp bastırılmadığını ayrıca ölçün.
4. Ham kanallara erişilebiliyorsa yön bilgisini ekleyin ve katkısını ayrı ölçün.

Dinleme türündeki projeleri yalnızca kendi cihazınızda ve kendi sesinizle deneyin.
