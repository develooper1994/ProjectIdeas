# Teknik kabul · Temel altyapı ve veri katmanı

[Tasarım rehberi](../TASARIM.md) · [Karar defteri](09-design-closure-ledger.md) · [Test sonuçları](../research/evidence/joint-review/design-results.json) · [Derleme ve çalıştırma](../research/evidence/joint-review/results.json)

**13 Aralık 2026 · P0-D APPROVE · P1-D APPROVE.** Kararlar bu sırayla verildi. Kapsam, çevrimdışı InvestmentOS 0.1.0 tasarımı ve Linux x86_64 doğrulama profili. Veri toplama, P1 kapsamında kabul edildi. Üretim, canlı veri ve uygulama geliştirme izinleri kapalı.

## Yetki ve incelenen sürüm

Yazar ve inceleyen aynı kimliktir (`Codex`, mod `owner_delegated`). Proje sahibi bu oturumda “düzeltip nihayete erdir. "Nihai teknik kabul" sen yapacaksın” talimatını verdi. Bu talimatı [ADR-REV-002](16-owner-delegated-design-acceptance.md) kapsamında tasarım kabulü için doğrudan doğruladım. Bağımsız inceleme iddiası yok. Düzeltmelerden sonra [0bbe59e1d7d72849564cb93dedb155611a62f9c9](https://github.com/develooper1994/ProjectIdeas/tree/0bbe59e1d7d72849564cb93dedb155611a62f9c9/ideas/InvestmentOS) sürümünü temiz Git arşivinden ayrı bir turda sınadım. Aşağıdaki SHA-256 değerleri karar öncesi sürüme aittir.

| Girdi | SHA-256 |
|---|---|
| Kartlar | `be95104b94d3c8c500a761eae1c4924a1cdf1c58bfce0ee64dbee01430988f98` |
| İş paketleri ve sözleşme başvuruları | `feb5e7b009dceb34a0fa55cd162057728bdffbfa12c44b212d050e39e626fcc4` |
| Ortak pilot kilidi | `ded51310fcb3a81393507fceb9a12df216ea8b0a48b367ce2607e41d87561a20` |
| CycloneDX | `17add0ab3f156f1801452570565cbdc417c81313845e5bbda543c8d7eded6112` |
| Çalıştırma sonuçları | `4d93f6770102e4d9f471173ce97e371c0b79b8310566c6bce6f2e68bd067886f` |

## P0-D · APPROVE

[D0-A](../research/32-joint-native-review.md) için NP01–08 sonuçlarını inceledim. Altı çalıştırılabilir dosyanın çıkış kodu sıfır. Ortak bağımlılık çözümünde on Parquet özeti önceki sonuçlarla eşleşti. 258 paket ve beş yerel bileşen doğrulandı. D0-B2 yetki sınırları, D0-C kaynak hakları, [mimari sorumluluklar](14-responsibility-architecture.md) ve [karar dizini](13-P0-P1-decision-index.md) birlikte değerlendirildi. 90 kartta çevrim, sürüm sırası ihlali veya zorunlu karttan koşullu karta bağımlılık bulunmadı. Bir izin eksikse kaynak açılmıyor. Gizli veriler testlerde kullanılmadı.

- COL-R11 ve D0A-M1 için sabit pilotta aynı dolaylı chrono özellikleriyle sonuçlar doğrulandı. Bakım uyarısı sürüyor. Uygulama kilidi için bu istisnayı reddettim. Bakımı süren çözüm ve yeniden doğrulama gerekiyor.
- N3 yüksek riskli gömülü Zstandard bulgusu için yalnızca pilotun kendi ürettiği dosyalar kullanıldı. [Okuma kuralı](../specifications/23-P1-physical-layout-and-snapshots.md) uygulamada düzeltilmiş bileşen veya doğrulanmış devre dışı bırakma gerektiriyor. Sadece dosya özeti yeterli sayılmadı.
- D0A-W1 ve D0A-T1 hedefleri açık. [Platform kararına](17-rust-first-platform-portability.md) göre bu eksikler ilgili hedeflerin yerel desteğini engeller. Dokuz hedefteki sözleşme testleri Windows, macOS, ARM veya 32 bit tam taşıma ve depolama desteği sağlamaz. [Windows derlemesi](../research/34-windows-native-supplement.md) ayrıca NASM kanıtı gerektirir.

## P1-D · APPROVE

P0-D kabulünden sonra D1-A1, D1-B, D1-C1–4, [SR-P1](10-P1-author-self-review.md), D-PLAN-03-P01 ve COL-F01/F02 sorumluluklarını [güvenilirlik sözleşmesine](../specifications/14-P1-data-layer-reliability.md) göre kontrol ettim. Kaynak adaptörü kanonik kayda yazamaz. Yayımlama yetkisi ve tekrar kontrolü depolama işleminde, kalite kararı EconData içinde kalır. 89 girdi, 25 doğrulama betiği, 49 toplama testi, 70 kalite senaryosu ve 48 tarihsel seçim kontrolü geçti. Çıktılar farklı kapsamlar içerir ve toplanmamalıdır.

| Kontrol | Sonuç ve sınır |
|---|---|
| F01 ve F03 | Bilgi zamanı düzeltme seçiminden önce uygulanır. Sekiz örnek altı sırada eşleşti. Kopya köken ek güven sağlamadı. |
| F02 ve F10 | Aynı işlem kimliği ve içerikte eski makbuz döndü. Değişen istek, eskimiş yetki ve ikinci üyede hata reddedildi. İşlem geri alma ve sabit görünüm koruması sınandı. |
| F04 | Ham gözlemi koruyan 2:1 bölünmede 10 × 100 = 20 × 50 = 1000. [P1-01 ve P1-03](11-P0-P1-leaf-briefs.md) için tasarım kabul örneği. Gerçek şirket işlemi akışı çalıştırılmadı. |
| F09 | İzin geri alınınca tekrar ve çıktı engellenir. Yedekten dönüşte yetki yeniden sınanır. Türetilmiş tüm ürünlerde geçersizleştirme uygulama testinde aranır. |
| COL-R9–R17 | [İzin ve eksik alanlar](../research/31-collection-acceptance.md), [kapsam ve SEC](../research/33-collection-readiness-review.md) düzeltildi. [B11](07-release-and-product-roadmap.md) gerçek kaynak ve opsiyon arşivi hedeflerini korur. İki sentetik adaptör operasyonel kapsam sayılmaz. |

Bu tasarım kapsamında açık yüksek veya kritik kusur kalmadı. Gerçek kaynak aktivasyonu için [SEC-A1 ve RIGHTS-1](19-collection-design-closure.md), ürün için hata enjeksiyonu, kapasite ve kurtarma testleri açık. 28 zorunlu iş paketi PLANNED kalır. P2-D–P7-D ve uygulamaya özgü kanıtlar tamamlanmadan kodlama başlamaz. Değişen sözleşme, kilit, güvenlik bildirimi veya başarısız tekrar ilgili kararı yeniden incelemeye açar.
