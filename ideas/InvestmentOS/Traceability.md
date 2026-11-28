# InvestmentOS — Vizyon izlenebilirlik matrisi

> **Sürüm:** 0.1 · **Tarih:** 29 Kasım 2026
> **Amaç:** [Vizyon](Vision.md)'daki her bölüm, hedef ve ilkenin tasarım belgelerinde nerede karşılandığını göstermek. Yeni bir vizyon maddesi eklendiğinde bu tabloya da satır eklenir; karşılığı olmayan madde "Açık" durumuyla görünür kalır.

Durumlar: **Tasarlandı** — uygulama tasarımı ve kabul kriteri var. **Kısmi** — tasarım var, belirtilen sınır nedeniyle eksik kalan kısım açıkça yazılı. **Ertelendi** — bilinçli olarak sonraki aşamaya bırakıldı, gerekçesi yazılı.

## 1. Bölümler

| Vizyon | Konu | Karşılık | Aşama | Durum |
| --- | --- | --- | --- | --- |
| §1 | Çıkış noktası, problemler | Core §1 (P1–P4) | — | Tasarlandı |
| §2 | Hedefler ve sınırlar | Bu belge §2 | — | Tasarlandı |
| §3 | Tasarım ilkeleri | Bu belge §3 | — | Tasarlandı |
| §4 | Kavramsal mimari | Core §3, §12; bu belge §4 | — | Tasarlandı |
| §5 | Küresel araştırma evreni (birimler) | Research §5 (departman çerçevesi ve aşama eşlemesi) | 3, 5 | Tasarlandı |
| §6 | Veri istihbaratı, provenance, kalite, lisans | DataLayer §1–§10 | 0–1 | Tasarlandı |
| §6 | Temporal Knowledge Graph / World State | Research §3 | 2, 5 | Tasarlandı |
| §6 | Alternatif veri | Research §14 | 5 | Tasarlandı |
| §7 | Backcasting, nowcasting, forecasting, foresight | Research §6 | 3 | Tasarlandı |
| §7 | Öncü göstergeler | Research §6.2 | 3 | Tasarlandı |
| §7 | Nedensellik yöntemleri | Research §7 | 3, 5 | Tasarlandı |
| §7 | Tarihsel benzerlik | Research §6.5 | 3 | Tasarlandı |
| §7 | Rejim, kırılma, contagion, reflexivity, bottleneck vb. | Research §6, §9; Quant §2 (rejim yöntemleri) | 3, 5 | Tasarlandı |
| §8 | Davranış profilleri, tepki fonksiyonu, market-moving konuşmalar | Research §12 | 5 | Tasarlandı |
| §9 | Global Liquidity & Capital Flow | Research §8 | 5 | Tasarlandı |
| §10 | Beklentiler ve fiyatlama | Research §9 | 5 | Tasarlandı |
| §10 | Piyasa davranışı ve teknik analiz | Research §10; Quant §4 | 3 | Kısmi: mikro yapı ve order flow verisi ücretsiz kaynaklarda sınırlı; kapsam beyanında gösterilir |
| §10 | Sosyal ve kolektif istihbarat | Research §11 | 5 | Tasarlandı |
| §11 | Olay takvimi ve zaman pencereleri | Research §13; Core §3.3 | 3 | Tasarlandı |
| §11 | Senaryo motoru, Bayesci güncelleme, puanlama | Research §6.3–§6.4 | 3 | Tasarlandı |
| §12 | Reactive / proactive / exploratory modlar | Research §4 | 2, 3, 5 | Tasarlandı |
| §12 | Recursive Research Engine, VoI, research debt, negative knowledge | Research §4 | 2–3 | Tasarlandı |
| §12 | Research Exchange nesneleri | Research §2 | 2 | Tasarlandı |
| §12 | Orchestrator, sentez, iç tahmin piyasası, Red Team, Risk Manager | AI §2, §14; Vizyon §12 (iç tahmin piyasası); Core §3 (kural motoru) | 2, 5 | Tasarlandı |
| §13 | Quant Lab yöntemleri | Quant §2 | 2–3 | Tasarlandı |
| §13 | Strateji yeniden üretimi ve keşfi | Quant §3 | 3 | Tasarlandı |
| §13 | Backtest türleri | Quant §4 | 2–3 | Tasarlandı |
| §13 | Point-in-time replay ve önyargı kontrolleri | Quant §4.3, §5; DataLayer §4 | 3 | Kısmi: replay derinliği arşiv başlangıcıyla sınırlı; LLM sızıntısı tamamen çözülemez (yazılı) |
| §13 | Başarısız deneylerin saklanması, paper/forward test | Quant §6, §7 | 3 | Tasarlandı |
| §14 | Portföy karar motoru | Quant §8; Core §4 | 3 | Tasarlandı |
| §14 | Model portföyler | Quant §9 | 3 | Tasarlandı |
| §14 | Dış benchmark ve rekabet | Quant §10; Core §5 | 3 | Tasarlandı |
| §15 | Global Economic Digital Twin | Core §10 (paralel Ar-Ge satırı) | Paralel | Ertelendi: Vizyon gereği ana sistemin önkoşulu değil; ayrı tasarım belgesi ana sistem Aşama 3'e ulaşınca |
| §15 | Oyun yan fikri | [economy_sim_game.md](../game/economy_sim_game.md) | — | Kapsam dışı (ayrı fikir) |
| §16 | Model mimarisi, router, kritik araştırmada bağımsız denetim | AI §2, §3, §14, §17 | 2 | Tasarlandı |
| §16 | Research Tool Evolution Engine | Research §15.3 | 6 | Tasarlandı |
| §17 | Decision lineage, değiştirilemez kayıt | Core §3.5; AI §5; AI §13 `explain` | 0–3 | Tasarlandı |
| §17 | Meta Agent, post-mortem, ölçüm tablosu | Research §15.1–§15.2; Core §5 | 3, 6 | Tasarlandı |
| §17 | Kontrollü RSI | Research §15.4; DataLayer §5; AI §6 | 1–6 | Tasarlandı |
| §18 | Kısa varsayılan çıktı, derinleşebilen ayrıntı | Edge §3; AI §4 | 2 | Tasarlandı |
| §18 | Yaşayan tez, olay bazlı güncelleme, önceki rapordan fark | Core §3.6; Research §2 (`Report`) | 2–3 | Tasarlandı |
| §18 | Brifing, bildirim, gerçek/sanal portföy, tahmin günlüğü | Edge §3, §8; Core §3.5 | 2–3 | Tasarlandı |
| §18 | Dışa aktarma (Markdown/HTML/PDF) | Edge §3.2 | 2 | Tasarlandı |
| §18 | Sesli istek ve dinlenebilir raporlar | Edge §8 | 4+ | Ertelendi: çekirdek kabiliyetlerden sonra |
| §19 | İstemciler, deployment, güvenlik, observability | Edge; Core §11 | 0–3 | Tasarlandı |
| §19 | Mevcut projeleri yeniden kullanma tercihi | Core §10 (Aşama 0 açık kaynak değerlendirmesi); Quant §2 | 0 | Tasarlandı |
| §20 | Free First maliyet politikası | DataLayer §1, §2.2 (`cost`, ücretli kaynak kuralı); AI §8 | 0+ | Tasarlandı |
| §21 | Başlangıç kaynakları ve projeler | DataLayer §2.2; Quant §2; Core §10 Aşama 0 | 0–1 | Tasarlandı |
| §22 | OEIN ve AI Holding ile ilişki | Core §12 (`econ-data-core`, `agent-runtime`); DataLayer §10 | — | Tasarlandı |
| §23 | Aşamalı geliştirme | Core §10 | — | Tasarlandı |
| §24 | Açık araştırma problemleri | Vizyon §24 tablosu (her biri için ilk yaklaşım) | — | Araştırma problemi olarak açık; ilk yaklaşımlar tanımlı |
| §25 | Nihai vizyon | Bu matrisin tamamı | — | — |

## 2. Hedefler (Vizyon §2)

| Hedef | Mekanizma |
| --- | --- |
| Alt başlık tanımlamadan derin araştırma; bilinmeyen soruları keşif | Research §4 (Recursive Research Engine, exploratory mod, coverage audit) |
| İleriye bakış | Research §6 |
| Nedensellik, aktör davranışı, aktarım, fiyatlanan beklenti | Research §3.3, §7, §9, §12 |
| Kullanıcıyı otomatik onaylamama | Research §15.1; Core §3.6 (kullanıcı tezi de test edilir); AI §4 (karşıt kanıt zorunlu) |
| Stratejileri keşif, yeniden üretim, değerlendirme | Quant §3–§7 |
| Sistematik, duygudan arındırılmış kararlar; geriye izlenebilirlik | Core §3–§5; Quant §8 |
| Ücretsiz ve hukuka uygun kaynaklar; ücretli yalnızca gerekçeyle | DataLayer §1, §2.2 |
| Yeni veri, model, yöntem ve uzmanlık ekleme | DataLayer §2.2, §5; Research §5, §15; AI §6 |
| Telefon dahil farklı istemciler | Edge |
| Broker veya danışmanlık platformu olmama; emir yürütme ayrı katman | Core §1.1; AI §1; Quant ADR-Q-004 |

## 3. Tasarım ilkeleri (Vizyon §3)

| İlke | Mekanizma |
| --- | --- |
| Research / Evidence First | Research §2; AI §4 (sayı provenance, atıf) |
| Forward-Looking | Research §6 |
| Causal / Temporal / Probabilistic | Research §3, §6, §7; DataLayer §4 |
| Multidisciplinary | Research §5, §14 |
| Intellectual Independence | Research §15.1; AI ADR-AI-004 |
| Open Source / OSINT / Free First | DataLayer §1–§2; Core §10 Aşama 0 |
| Source / Model / Technology Agnostic | DataLayer §3 (adaptör sözleşmesi); AI §3 (router, en az iki sağlayıcı); Core §12 |
| Local / Self-Hosted Friendly | Core §11; Edge §5 |
| API / MCP / CLI First | Edge; AI §13 |
| Reproducibility / Traceability | DataLayer §3–§4; Core §3.5; AI §5; Quant §6 |
| Adaptive / Resource Efficient | Core §11.1, §11.3; Research §4 (VoI); AI §3, §8 |
| Controlled Self-Evolution | Research §15.4; DataLayer §5; AI §6 |
| Robust Decisions | Research §6.4; Quant §8 |
| Mobile Accessible | Edge §1, §3 (PWA) |

## 4. Kavramsal mimari (Vizyon §4) bileşenleri

| Vizyon bileşeni | Tasarım karşılığı |
| --- | --- |
| Telefon / Web / Desktop / ChatGPT / Claude / CLI | Edge §1 |
| Secure API / MCP / SDK | Edge §2, §6; AI §13 |
| Autonomous Research Orchestrator | AI §2; Research §4 |
| Independent Research Departments | Research §5 |
| Research Exchange / Shared Evidence | Research §2 |
| Temporal World Model | Research §3; DataLayer §4 |
| Financial & Alternative Data Platform | DataLayer; Research §14 |
| Open Data / OSINT / Optional Paid Sources | DataLayer §2.2 |
| Quant & Strategy Laboratory | Quant §2–§7 |
| Global Economic Digital Twin - R&D | Ertelendi (§1 tablosu) |
| Investment Synthesis & Decision Engine | Core §3.4; Quant §8 |
| Portfolio Policy / Risk / Independent Audit | Core §4; Quant §8; Research §15.1 |
| Reports / Recommendations / Model Portfolios | Core §3.4; Quant §9; Edge §3 |
| Decision Ledger / Outcomes | Core §3.5 |
| Meta Intelligence / Controlled RSI | Research §15 |
