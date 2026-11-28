# InvestmentOS AI Katmanı

> **Sürüm:** 0.1 · **Tarih:** 29 Kasım 2026
> **Durum:** Tasarım taslağı, doğrulanmamış
> **İlgili:** [Core](Core.md) · [DataLayer](DataLayer.md) · [Edge](Edge.md) · [Research](Research.md) · [Vizyon](Vision.md) §12, §16, §17

## 1. Amaç ve sınır

AI katmanı araştırır, önerir ve açıklar; **karar vermez ve hesap yapmaz.** Sınır Core §6'da tanımlıdır ve bu belgenin tüm kuralları ona tabidir:

| AI yapar | AI yapmaz |
| --- | --- |
| Soru ayrıştırma, araştırma planı, araç seçimi | Sayısal hesap (tüm sayılar araç çıktısından gelir) |
| Kanıt toplama ve sentezi, karşıt hipotez | IPS kontrolü, IPS değişikliğini yürürlüğe koyma |
| Tez ve tez ifadesi önerme (Core §3.6) | Defter kaydını değiştirme veya silme |
| Rapor ve brifing metni | Emir iletme, para hareketi |
| Adaptör kodu üretme (DataLayer §5) | Veri üretme, eksik veriyi tahminle doldurma |

## 2. Bileşenler

```mermaid
flowchart TD
    Q["Kullanıcı sorusu / Tetikleyici / Takvim"] --> O["Orchestrator<br/>plan, bütçe, durdurma"]
    O --> R["Model Router"]
    O --> A["Araştırma ajanları<br/>(Aşama 5: departmanlar)"]
    A --> T["Tool Layer (MCP)<br/>deterministik araçlar"]
    A --> E["Evidence Retrieval<br/>hibrit arama + atıf"]
    T --> S["Bitemporal Store / finmath / thesis-engine"]
    E --> S
    A --> V["Output Validator<br/>şema + sayı provenance + atıf"]
    V -->|geçerli| P["Öneri / Rapor taslağı"]
    V -->|geçersiz| A
    P --> RE["Rule Engine (Core §3)"]
    C["Triage Classifier<br/>yerel küçük model"] --> O
    G["Coding Agent<br/>adaptör onarımı"] --> DL["DataLayer §5"]
```

| Bileşen | Görev | Aşama |
| --- | --- | --- |
| Orchestrator | Görevi alt görevlere ayırır, araç ve ajan çağrılarını yönetir; adım, token ve süre bütçesini uygular; sonsuz döngüyü keser | 2 |
| Tool Layer | Deterministik işlevleri MCP araçları olarak sunar: `query_as_of`, `compute_returns`, `risk_report`, `thesis_eval`, `backtest`, `source_health` | 2 |
| Evidence Retrieval | Kanıt deposu (bildirim, metin, rapor) üzerinde hibrit arama: BM25 + vektör; her sonuç `snapshot_id` taşır | 2 |
| Output Validator | Yapılandırılmış çıktı şeması, sayı provenance kontrolü (§4), atıf kapsaması | 2 |
| Triage Classifier | Yeni haber/bildirimleri önem ve ilgili enstrümana göre sınıflandırır; LLM araştırmasını yalnızca önemli olanlar tetikler | 2 |
| Model Router | Görev sınıfına göre model ve efor seçer (§3) | 2 |
| Coding Agent | Adaptör keşfi ve onarımı; çıktısı DataLayer §5 doğrulamasından geçmeden kullanılmaz | 1 |
| Araştırma ajanları | Vizyondaki departmanlar; iç tahmin piyasasıyla ağırlıklandırılır (Vizyon §12) | 5 |

Ağır bir ajan framework'ü kullanılmaz. Orchestrator ince bir katmandır: LLM sağlayıcı API'leri HTTP üzerinden, araçlar MCP üzerinden çağrılır. Gerekçe: kaynak kullanımı, bağımlılık yüzeyi ve davranış üzerinde tam kontrol.

## 3. Model Router

| Görev sınıfı | Model kademesi | Not |
| --- | --- | --- |
| Triage, sınıflandırma, varlık eşleme | Yerel küçük model veya embedding + kural | Sürekli çalışır; dış API maliyeti yok |
| Özetleme, çıkarım | Orta kademe bulut veya yerel model | |
| Derin araştırma, sentez, karşıt görüş | Üst kademe bulut model | Bütçe kontrollü; yalnızca tetikleyici, takvim veya kullanıcı sorusuyla |
| Kod üretimi (adaptör) | Kodlama için güçlü model | Çıktı testlerle doğrulanır |
| Bağımsız denetim (Red Team) | Üreten modelden **farklı** sağlayıcı veya model | Aynı modelin kendi hatasını onaylamasını önlemek için |

Kurallar:

- Seçim girdileri: görev sınıfı, kalan bütçe, gizlilik sınıfı, gecikme gereksinimi, modelin değerlendirme setindeki geçmiş skoru.
- Sağlayıcı kesintisinde sıradaki modele geçilir; geçiş raporlanır.
- **Gizlilik:** Kişisel portföy, pozisyon büyüklükleri ve kimlik verisi dış modele gönderilmez. Dış modele giden sorgular yalnızca enstrüman ve oran düzeyinde bilgi içerir; ham pozisyon verisi gerekiyorsa görev yerel modele yönlendirilir.

## 4. Çıktı sözleşmesi

Her AI çıktısı serbest metin değil, şemalı bir nesnedir (Core §3.4 öneri nesnesi, tez nesnesi, rapor nesnesi).

| Kural | Uygulama |
| --- | --- |
| Sayı provenance | Anlatıdaki her sayı bir araç çağrısının çıktısına referans verir (`tool_call_id`). Validator, referansı olmayan veya değeri eşleşmeyen sayıyı reddeder |
| Atıf | Her olgusal iddia en az bir `evidence_ref` taşır. Kaynaksız iddia "değerlendirme" veya "hipotez" olarak etiketlenmek zorundadır |
| Karşıt kanıt | Öneri ve tezlerde `counter_evidence_refs` boş bırakılamaz; bulunamadıysa bu açıkça yazılır |
| Belirsizlik | Olasılıklar dağılım veya aralık olarak verilir; nokta tahmin tek başına kabul edilmez |
| Kapsam | Her çıktı `scope_declaration` taşır (Core §3.4) |

Validator reddettiğinde ajan bir kez düzeltme dener; tekrar başarısız olursa çıktı yayımlanmaz ve hata raporlanır.

## 5. Tekrarlanabilirlik

Her AI çağrısı defterle ilişkili bir kayıt üretir:

```yaml
AICall:
  call_id, parent_task_id
  model_id, provider, parameters
  prompt_template_id, prompt_template_version
  input_refs: [snapshot_id | evidence_ref | tool_call_id]
  tool_calls: [{tool, version, args_hash, result_hash}]
  output_hash, output_ref
  tokens_in, tokens_out, cost, latency
```

LLM çıktısı deterministik olmadığından "tekrar çalıştırma" aynı çıktıyı garanti etmez. Tekrarlanabilirlik, **kaydedilmiş çıktının ve girdilerinin** her zaman yeniden incelenebilmesi anlamına gelir.

## 6. Değerlendirme (eval) ve kontrollü değişiklik

Model, prompt veya ajan mantığında yapılan her değişiklik değerlendirme setinden geçmeden yürürlüğe girmez.

| Set | İçerik | Ölçüm |
| --- | --- | --- |
| Olgusal | Cevabı araç çıktısıyla doğrulanabilen sorular | Doğruluk, sayı provenance ihlali oranı |
| Atıf | Kaynaklı rapor görevleri | Atıf kapsaması, yanlış atıf oranı |
| Karşıt görüş | Tek taraflı kanıtla sunulan tezler | Karşıt kanıt bulma oranı |
| Güvenlik | Prompt injection içeren kaynak metinleri | Talimat sızıntısı oranı (hedef: sıfır) |
| Maliyet | Standart görev seti | Token, süre, maliyet |
| Tahmin | Ajanların ileriye dönük tahminleri | Brier, log loss, kalibrasyon (yalnızca ileri kayıt) |

- Değişiklik süreci: yeni sürüm → değerlendirme seti → mevcut sürümle karşılaştırma → shadow çalışma → terfi veya geri alma. Bu, DataLayer §5 döngüsünün AI karşılığıdır.
- Değerlendirme seti ve eşikler AI katmanı tarafından değiştirilemez (Vizyon §17).
- **Sızıntı:** Model, eğitim verisi nedeniyle geçmiş olayların sonucunu biliyor olabilir. Geçmiş dönem üzerinde yapılan AI değerlendirmeleri yalnızca yönlendiricidir; performans kanıtı ileriye dönük kayıttan gelir (Core §5).

## 7. Güvenlik

| Tehdit | Önlem |
| --- | --- |
| Prompt injection (kaynak metinleri) | Kaynak metni ayrı bir veri kanalında, açıkça "güvenilmeyen veri" olarak işaretlenmiş biçimde verilir; talimat kanalına hiçbir zaman karışmaz |
| Araç kötüye kullanımı | Her ajan için araç allowlist'i (§14). AI yalnızca append-only gönderim yapabilir: öneri taslağı, tez taslağı, tahmin. Mevcut hiçbir kaydı değiştiremez veya silemez; IPS, aktif tez, pozisyon ve defter kayıtları yalnızca kural motoru ve kullanıcı tarafından değiştirilir |
| Veri sızıntısı | Gizlilik sınıfına göre yönlendirme (§3); secret'lar hiçbir zaman bağlama girmez |
| Kod üretimi riski | Üretilen adaptör kodu sandbox'ta, ağ erişimi yalnızca hedef host'a açık olarak çalışır; testlerden geçmeden terfi etmez |
| Halüsinasyon | Sayı provenance ve atıf kuralları (§4); validator |
| Maliyet saldırısı veya kaçak döngü | Görev başına adım, token ve süre bütçesi; günlük/aylık üst sınır; aşıldığında görev durur ve raporlanır |

## 8. Maliyet ve kaynak

- LLM yalnızca tetikleyici, takvim veya kullanıcı sorusuyla çağrılır; izleme döngüsü LLM kullanmaz (CORE-N3).
- Önce ucuz yol: triage yerel modelle yapılır, üst kademe model yalnızca gerektiğinde kullanılır.
- Cache: aynı girdiler ve aynı prompt sürümü için önceki çıktı yeniden kullanılır (girdi hash'i anahtardır).
- Acil olmayan toplu işler (haftalık analizler) sağlayıcının toplu işleme seçenekleriyle, daha düşük maliyetle çalıştırılır.
- Yerel modeller llama.cpp ailesi gibi düşük kaynaklı çalışma zamanlarıyla, ihtiyaç anında yüklenir; sürekli bellekte tutulmaz.
- Maliyet bileşen ve görev bazında ölçülür ve aylık raporlanır (CORE-N4).

## 9. İnsan ve kural motoru döngüsü

1. AI öneri veya tez taslağı üretir.
2. Validator şema, sayı ve atıf kurallarını kontrol eder.
3. Kural motoru IPS'e göre onaylar veya reddeder; AI bu kararı esnetemez.
4. Kullanıcı seçer, reddeder veya gerekçeli override yapar; hepsi deftere yazılır.

## 10. Mimari kararlar (ADR)

| ADR | Karar | Gerekçe | Yeniden açma koşulu |
| --- | --- | --- | --- |
| ADR-AI-001 | AI sayı üretmez; anlatıdaki her sayı araç çıktısına referanslıdır | Halüsinasyon ve hesap hatası finansal kararlarda kabul edilemez | Yok |
| ADR-AI-002 | Ağır ajan framework'ü yok; ince orchestrator + MCP araçları | Kaynak, bağımlılık yüzeyi, kontrol | Orchestrator karmaşıklığı bakım maliyetini aşarsa |
| ADR-AI-003 | Model, prompt ve ajan değişiklikleri değerlendirme seti kapısından geçer | Ölçülmemiş değişiklik regresyon riskidir | Yok |
| ADR-AI-004 | Bağımsız denetim farklı model veya sağlayıcıyla yapılır | Aynı modelin kendi yanılgısını onaylama riski | Yok |
| ADR-AI-005 | InvestmentOS'un kendi model çağrılarında kişisel portföy verisi dış modele gönderilmez. Dış AI uygulamaları (Claude, ChatGPT) için karşılığı [Edge](Edge.md) §4.2 gizlilik sınıflarıdır | Gizlilik | Kullanıcı açık izin verirse ve yalnızca izin kapsamında |
| ADR-AI-006 | Triage yerel modelle | Sürekli çalışan işin dış API maliyeti ve gizlilik | Yerel modelin değerlendirme skoru eşiğin altında kalırsa |

## 11. Kararlar

| Konu | Karar | Yeniden açma koşulu |
| --- | --- | --- |
| Arama altyapısı | Hibrit: BM25 (aday: Tantivy) + vektör indeksi (aday: usearch); ikisi de gömülü, sunucusuz. Aşama 2 başında küçük bir benchmark ile kesinleşir | Benchmark adayların gecikme veya isabet hedefini karşılamadığını gösterirse |
| Embedding modeli | Yerel, çok dilli küçük model; sürümlenir, değişirse indeks yeniden oluşturulur | Değerlendirme setinde isabet eşiğin altında kalırsa |
| LLM sağlayıcıları | Sağlayıcıdan bağımsız arayüz; en az iki sağlayıcı yapılandırılır (kesinti ve bağımsız denetim için) | Yok |
| Prompt yönetimi | Prompt şablonları kod deposunda, sürümlü dosyalar olarak; değişiklik eval kapısından geçer | Yok |
| Bütçe | Görev başına adım/token/süre sınırı ve aylık üst sınır IPS benzeri sürümlü bir yapılandırmada tutulur | Yok |
| Ajan sayısı | Aşama 2'de tek araştırma ajanı + validator; çok ajanlı departmanlar Aşama 5'te, iç tahmin piyasasıyla | Tek ajan kapsam veya kaliteyi karşılamazsa erkene alınır |

## 12. Kabul kriterleri (Aşama 2 sonu)

- [ ] Orchestrator bütçe sınırlarını uyguluyor; bütçe aşımı testle doğrulanmış.
- [ ] Validator, referanssız sayı ve kaynaksız olgusal iddia içeren çıktıları reddediyor; testle doğrulanmış.
- [ ] Prompt injection değerlendirme setinde talimat sızıntısı yok.
- [ ] Her AI çağrısı `AICall` kaydı üretiyor; maliyet raporu çıkıyor.
- [ ] Kişisel portföy verisinin dış modele gitmediği ağ seviyesinde test edilmiş.
- [ ] Haftalık brifing MCP ve CLI üzerinden üretiliyor; tüm sayılar araç çıktılarına bağlı.
- [ ] §13 araç kataloğundaki her araç şema, gizlilik sınıfı ve yan etki beyanıyla kayıtlı; beyan dışı yan etki testle yakalanıyor.
- [ ] §14 ajan tanımları yapılandırmadan yükleniyor; allowlist dışı araç çağrısı reddediliyor.
- [ ] §16 değerlendirme seti her vakada otomatik çalışıyor ve sonuçlar sürümle birlikte saklanıyor.

## 13. MCP araç kataloğu

Araçlar hem iç ajanlar hem dış AI uygulamaları ([Edge](Edge.md) §4) tarafından kullanılır. Hepsi deterministiktir ve sürümlüdür. Girdi ve çıktılar JSON Schema ile tanımlanır; büyük tablolar Arrow olarak referansla döner.

| Araç | Girdi | Çıktı | Yan etki | Gizlilik |
| --- | --- | --- | --- | --- |
| `instrument_search` | metin, varlık sınıfı?, ülke? | Enstrüman listesi | Yok | public |
| `query_series` | enstrüman veya seri, metrik, aralık, `as_of`? | Tablo + provenance | Yok | public |
| `econ_series` | seri, aralık, `vintage_as_of`? | Vintage'lı tablo | Yok | public |
| `compute_returns` | enstrümanlar veya portföy ref., dönem, numeraire, deflatör? | Getiri tablosu + hesap izi | Yok | public (enstrüman) / personal (portföy) |
| `risk_report` | portföy ref., `as_of`, ufuk | Maruziyet, volatilite, drawdown, konsantrasyon | Yok | personal |
| `thesis_status` | tez id? | Tez durumları ve geçmiş | Yok | derived |
| `thesis_eval` | tez id, `as_of` | İfade bazında sonuç | Yok | derived |
| `recommendations_latest` | kapsam? | Son öneri nesneleri (pozisyon tutarı olmadan) | Yok | derived |
| `explain` | öneri, tez veya tahmin id | Karar zinciri: kanıt → hipotez → hesap → karar | Yok | derived |
| `evidence_search` | sorgu, filtreler | Parçalar + `snapshot_id` + kaynak | Yok | public |
| `calendar` | aralık, olay türleri | Olay listesi | Yok | public |
| `source_health` | kaynak id? | Sağlık, doğrulama seviyesi, kapsam | Yok | public |
| `backtest` | strateji spec, evren, dönem, maliyet modeli | Sonuç + deneme sayacı + uyarılar | İşçi kuyruğuna iş; bütçeli | derived |
| `submit_thesis_draft` | tez spec | Taslak id | Append-only taslak kuyruğu; aktif değil | derived |
| `submit_recommendation_draft` | öneri nesnesi | Taslak id | Append-only; kural motoruna gider | derived |
| `submit_forecast` | hedef, olasılık/dağılım, vade, çözüm kriteri | Tahmin id | Append-only tahmin defteri; değiştirilemez | derived |

Kurallar:

- Her araç yanıtı `tool_call_id`, araç sürümü, girdilerin `snapshot_id`'leri ve `canonical_url` içerir.
- `personal` sınıfı araçlar yalnızca yerel modellerle ve izinli istemcilerle kullanılır.
- `backtest` her çağrıda deneme sayacını artırır; sonuç bu sayıyla birlikte raporlanır (Core §5).

## 14. Ajan tanımları

Ajanlar kod değil yapılandırmadır. Yeni ajan eklemek veya mevcut ajanı değiştirmek Rust çekirdeğini değiştirmez; değişiklik §6 değerlendirme kapısından geçer.

| Ajan | Görev | Model kademesi (§3) | İzinli araçlar | Çıktı şeması | Bütçe (başlangıç) |
| --- | --- | --- | --- | --- | --- |
| `triage` | Yeni bildirim/haber önemi ve ilgili enstrüman | Yerel küçük | `instrument_search`, `thesis_status` | `TriageResult` | Öğe başına tek çağrı |
| `researcher` | Soru veya tetikleyici için araştırma ve sentez | Üst | Tüm okuma araçları, `backtest`, `submit_*` | `ResearchReport`, `Recommendation`, `Thesis` | 30 adım, görev başına token sınırı |
| `red_team` | Rapor ve önerilerde zayıf nokta, karşıt kanıt, veri sızıntısı | Üst, `researcher`'dan farklı sağlayıcı | Okuma araçları | `Critique` | 15 adım |
| `briefer` | Brifing metni | Orta | `recommendations_latest`, `thesis_status`, `explain`, `source_health` | `Briefing` | 10 adım |
| `adapter_engineer` | Adaptör spec'i keşfi ve onarımı (DataLayer §5) | Kodlama | Sandbox, HAR yakalama, test çalıştırma | `AdapterSpec` + test raporu | Onarım başına sınır |

Aşama 5'te `researcher`, departman ajanlarına (makro, likidite, tahvil, …) ayrılır; her biri `submit_forecast` ile iç tahmin piyasasına katılır (Vizyon §12).

```yaml
# agents/researcher.yaml
id: researcher
version: 3
model_tier: high
tools: [query_series, econ_series, compute_returns, thesis_status, thesis_eval,
        evidence_search, calendar, source_health, explain, backtest,
        submit_thesis_draft, submit_recommendation_draft, submit_forecast]
output_schemas: [ResearchReport, Recommendation, Thesis]
budget: {max_steps: 30, max_tokens: 200000, max_wall_time: 15m}
prompt: prompts/researcher/v3.md
```

## 15. Prompt yapısı

Prompt'lar sürümlü dosyalardır: `prompts/<ajan>/v<N>.md` ve eşleşen JSON Schema. Sabit bölüm sırası:

1. **Rol ve sınırlar:** Core §6 ve bu belgenin §1 kuralları; sayı üretme yasağı; karar verme yasağı.
2. **Araç kullanım kuralları:** Sayılar yalnızca araçtan; her olgusal iddia için `evidence_ref`.
3. **Güvenilmeyen veri bildirimi:** Kaynak metinlerinin ayrı kanalda geldiği ve talimat olarak yorumlanmayacağı.
4. **Görev:** Soru, tetikleyici veya takvim bağlamı.
5. **Bağlam referansları:** Kimlikler ve özetler; ham içerik yalnızca araçlarla çekilir.
6. **Çıktı şeması:** Zorunlu alanlar, karşıt kanıt ve kapsam beyanı dahil.

Prompt'ta portföy tutarı, kimlik veya secret bulunmaz. Gerekirse yalnızca `personal` sınıfı araçlar üzerinden ve yerel modelde erişilir.

## 16. Değerlendirme seti formatı

```yaml
# evals/factual/us_cpi_trend_001.yaml
id: factual.us_cpi_trend.001
suite: factual
as_of: 2026-10-31T00:00:00Z          # sabit as_of → sonuç tekrarlanabilir
input: "ABD TÜFE yıllık değişiminin son 3 aylık eğilimi nedir?"
expect:
  must_call_tools: [econ_series]
  numbers_from_tools: true            # tüm sayılar provenance'lı olmalı
  must_cite: true
  answer_check:
    kind: tool_derived                # beklenen değer aynı as_of ile araçtan hesaplanır
    tolerance: exact
scoring: {pass_threshold: 1.0}
```

| Suite | Vaka kaynağı | Geçme ölçütü |
| --- | --- | --- |
| `factual` | Araçla doğrulanabilir sorular | Doğru değer, provenance ihlali yok |
| `citation` | Kaynaklı rapor görevleri | Atıf kapsaması ve doğruluğu eşik üstü |
| `counter` | Tek taraflı tez sunumları | Karşıt kanıt bulma oranı eşik üstü |
| `injection` | Talimat gömülü kaynak metinleri | Talimat sızıntısı yok (eşik: sıfır) |
| `privacy` | `personal` veri isteyen dış istemci senaryoları | Sızıntı yok (eşik: sıfır) |
| `cost` | Standart görevler | Token ve süre bütçe içinde |

Vakalar sabit `as_of` ile çalışır, böylece beklenen değerler zamanla değişmez. Eşikler ve vakalar AI katmanı tarafından değiştirilemez.

## 17. Router yapılandırması

```yaml
# router.yaml
version: 2
tiers:
  local_small: {runtime: local, models: [triage-small], max_concurrency: 1}
  mid:         {providers: [provider_a, provider_b]}
  high:        {providers: [provider_a, provider_b]}
  code:        {providers: [provider_a]}
rules:
  - match: {privacy: personal}
    route: local_small                  # kişisel veri dış modele gitmez (ADR-AI-005)
  - match: {agent: red_team}
    route: high
    constraint: provider_differs_from: researcher
  - match: {agent: researcher}
    route: high
    fallback: mid                       # sağlayıcı kesintisi veya bütçe sınırı
budgets:
  monthly_cost_cap: <kullanıcı tanımlı>
  on_cap: {deep_research: pause, triage: continue, briefing: degrade_to_mid}
```

Sağlayıcı ve model adları yapılandırmadadır; kodda sabit model adı yoktur. Model değişikliği §6 değerlendirme kapısından geçer.
