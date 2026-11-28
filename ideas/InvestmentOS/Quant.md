# InvestmentOS Quant — Strateji laboratuvarı, backtest ve portföy

> **Sürüm:** 0.1 · **Tarih:** 29 Kasım 2026
> **Durum:** Tasarım taslağı, doğrulanmamış
> **İlgili:** [Vizyon](Vision.md) §13–§14 · [Core](Core.md) · [Research](Research.md) · [AI](AI.md) · [DataLayer](DataLayer.md)

## 1. Amaç

Vizyon §13 ve §14'ü uygulanabilir hale getirir: yöntem kataloğu, strateji tanımı, backtest motoru, önyargı kontrolleri, point-in-time replay, deneme kaydı, strateji terfi yolu, portföy karar motoru, model portföyler ve dış benchmark.

Temel kural: **LLM problemi tanımlar, yöntem seçer, deney tasarlar ve sonucu yorumlar; matematik doğrulanmış araçlarda yürür** (Vizyon §13, CORE-N8).

## 2. Yöntem kataloğu

Her yöntem bir katalog kaydıdır: uygulama, sürüm, referans, test vektörleri ve kaynak tüketimi. Uygulamalar aday listesidir; lisans ve sürüm, ilgili aşamada doğrulanır.

| Alan | Yöntemler | Aday uygulama |
| --- | --- | --- |
| Zaman serisi | ARIMA, VAR, state space, Kalman, dinamik faktör modelleri | statsmodels (Python işçisi) |
| Volatilite | GARCH ailesi | arch (Python işçisi) |
| Rejim | HMM, change point, structural break | hmmlearn, ruptures, statsmodels (Python işçisi) |
| Olasılık | Bayesci modeller, MCMC, Monte Carlo, ensemble | PyMC (Python işçisi); basit Monte Carlo `finmath` (Rust) |
| Risk | Volatilite, drawdown, VaR/CVaR, extreme value, copula, stres testi | `finmath` (Rust); karmaşık modeller Python işçisinde |
| Optimizasyon | Mean-variance, Black-Litterman, HRP, risk parity, robust, konveks | Riskfolio-Lib, cvxpy (Python işçisi) |
| Tahvil ve türev | Getiri eğrisi, duration/convexity, Black-Scholes, Heston, kredi modelleri | QuantLib (C++, FFI) |
| Sinyal ve ağ | Fourier, wavelet, graf metrikleri, GNN | NumPy/SciPy, PyWavelets, PyTorch (Python işçisi) |
| Öğrenme | Gradient boosting, sinir ağları, RL, symbolic regression, genetic programming | LightGBM, PyTorch vb. (Python işçisi) |
| Karar | Expected utility, oyun teorisi, ajan tabanlı simülasyon | Python işçisi |

Sıcak yola giren bir yöntem (sık ve gecikme kritik kullanılan) Rust'a taşınır ve referans uygulamaya karşı test vektörleriyle doğrulanır.

## 3. Strateji tanımı

Stratejiler kod değil spec'tir (Core §11.1-5):

```yaml
Strategy:
  id, version
  origin: reproduction|variant|discovered
  reference: "özgün kaynak (makale, kitap, kurum notu) — reproduction için zorunlu"
  universe: {asset_classes, markets, filters, as_of_rules}
  signals:   [{id, spec_ref}]             # gösterge ve faktör spec'leri
  rules:     {entry, exit, sizing, rebalance: monthly}
  constraints: {max_position, max_turnover, leverage: none}
  cost_model_ref
  benchmark_ref
```

Yeniden üretilecek bilinen strateji aileleri (Vizyon §13): FCF, dividend growth, value, quality, momentum, çok faktörlü, trend following, risk parity, global macro, tactical allocation, sektör rotasyonu, carry, istatistiksel arbitraj, hedging. Her biri özgün kaynağıyla birlikte kaydedilir; yeniden üretimin özgün sonuçla farkı raporlanır.

Kapasite, alpha decay, işlem maliyeti duyarlılığı ve kırılganlık (parametre ve dönem değişimine duyarlılık) her strateji raporunun zorunlu bölümleridir.

## 4. Backtest motoru

### 4.1 İki mod

| Mod | Kullanım | Uygulama |
| --- | --- | --- |
| Vektörize | Hızlı tarama, parametre uzayı, faktör araştırması | Rust + Polars, as_of store üzerinde |
| Olay güdümlü | Son doğrulama: emir, dolum, takvim, maliyet, nakit, kur, kurumsal olaylar | Rust |

Bir strateji vektörize sonuçla terfi edemez; terfi için olay güdümlü doğrulama zorunludur.

### 4.2 Backtest türleri

Strategy, portfolio, event, regime-conditional, conditional (ör. "faiz indirimi + resesyon" gibi koşul kombinasyonları), causal hypothesis, forecast ve decision backtest; counterfactual simulation; walk-forward, out-of-sample ve forward test. Hepsi aynı motoru ve aynı as_of kuralını kullanır.

Koşullu backtest nedenselliği tek başına kanıtlamaz; nedensellik iddiası için [Research](Research.md) §7 kontrolleri gerekir.

### 4.3 Önyargı kontrolleri

| Risk | Kontrol |
| --- | --- |
| Look-ahead | Tüm sorgular `known_time <= as_of`; şema seviyesinde zorlanır |
| Survivorship | Delist olanlar silinmez; arşivin başlamadan önceki dönemde evren eksikse sonuç "survivorship riski" etiketi taşır |
| Selection bias | Evren kuralları stratejiden önce ve as_of ile tanımlanır |
| Data snooping, multiple testing | Deneme kaydı (§6); sonuçlar denenen sayısıyla raporlanır; Deflated Sharpe Ratio; gerektiğinde White's Reality Check veya Hansen SPA testi |
| Overfitting | Walk-forward; purging ve embargo ile çapraz doğrulama (ör. combinatorial purged CV); parametre duyarlılığı |
| Maliyetler | Spread, komisyon, vergi, slippage, likidite ve kapasite; işlem saatleri ve takvim |
| Revizyonlar | Makro veriler vintage ile kullanılır (DataLayer §2.1) |
| Sürümler | Veri, model, prompt, araç ve strateji sürümleri sonuçla birlikte sabitlenir |
| LLM sızıntısı | LLM'in katıldığı geçmiş dönem testleri yalnızca yönlendiricidir; kanıt ileriye dönük kayıttan gelir (Core §5) |

## 5. Point-in-Time replay

Geçmiş bir tarihte, yalnızca o tarihte bilinen veri (yayımlanmış finansallar, revize edilmemiş makro, haberler, beklentiler, delist olanlar dahil evren, fon içerikleri, işlem koşulları) ile araştırma ve karar hattı yeniden çalıştırılır.

- Mekanizma: bitemporal store + sabitlenmiş sürümler + o tarihteki IPS sürümü.
- Sınır: replay derinliği kendi arşivinin başlangıcı ve kaynakların sunduğu geçmişle sınırlıdır. Geriye dönük alınmış (backfilled) veri "o tarihte bilinmiş" sayılmaz (DataLayer §4) ve sonuç bu etiketi taşır.
- LLM sızıntısını replay tamamen çözmez; bu yüzden kör testler ve gerçek zamanlı kayıt esastır.

## 6. Deneme kaydı ve negatif sonuçlar

- Her backtest çalıştırması kayıt altına alınır: strateji sürümü, parametreler, dönem, sonuç, kaynak tüketimi.
- Başarısız denemeler silinmez; Research §4 negative knowledge kaydına bağlanır.
- Bir strateji raporu, aynı araştırma sorusu için yapılan toplam deneme sayısını gösterir. Seçilen sonucun istatistiği bu sayıya göre düzeltilir.

## 7. Terfi yolu

```text
research → paper (ileri test) → shadow (öneri olarak, defterde) → real (yalnızca kullanıcı kararı)
```

| Geçiş | Kriter |
| --- | --- |
| research → paper | Olay güdümlü backtest; önyargı kontrolleri geçti; maliyet sonrası benchmark'a karşı anlamlı fark (düzeltilmiş istatistikle) |
| paper → shadow | Tanımlı minimum ileri test süresi ve işlem sayısı; ileri test sonuçları backtest dağılımıyla tutarlı |
| shadow → real | Sistem otomatik geçiş yapmaz. Kullanıcı öneriyi seçer; kural motoru IPS'e göre kontrol eder |

Minimum süreler strateji frekansına göre IPS benzeri sürümlü bir yapılandırmada tutulur.

## 8. Portföy karar motoru

Araştırma ile yatırım kararı ayrıdır (Vizyon §14). Motor, IPS (Core §4) ve mevcut portföy üzerinden aday öneriler üretir; kararı kural motoru ve kullanıcı verir.

| Bileşen | İçerik |
| --- | --- |
| Maruziyet | Varlık, ülke, sektör, faktör, para birimi; ETF ve fon look-through (ör. ABD fonları için EDGAR fon portföy bildirimleri) |
| Risk | Korelasyon, konsantrasyon, kaldıraç, likidite, drawdown, kuyruk riski, stres testi (tarihsel ve varsayımsal senaryolar; [Research](Research.md) §6.4) |
| Optimizasyon | §2 yöntemleri; tahmin hatasına karşı sağlamlaştırma (shrinkage, yeniden örnekleme); IPS kısıtları sert kısıttır |
| İşlem disiplini | İşlem yapmama bölgesi ve turnover cezası; IPS işlem bütçesi ve minimum elde tutma süresi; vergi etkisi |
| Ölçü birimi | Tüm sonuçlar numeraire motoruyla (Core §5.1) |
| Davranış korumaları | FOMO, panik, anchoring, kayıptan kaçınma: kural motoru, cooldown ve davranış aynası (Core §4, §5.2) |

İşlem yapmamak, nakit tutmak, beklemek ve görüş değiştirmek geçerli kararlardır; `do_nothing_case` her öneride zorunludur (Core §3.4). Risk politikası model tarafından değiştirilemez.

## 9. Model portföyler

```yaml
ModelPortfolio:
  id, version, family: defensive|tactical|all_weather|fcf|dividend_growth|deep_value|quality|
                       thematic|global_macro|alternative_data|ai_discovered|crisis_opportunity|dynamic_hedge|personal
  universe, construction: strategy_ref | optimizer_ref
  components: [{instrument_id, weight, reason_ref}]
  excluded: [{instrument_id, reason_ref}]
  rebalance_rule, change_conditions
  benchmark_ref
```

- Bileşen, ağırlık, seçilme ve elenme gerekçesi, değişim koşulu, performans ve risk geçmişi sürümlü saklanır.
- Model portföyler stratejilerle aynı terfi yolundan (§7) geçer ve gölge defterde izlenir.

## 10. Dış benchmark ve rekabet

| Kural | Uygulama |
| --- | --- |
| Kaynak | Yalnızca herkese açık öneriler, model portföyler, fon bildirimleri, akademik stratejiler, endeksler. Ücretli içeriğin erişim kısıtları aşılmaz |
| Kayıt | Yayın zamanı (`known_time`), vade, gerekçe, revizyonlar ve sonuç |
| Gecikmeli bildirimler | 13F gibi bildirimler gecikmeli ve kısmidir; güncel tam portföy olarak kullanılmaz ve bu etiketle saklanır |
| Karşılaştırma | Aynı dönem, aynı numeraire, aynı kaldıraç ve risk düzeyi, aynı maliyet varsayımları |
| Metrikler | CAGR, Sharpe, Sortino, max drawdown, turnover, tracking error; uygun pasif benchmark |
| Atıf | İyi veya kötü performansın nedeni araştırılır; başarılı dış yöntemlerin yeniden üretilebilirliği §3 ile test edilir |

## 11. Mimari kararlar (ADR)

| ADR | Karar | Gerekçe | Yeniden açma koşulu |
| --- | --- | --- | --- |
| ADR-Q-001 | Stratejiler ve model portföyler spec'tir | Kararlı çekirdek (Core ADR-014) | Spec yetmezse kod tabanlı strateji eklentisi |
| ADR-Q-002 | Terfi için olay güdümlü backtest zorunlu | Vektörize sonuçlar maliyet ve dolum gerçekliğini atlar | Yok |
| ADR-Q-003 | Her deneme kaydedilir; sonuçlar deneme sayısıyla düzeltilir | Multiple testing | Yok |
| ADR-Q-004 | Gerçek portföye otomatik geçiş yok | Kontrol ve sorumluluk kullanıcıda | Yok |
| ADR-Q-005 | Karmaşık sayısal yöntemler olgun kütüphanelerde; Rust'a taşınan yöntem referansa karşı doğrulanır | CORE-N8 | Yok |

## 12. Kararlar

| Konu | Karar | Yeniden açma koşulu |
| --- | --- | --- |
| İlk yeniden üretilecek stratejiler | Trend following (çok varlıklı), risk parity, momentum ve value faktörleri (ABD hisse), carry (FX) | Veri kapsamı yetersiz çıkarsa |
| Varsayılan benchmark'lar | Varlık sınıfına göre geniş piyasa endeksi; çok varlıklı için basit sabit ağırlıklı portföy (ör. 60/40) ve eşit risk portföyü | Kullanıcı tercihi |
| Minimum ileri test | Stratejinin rebalance frekansına göre tanımlı işlem sayısı ve süre; kesin değerler Aşama 3'te IPS benzeri yapılandırmada | Yok |
| Maliyet modeli | Piyasa ve varlık sınıfına göre sürümlü tablo (Core §9); slippage başlangıçta spread'in sabit katı, sonra hacme bağlı model | İleri test maliyetleri modelden sapma gösterirse |
| Look-through kaynağı | ABD fonları için resmî fon portföy bildirimleri; diğer ülkeler kaynak kaydına göre | Yok |

## 13. Aşamalara eşleme ve kabul kriterleri

| Aşama (Core §10) | Kapsam |
| --- | --- |
| 2 | `finmath` temel metrikler, vektörize backtest, deneme kaydı |
| 3 | Olay güdümlü backtest, önyargı kontrolleri, point-in-time replay, terfi yolu, portföy karar motoru, model portföyler, dış benchmark kaydı, ilk yeniden üretilen stratejiler |
| 5 | Departmanlara bağlı stratejiler, alternatif veri sinyalleri |
| 6 | Meta-learning: hangi yöntemin nerede işe yaradığı |

- [ ] Look-ahead testi: geleceğe ait bir kaydı kullanmaya çalışan strateji spec'i motor tarafından reddediliyor.
- [ ] Her backtest sonucu deneme sayısı, maliyet varsayımları ve sürümlerle birlikte raporlanıyor.
- [ ] En az bir bilinen strateji yeniden üretilmiş; özgün sonuçla farkı raporlanmış.
- [ ] Portföy motoru IPS kısıtlarını hiçbir durumda ihlal etmiyor (property-based test).
- [ ] Dış benchmark kayıtları yayın zamanıyla saklanıyor ve karşılaştırmalar aynı numeraire ile yapılıyor.
