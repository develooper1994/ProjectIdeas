# EconData · Bağımsız veri katmanı

[InvestmentOS](README.md) · [Tasarım rehberi](TASARIM.md) · [Devredilen tasarımın sabit sürümü](https://github.com/develooper1994/ProjectIdeas/tree/18160e93380e0a0d99c8bfcf4bcca23b5d74bb45/ideas/InvestmentOS) · [Teknik kabul](planning/20-design-acceptance.md)

EconData veri toplama, kaynak izinleri, sürümleme, kalite, tarihsel sorgu ve kanıt üretimini birlikte ele alan ayrı bir Git projesidir. InvestmentOS bu projenin ilk tüketicisidir. Portföy, karar ve emir yetkisi InvestmentOS'ta kalır.

## Depo referansı

- [EconData ana deposu](https://github.com/develooper1994/EconData) özel erişimlidir. Çalışma dalı `main`. [Aktarım sürümü](https://github.com/develooper1994/EconData/tree/773af8e08490fcfd30ec019272f82b2ead7fa652) GitHub üzerinden yeniden indirilerek doğrulandı.
- [Tasarım rehberi](https://github.com/develooper1994/EconData/blob/main/design/TASARIM.md) · [Kaynak kataloğu](https://github.com/develooper1994/EconData/blob/main/sources/README.md) · [Rust şablonu](https://github.com/develooper1994/EconData/blob/main/SCAFFOLD.md)
- Yalnızca veri katmanı ve ortak altyapıya ilişkin 252 belge, sözleşme, test ve kanıt dosyası aktarıldı. Eski Git bağlantıları ve doğrulama özetleri korunur. Yeni veri katmanı kararları EconData içinde, tüketici ve sürüm uyumluluğu bu projede izlenir.
- [Rust başlangıç şablonu](https://github.com/develooper1994/rust-data-cli-template/tree/62379b9ef7f956166a7919d49e9b407e7f534185) ayrı tutulur. Mevcut tasarım kabulü ticari dağıtım veya uygulama kodlama izni vermez.

## Entegrasyon

| İşlem | Sözleşme |
|---|---|
| İzin ve kaynak doğrulaması | [Kaynak kaydı](specifications/15-P1-source-registry-and-export.md) |
| Veri talebi | [Kaynak parametreleri](contracts/v1/provider-parameters.schema.json) |
| Zaman ve sürüm seçimi | [Tarihsel sorgu örnekleri](fixtures/design/p1-pit.json) |
| Sonuç ve kanıt | [Veri sözleşmesi](contracts/v1/p1.schema.json) · [Kalite politikası](specifications/25-P1-quality-and-source-repair.md) |

Google Finance, Google Haberler ve Finviz yeni keşif adaylarıdır. Yahoo Finance [ilk katalogda](research/source-catalog-facets.json) bulunur. Haberlerde özgün yayıncı esas alınır. Dizin kaydı içerik saklama veya yeniden dağıtım izni sağlamaz.
