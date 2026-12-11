# Günün Quizi "bitti" ekranı incelemesi (11 Ara 2026, Mehmet'in cihazı 22:04)
**İsteyen:** Mehmet, 22:20: "Şu ekranı kontrol et, iyi mi? UI ve UX sorumluları devreye girsin." Görüntü: `veri_2026-12-11_quiz_sonuc/mehmet_cihaz_2204.png`.
**Kod:** `features/quiz/presentation/widgets/daily_quiz_landing.dart`, `daily_quiz_missed_sheet.dart`, `data/daily_quiz_store.dart`. **Kadro:** Don (akış), Dieter (görünüm), BJ (his), Tomris (Türkçe), Nassim (itiraz), Kent (takvim).

## Genel hüküm
İskelet iyi: büyük sonuç, 10 parçalı desen (yanlış soluk), bekleme süresi, kaçırılan kelimeye giden bağlantı, haftalık şerit, alıştırma. Sade ve uygulamanın diliyle aynı. Ama altı sorun var; ikisi büyük.

## Bulgular
| # | Kim | Bulgu | Öneri | Sürüm |
|---|---|---|---|---|
| 1 | Don | **İki ayrı "seri".** Buradaki "1 günlük seri", telefonda tutulan **quiz serisi** (`daily_quiz_store.dart` `streak()`); profil kartındaki seri ise sunucudaki **okuma serisi**. Aynı kelime, farklı sayı. Telefon değişince ya da uygulama silinince quiz serisi sıfırlanır. Yeni bildirimdeki "Quizde {n}. gün" de sunucuda bu veri olmadan yazılamaz. | Etiket "Quiz serisi · 1 gün" olur (okuma serisiyle karışmaz). Quiz serisi sunucuya da yazılır (bildirim ve cihaz değişimi için). | Etiket 51; sunucu 52 |
| 2 | Dieter | **Hiyerarşi ters.** Ekranın en baskın öğesi "Sonucu paylaş" (30 günde 20 paylaşım). Quizin öğretici tarafı, kaçırılan kelime, küçük turuncu bir bağlantı ve kelimenin kendisi görünmüyor. | "Yeni tanıştığın 1 kelime ›" satırı kelimeyi gösteren bir satıra döner: "**overgrown** · yeni tanıştığın kelime ›" (birden çoksa ilk kelime + "ve 2 kelime daha"). Paylaş ana düğme olarak kalır (Instagram'daki günlük quiz geleneği). 10/10'da satır çıkmaz. | 52 |
| 3 | Dieter | **Kontrast düşük.** Tarih, "Yeni quiz…", gün adları ve "Sınırsız tur…" açık gri, krem zeminde (İ3'teki sorunla aynı). | `textSecondaryStrong`. | 51 |
| 4 | Tomris | **"1sa 56dk sonra"** kısaltması okunmuyor, konuşma dili değil. | "Yeni quiz gece yarısı" (saat 20'den sonra), gündüz "Yeni quiz 9 saat sonra" (tam saat). | 51 |
| 5 | Don | **Numara yok.** Ana sayfa kartı "Günün Quizi #72", yeni bildirim "Günün quizi #73" diyor; bu ekranda numara yok. | Başlık altı: "#72 · 11 Aralık Cuma". | 51 |
| 6 | Dieter | **Denge.** Şerit ile "Alıştırma" arasında büyük boşluk; alıştırma sayfanın dibine itilmiş, gözden kaçıyor. | Alıştırma şeridin hemen altına; boşluk ekranın sonuna. | 51 |
| 7 | BJ | **9/10 ile 3/10 aynı his.** "Bugünkü quiz tamam" her sonuçta aynı; desen ve sayı ekrana hazır geliyor. | Söylemeden: ekran açılınca desen parça parça dolar (sol→sağ, 60 ms arayla, yanlış parça soluk kalır), sayı 0'dan sonuca sayar; 10/10'da son parçada hafif titreşim. Metin aynı. Hareketi azalt açıksa hazır gelir. | 52 |

## İtirazlar
- **Nassim (2):** Kelimeyi bitti ekranında göstermek, kişiye "bilemediğin kelime" diye yanlışını yüzüne vurmak mı? **Kabul edilmedi:** satırın dili "yeni tanıştığın" (zaten kullanılan, olumlu çerçeve); kelime yanlış değil, yeni.
- **Nassim (7):** Kutlama ekranındaki gibi hareket her gün tekrar eder. **Kabul:** toplam ≤800 ms, dokununca atlanır.
- **Nassim (1):** İki seriyi birleştirmek daha temiz değil mi? **Kabul edilmedi:** quiz zaten okuma serisini taşıyor (Mehmet'in kararı); quiz serisi ayrıca sırf quiz için gelenlerin ritüeli. İkisi ayrı kalır, adları ayrılır.

## Takvim (Kent)
3, 4, 5, 6 ve 1'in etiketi metin/yerleşim değişikliği, 13 Ara kesimine sığar. 1'in sunucu tarafı, 2 ve 7 sürüm 52.

## Ek: UI değerlendirmesi (Dieter, Mehmet 22:26: "UI açısından nasıl değerlendirirsin?") — 10 üzerinden 7
**İyi:** sonuç tipografisi (dev "9", soluk "/10"); 10 parçalı desen; sola yaslı tek kolon; az öğe; uygulamanın renkleri.
**Zayıf:**
1. Turuncu dört işte (desen, bağlantı, ana düğme, şerit işaretleri): göz nereye bakacağını bilmiyor. Ana düğme ve bağlantı aynı turuncu, yarışıyor.
2. Ana düğme ekranın en ağır öğesi, sonuçtan daha ağır; 56 pt dolu turuncu kapsül, asıl haber (9/10) ikinci planda kalıyor.
3. Üç gri satır art arda (tarih, "Bugünkü quiz tamam", "Yeni quiz…"); hepsi aynı ağırlıkta, hiyerarşi yok.
4. Dikey ritim düzensiz: tarih ile skor arası çok açık, skor bloğu sıkışık, şeritten sonra boşluk.
5. Haftalık şerit daireleri (45 pt) sonuç kadar iri; ikincil bilgi birincil gibi duruyor.
6. "Günün Quizi" başlığı ve sonuç aynı bloğu paylaşıyor; ekranın üst yarısı tek blok, alt yarısı dağınık.
**Öneri (sürüm 52, görsel taslak istenirse çizilir):** turuncu yalnız desende ve şerit işaretinde; ana düğme çerçeveli ya da ince; bağlantı satırı kelimeyi gösteren sakin bir satır; üç gri satır ikiye iner ("#72 · 11 Aralık" ve "Yeni quiz gece yarısı"); şerit daireleri 32 pt; 8 pt'lik ritim (24/32/48).
