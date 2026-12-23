# Köken kontrolü: 27 yeniden yazım ve eski katalog (24 Ara 2026, 02:09 sonrası)

**Mehmet:** "1072 kaldır tamamen, riske değmez. Tamamen kaldır. Diğerlerine de bakalım."
**Bakılan:** 27 metnin yükleme betiği (tam metin), ağustos öncesi eski hâlleri (`backups/2026-09-15-pasif-metinler`), 30 Kasım canlı metin dökümü, web. **Hukuki hüküm değildir;** benzerlik tespitidir. Kaynak sayfalar özet üzerinden okundu, kelime kelime benzerlik ölçümü yapılmadı.

## Sonuç
Risk 27 metnin çoğunda değil. Risk, sonradan yüklenen uzun "makale" metinlerinde: 170, 174, 177 (5 Mayıs 2026, yazar alanı boş) ve kimliği aynı aralıkta olan 175, 176, 178; ayrıca 153 ve 161.

| Metin (canlı) | Dış metin | Bulgu | Öneri |
|---|---|---|---|
| 1072 The Year They Bought Nothing (eski 170) | British Council, The Buy Nothing movement | Aynı rakamlar, örnekler, sıra | **Kaldır (Mehmet "yap")** |
| 153 Where Are the Harry Potter Stars Now? | Test-English, aynı başlık | Radcliffe: memler, "havalı" bulunması, eski filmleri izleyememesi; Grint: yalnızlık; Watson: kadın hakları | Kaldır |
| 161 Famous People's First Jobs | Test-English, aynı başlık | Aynı üç kişi, aynı sıra: Obama dondurma, Pitt tavuk, Papa kapı görevlisi | Kaldır; günlük ücretsiz havuzdan da çıkar |
| 175 Stephen Hawking (slug: `the-world's-finest-mind`) | Linguapress, Stephen Hawking; the world's finest mind | Slug dış metnin başlığı; Simpsons açılışı, 15 yaşında fizik, Star Trek pokeri | Kaldır |
| 176 Henry Ford: The Man Who Changed America | Linguapress, aynı başlık | 1914, 5 dolar/8 saat, 2,40 dolar, 850 dolar, 93 dakika, 300 dolar altı, 16 milyon | Kaldır |
| 1086 The Car That Came Back (eski 174) | Linguapress, The electric car revolution: Is it realistic or optimistic? | Eski hâli aynı başlık ve akış. Yenisi baştan kurulmuş; ortak: New York taksilerinde akü değişimi | Gizle (orta risk) |
| 1074 The Singer They Booed (eski 177) | Linguapress, Bob Dylan: the early years | Eski hâli aynı akış. Yenisi başka açılış ve kurgu; ortak: biyografi olguları, "Zimmermann" yazımı | Gizle (orta risk) |
| 178 Charles Babbage | Linguapress'te Babbage metni var, başlığı farklı | Canlı metin kendi kurgusunda; eski hâli elimizde yok, örtüşme gösterilemedi | Gizle (kanıt zayıf, aynı parti) |

Olgular tek başına kimsenin değildir; sorun başlık + örnek seçimi + sıranın birlikte tutması. Linguapress ve Test-English içeriklerinin tüm hakları saklı; Linguapress başka siteye kopyalamayı açıkça yasaklıyor.
**Maliyet:** 17 Kasım'da bu sekiz metnin müşteri okuru: 161'de 3, diğerlerinde 0.

## Diğer 24 yeniden yazım
Eski hâlleri 83–159 kelimelik genel metinler; yenileri farklı kurguda. Örtüşme görülmedi. **1070, 1077, 1083, 1085 (başlangıç durakları) dahil.** Her biri webde ayrı ayrı aranmadı; "temiz" değil, "işaret yok".
120 Penguen, 148 İtalyanlar, 154 İstanbul'un Kedileri: birer aramada eşleşen metin çıkmadı.

## Yan bulgu
`Views/WebHome/text.cshtml` (Temmuz 2025 deneme sayfası) British Council LearnEnglish sayfasından alınmış metin içeriyor. Kodda bu görünüme giden bir yol bulunamadı; dosya silinsin.

## Kaynaklar
https://learnenglish.britishcouncil.org/free-resources/reading/b2/buy-nothing-movement · https://linguapress.com/advanced/electric-cars.htm · https://linguapress.com/advanced/dylan · https://linguapress.com/advanced/stephen-hawking.htm · https://linguapress.com/advanced/henry-ford.htm · https://linguapress.com/advanced/babbage · https://test-english.com/reading/b1-b2/where-are-the-harry-potter-stars-now-reading-test/ · https://test-english.com/reading/a1/famous-peoples-first-jobs-reading-comprehension-test/

## Bundan sonra
Yeni her metinde kaynak satırı zorunlu: hangi olgu nereden. Başka bir İngilizce öğretim sitesinin metni kaynak ya da taslak olamaz.

## Karar (Mehmet, 24 Ara 02:17)
Yalnız kritik dördü gizlenir: 153, 161, 175, 176. Silinmez. 1074, 1086, 178 yayında kalır; şikâyet ya da yeni kanıt çıkarsa yeniden bakılır. Ekip yedisini de gizlemeyi önermişti.
