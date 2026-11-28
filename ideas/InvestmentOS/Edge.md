# InvestmentOS Edge — Uç katman: web, AI uygulamaları ve istemciler

> **Sürüm:** 0.1 · **Tarih:** 29 Kasım 2026
> **Durum:** Tasarım taslağı, doğrulanmamış
> **İlgili:** [Core](Core.md) · [AI](AI.md) · [Research](Research.md) · [Quant](Quant.md) · [DataLayer](DataLayer.md) · [Vizyon](Vision.md) §19

## 1. Amaç

Edge, InvestmentOS'un dış dünyaya açılan tek kapısıdır. Çekirdek hiçbir istemciyi tanımaz; istemciler yalnızca Edge'in sunduğu sözleşmeleri kullanır. Yeni bir istemci eklemek veya bir istemciyi değiştirmek çekirdeğe dokunmayı gerektirmez.

| İstemci ailesi | Örnek | Bağlantı | Öncelik |
| --- | --- | --- | --- |
| Web uygulaması | Tarayıcı; telefonda PWA olarak | HTTP API + SSE | **1** |
| AI uygulamaları | Claude, ChatGPT ve MCP destekleyen diğer istemciler | Uzak MCP (streamable HTTP) veya yerel MCP (stdio) | **1** (web ile paralel; ek maliyeti düşük) |
| CLI ve otomasyon | Terminal, script'ler | HTTP API veya yerel MCP | 1 |
| Bildirim | Telefon, masaüstü | Web Push; isteğe bağlı ntfy/Telegram | 2 |
| Masaüstü uygulaması | Web uygulamasının sarmalanmış hali | Web ile aynı | 3 |
| Yerel mobil uygulama | Yalnızca PWA'nın yetmediği kanıtlanırsa | HTTP API | 4 |

Web öncelikli olmasının gerekçesi: tek kod tabanıyla masaüstü tarayıcıyı ve telefonu (PWA) birlikte karşılar; mağaza dağıtımı gerektirmez; masaüstü uygulaması gerekirse aynı web kodu sarmalanır.

## 2. Bileşenler

```mermaid
flowchart LR
    W["Web App (PWA)"] -->|HTTPS + SSE| G
    AI["Claude / ChatGPT / MCP istemcileri"] -->|Uzak MCP + OAuth| G
    CLI["CLI / Script"] -->|HTTP veya stdio MCP| G
    G["Edge Gateway<br/>kimlik, yetki, gizlilik filtresi,<br/>rate limit, audit"] --> API["HTTP API (OpenAPI)"]
    G --> MCP["MCP Server"]
    API --> K["Çekirdek servisler"]
    MCP --> K
    K --> N["Bildirim servisi"] -->|Web Push / ntfy| W
```

| Bileşen | Görev | Teknoloji | Değişim sıklığı |
| --- | --- | --- | --- |
| Edge Gateway | Kimlik doğrulama, yetki kapsamları, gizlilik filtresi (§4), rate limit, audit log, TLS | Rust (axum) | Gerektiğinde; arayüz sürümlü |
| HTTP API | İstemcilere sürümlü REST/JSON sözleşmesi; OpenAPI belgesi; canlı güncellemeler için SSE | Rust (axum) | Sözleşme sürümlü; geriye uyumlu genişler |
| MCP Server | AI uygulamalarına araç kataloğu ([AI](AI.md) §13) | Rust; MCP stdio ve streamable HTTP | Araç kataloğu sürümlü |
| Web App | Kullanıcı arayüzü | TypeScript + SvelteKit (statik derleme, SPA), gateway tarafından sunulur | Sık — çekirdekten bağımsız |
| Bildirim servisi | Tetikleyici, öneri ve veri sağlığı bildirimleri; sessiz saatler ve özetleme | Rust | Gerektiğinde |

Arayüz kodu çekirdekte değildir. Web uygulaması sık değişir; Rust çekirdeği genel geçer kalır ve gerektiğinde sürümlü olarak değişir (Core §11.1).

## 3. Web uygulaması

### 3.1 Ekranlar

| Ekran | İçerik | Aşama |
| --- | --- | --- |
| Brifing | Günlük/haftalık özet, önemli tetikleyiciler, değişen tezler, kısa gerekçe | 2 |
| Araştırma | Soru sor; kanıt ve atıflarla cevap; kaynağa ve ham snapshot'a inebilme | 2 |
| Piyasa ve seri gezgini | Fiyat, eğri, ekonometrik seri; vintage ve `as_of` seçimi | 2 |
| Tezler | CI panosu gibi tez durumu: green/yellow/red/invalidated; durum geçmişi | 2 |
| Veri sağlığı | Adaptör durumu, onarımlar, doğrulama seviyeleri, kapsam haritası | 2 |
| Öneriler | Sıralı adaylar; gerekçe, vade, risk katkısı, geçersizlik koşulu, kapsam beyanı; seç/reddet/override (gerekçe zorunlu) | 3 |
| Portföy | Gerçek, sanal ve gölge defterler; numeraire ve deflatör seçici (Core §5.1); maruziyet ve risk | 3 |
| IPS | Sürüm geçmişi; değişiklik önerisi ve cooldown sayacı; iptal | 3 |
| Defter ve kalibrasyon | Kararlar, tahminler, çözümler; Brier ve kalibrasyon eğrisi; override sonuçları | 3 |
| Davranış aynası | Core §5.2 metrikleri (isteğe bağlı) | 3 |
| Takvim | Olay takvimi ve tezlere etkisi | 5 |

Her ekranda varsayılan görünüm kısadır; ayrıntı istenirse kanıta, hesaba ve ham veriye kadar inilir (Vizyon §18).

### 3.2 Teknik kurallar

- Statik derlenmiş SPA; sunucu tarafı render yok. Gateway statik dosyaları ve API'yi aynı origin'den sunar.
- Grafikler: zaman serisi ve fiyat için Lightweight Charts; yoğun bilimsel grafikler için uPlot. İkisi de küçük ve hızlıdır.
- Büyük tablolar sanallaştırılır; ham veri istemciye toplu değil, sayfalı veya özetlenmiş gelir.
- Canlı güncelleme SSE ile; polling yok.
- Raporlar ve brifingler Markdown, HTML ve PDF olarak dışa aktarılabilir.
- PWA: offline'da son brifing ve son portföy özeti görüntülenebilir; işlem gerektiren ekranlar çevrimiçi ister.
- Erişilebilirlik ve mobil düzen ilk sürümden itibaren; ayrı mobil kod tabanı yok.
- Güvenlik başlıkları: katı CSP, `frame-ancestors 'none'`, HSTS; üçüncü taraf script yok.

## 4. AI uygulamalarıyla entegrasyon

### 4.1 Bağlantı

- **Yerel:** Aynı makinedeki masaüstü AI istemcileri için stdio MCP.
- **Uzak:** Claude ve ChatGPT gibi istemciler için streamable HTTP üzerinden uzak MCP sunucusu, OAuth 2.1 + PKCE ile. İstemcilerin MCP desteği ve bağlayıcı kuralları sık değiştiği için entegrasyon sırasında güncel belgelerine karşı doğrulanır.
- Uzak MCP yalnızca okuma ve append-only öneri/tahmin gönderimi araçlarını sunar ([AI](AI.md) §13). IPS, aktif tez, pozisyon veya defter kaydı değiştiren araç yoktur.

### 4.2 Gizlilik

Dış AI uygulamasına dönen her araç sonucu o uygulamanın sağlayıcısına gider. Bu nedenle:

| Gizlilik sınıfı | İçerik | Dış AI uygulamasına |
| --- | --- | --- |
| `public` | Piyasa ve ekonometrik veri, kaynak sağlığı | Açık |
| `derived` | Tez durumları, araştırma özetleri, öneriler (pozisyon büyüklüğü olmadan) | Açık |
| `personal` | Pozisyon tutarları, işlem geçmişi, kimlik, IPS ayrıntıları | **Varsayılan kapalı.** Açılırsa yalnızca oran ve ağırlık düzeyinde (tutar yok); istemci bazında ayrı izin kapsamı; her erişim audit log'a yazılır |

Bu kural, [AI](AI.md) ADR-AI-005'in dış istemciler için karşılığıdır.

### 4.3 Sınır: dış modelin anlatısı doğrulanmaz

InvestmentOS'un kendi AI çıktıları validator'dan geçer ([AI](AI.md) §4). Claude veya ChatGPT içinde üretilen anlatı ise o uygulamanın modelindedir ve InvestmentOS tarafından doğrulanamaz. Önlemler:

- Araçlar ham sayıların yanında doğrulanmış, hazır bir özet (`validated_summary`) ve her sayı için provenance döndürür.
- Her araç yanıtı, web uygulamasındaki ilgili ekrana kalıcı bir bağlantı (`canonical_url`) içerir.
- **Yetkili görünüm web uygulamasıdır.** Dış AI uygulaması keşif ve sohbet içindir; karar ekranları (öneri seçimi, override, IPS) yalnızca web ve CLI'dadır.

## 5. Erişim ve ağ

| Senaryo | Karar |
| --- | --- |
| Web'e uzaktan erişim (telefon dahil) | Özel ağ üzerinden (WireGuard tabanlı bir mesh VPN); gateway internete açılmaz |
| Uzak MCP (Claude, ChatGPT) | İsteğe bağlı. Açılırsa yalnızca MCP uç noktası, bir tünel (ör. Cloudflare Tunnel) arkasında, OAuth zorunlu, yalnızca `public` ve `derived` sınıfı araçlar; `personal` ayrıca izinle |
| Bildirimler | Dışa giden bağlantı ile (Web Push veya ntfy); gelen port açılmaz |

## 6. Kimlik ve yetki

- Varsayılan tek kullanıcı (Core §1.1). Web oturumu passkey (WebAuthn) ile; yedek olarak TOTP.
- AI istemcileri ve CLI için OAuth 2.1 + PKCE; istemci başına kapsam (`read:public`, `read:derived`, `read:personal`, `submit:proposal`, `submit:forecast`).
- Token'lar kısa ömürlü; yenileme token'ı cihaz bazında iptal edilebilir.
- Audit log: kim, hangi istemci, hangi araç/uç nokta, hangi gizlilik sınıfı, ne zaman. Audit log'u kapatmak IPS değişikliği gibi cooldown'a tabidir.
- Paylaşım modu (çok kullanıcı) hukuki inceleme olmadan açılmaz (Core §1.1); açılırsa kullanıcı bazında veri yalıtımı zorunludur.

## 7. Mimari kararlar (ADR)

| ADR | Karar | Gerekçe | Yeniden açma koşulu |
| --- | --- | --- | --- |
| ADR-EDGE-001 | Tek giriş noktası: Edge Gateway; çekirdek istemci tanımaz | Güvenlik, gizlilik ve sözleşme yönetimi tek yerde | Yok |
| ADR-EDGE-002 | Web öncelikli; mobil PWA ile; masaüstü web sarmalayıcıyla | Tek kod tabanı, en düşük bakım | PWA yerel yetenek eksikliği kanıtlanırsa |
| ADR-EDGE-003 | Arayüz TypeScript + SvelteKit statik SPA; Rust çekirdekte değil | Arayüz sık değişir; küçük paket boyutu; olgun ekosistem | Paket boyutu veya performans hedefi tutmazsa |
| ADR-EDGE-004 | AI uygulamaları MCP ile; yalnızca okuma ve append-only gönderim | Standart protokol; yanlış yazma riskini sıfırlamak | Yok |
| ADR-EDGE-005 | `personal` sınıfı dış AI uygulamalarına varsayılan kapalı | Veri sağlayıcıya gider | Kullanıcı istemci bazında açarsa, yalnızca oran düzeyinde |
| ADR-EDGE-006 | Karar ekranları yalnızca web ve CLI'da | Dış modelin anlatısı doğrulanamaz | Yok |
| ADR-EDGE-007 | Gateway internete açılmaz; uzak MCP isteğe bağlı, tünel + OAuth arkasında | Saldırı yüzeyi | Yok |

## 8. Aşamalara eşleme

| Aşama (Core §10) | Edge kapsamı |
| --- | --- |
| 0 | Gateway iskeleti, yerel MCP (stdio), CLI |
| 2 | HTTP API v1, web: brifing, araştırma, seri gezgini, tezler, veri sağlığı; uzak MCP (isteğe bağlı) |
| 3 | Web: öneriler, portföy, IPS, defter ve kalibrasyon, davranış aynası; bildirimler |
| 4+ | Çok dilli arayüz, masaüstü sarmalayıcı; sesli istek ve dinlenebilir raporlar (yerel STT/TTS tercih edilir); gerekirse yerel mobil |

## 9. Kabul kriterleri

- [ ] Gateway dışında hiçbir servis ağdan erişilebilir değil (port taramasıyla doğrulanmış).
- [ ] `personal` sınıfı veri, izin kapsamı olmayan bir MCP istemcisine hiçbir araç üzerinden dönmüyor (otomatik test).
- [ ] Her araç ve uç nokta çağrısı audit log'a yazılıyor.
- [ ] Web uygulaması telefonda PWA olarak kuruluyor; son brifing offline görüntüleniyor.
- [ ] Web uygulaması paket boyutu ve ilk yükleme süresi için belirlenen bütçe CI'da kontrol ediliyor.
- [ ] Uzak MCP açıksa OAuth olmadan hiçbir araç çağrılamıyor.
