# 44 · Yolculuk mu, kendi seçtiği hikâye mi (26 Ara 2026, salt okuma)

Kaynak: canlı veritabanı, salt okuma. Müşteri hesapları, test ve ekip hesapları hariç, kimlikler md5. Kayıt 24 Kas – 24 Ara (TR), 477 okur; ilk hikâyesini bitiren 243.
"Hikâye açtı / bitirdi" **sunucu ilerleme kaydından** (`ReadingProgresses`), "geldi" sunucu isteği (`RequestMetrics`) ya da olay olan gün. Olay kaybı (Flutter #10) bu tabloları etkilemez. Yalnız (c) ve (e)'deki dokunma/kart sayıları olaydan.

**Sonuç:** İkinci hikâyeyi kendi seçenler yolculuğun sıradaki durağını açanlardan geride değil (ertesi gün %42'ye %34, 7 günde ortalama 2,8'e 2,3 hikâye). Fark küçük ve gruplar küçük (38 ve 84 kişi); hipotez, ders değil. Asıl kayıp ikinciyi hiç açmayan 84 kişi (%35): ertesi gün %24, 7 günde 1 hikâye. Karar kuralı sınırda: sıradaki durağı 7 günde açmayan 39 kişinin 10'u (%26) başka hikâye okudu, eşik %25. Bir kişi eksik olsa kural "dokunma" derdi.

## (a) İkinci açılan hikâyeye göre (ilk hikâyeyi bitiren 243 kişi)

| İkinci hikâye | Kişi | 2–7. günlerde gelen | Ertesi gün | 7 günde biten (ort.) | 7 günde okuma (ortanca dk) |
|---|---|---|---|---|---|
| Yolculuğun sıradaki durağı | 38 | 24 (%63) | 13 (%34) | 2,3 | 13 |
| Yolculuğun başka bir durağı (sırası gelmemiş) | 37 | 27 (%73) | 18 (%49) | 2,5 | 12 |
| Kendi seçtiği (yolculuk dışı) | 84 | 55 (%65) | 35 (%42) | 2,8 | 14 |
| Hiç açmadı | 84 | 35 (%42) | 20 (%24) | 1,0 | 4 |

"Başka bir durak": durağı raftan ya da yolculuk dışından açıp okumuş (sunucu tamamlanmayı sırasız da sayıyor, aşağıda kod bölümü).

İstekli okur etkisi, ikinciyi **aynı gün** açanlar ile **sonraki günlerde** açanlar:

| İkinci hikâye | Aynı gün: kişi · ertesi gün | Sonraki gün+: kişi · ertesi gün |
|---|---|---|
| Sıradaki durak | 24 · 9 (%38) | 14 · 4 (%29) |
| Başka durak | 22 · 12 (%55) | 15 · 6 (%40) |
| Kendi seçtiği | 57 · 17 (%30) | 27 · 18 (%67) |

Aynı gün açanlarda sıradaki durak ile kendi seçtiği aynı yerde (%38 / %30). Kendi seçenlerin üstünlüğü, ikinciyi ertesi gün ya da sonra açanlardan geliyor; o grup tanım gereği geri gelmiş okur. Yani "kendi seçmek dönüşü artırıyor" denemez.

**Seviyeye göre** (sıradaki durak · kendi seçtiği · hiç açmadı; ertesi gün):

| Seviye | Kişi | Sıradaki durak | Kendi seçtiği | Hiç açmadı |
|---|---|---|---|---|
| A1 | 101 | 20 · %25 | 43 · %47 | 33 · %18 |
| A2 | 81 | 13 · %31 | 16 · %31 | 27 · %33 |
| B1 | 58 | 5 · %80 | 24 · %42 | 22 · %18 |

A2'de 25 kişi başka durak açmış (A2'nin 1. durağı 11 Ara'da değişti, eski durakları raftan okuyanlar olabilir). A1'de kendi seçenler önde (43 kişiye 20); A1 tek seviye olarak en güçlü işaret, yine de tek veri noktası.

**Platforma göre:** iOS 160 (sıradaki 27 · %37, kendi 52 · %46, açmadı 55 · %25); Android 83 (11 · %27, 32 · %34, 29 · %21). Yön ikisinde aynı.

**#91 (25 Ara) sonrası:** kohort 24 Ara'da bitiyor; sonrası için 40 okur yok, okunmadı.

## (b) Yolculukta duran okur sonra ne yaptı

İlk yolculuk durağını bitirip sıradakini **hiç** açmayan 37 kişi:

| Sonra | Kişi |
|---|---|
| Katalogdan başka hikâye okudu | 10 (%27) |
| Geldi ama hikâye açmadı | 10 (%27) |
| Bir daha gelmedi | 17 (%46) |

## (c) İlk gün bitirip ertesi gün dönmeyenler

İlk gün hikâye bitiren 204 kişi: ertesi gün dönmeyen 137, dönen 67.

| | Dönmeyen (137) | Dönen (67) |
|---|---|---|
| Bitişten o günün son olayına (ortanca) | 3 dk (çeyrekler 1 / 3 / 11) | 6 dk (2 / 6 / 33) |
| Son olay, en sık | bitiş (16), ipucu kapatma (12), cümle çevirisi (11), "sıradaki" önerisi (10), yolculuk kartı (8), bitiş düğmesi (8) | yolculuk kartı (6), durak açıldı (6), "sıradaki" önerisi (5), bitiş düğmesi (5) |
| Bitiş saati 00–06 / 06–12 / 12–18 / 18–24 | 33 / 22 / 31 / 51 | 10 / 10 / 17 / 30 |

Dönmeyenler bitişten sonra daha kısa kalıyor (3'e 6 dk) ve bitiş ekranından ya da okuyucunun içinden çıkıyor. Dönenlerin son olayı biraz daha sık yolculuk kartı ya da açılan sonraki durak (12/67, dönmeyenlerde 8/137); sayılar küçük, hipotez. Gece 00–06 bitirenler dönmeyenlerde daha çok (33/137, dönenlerde 10/67). `screen_view` olayı az (haftada ~140), "son ekran" bu yüzden son olaydan okunuyor.

## (d) 41'in düzeltmesi: sürüm 50 ile 52+, sunucu kaydıyla

Sürüm okurun ilk olayındaki sürüm (76 okurun hiç olayı yok, dışarıda). Açma, sayfa ve bitirme sunucu ilerleme kaydından; dönüş sunucu isteğinden.

| Platform · sürüm | Kayıt | Açan | 1. sayfayı geçen | Bitiren | Aynı gün 2. | Ertesi gün | 7 gün* |
|---|---|---|---|---|---|---|---|
| iOS 50 | 197 | 148 (%75) | 124 (%84) | 125 (%84) | 55 (%44) | 69 (%35) | 105/197 (%53) |
| iOS 52+ | 48 | 38 (%79) | 32 (%84) | 30 (%79) | 16 (%53) | 9 (%19) | 12/29 (%41) |
| Android 50 | 96 | 62 (%65) | 54 (%87) | 53 (%85) | 22 (%42) | 20 (%21) | 45/96 (%47) |
| Android 52+ | 52 | 34 (%65) | 25 (%74) | 22 (%65) | 5 (%23) | 8 (%15) | 13/28 (%46) |

\* 7 gün yalnız 18 Ara'ya kadar kaydolanlarla (pencere dolmuş).

41'deki düşüşün ilk yarısı olay kaybıydı: sunucu kaydıyla iOS 52+ okurları 50 kadar açıyor, geçiyor ve bitiriyor (%84 / %84). **Ertesi gün dönüş düşüşü gerçek:** iOS %35 → %19, Android %21 → %15. Android 52+'da 1. sayfayı geçme ve bitirme de düşük (%74, %65). Dikkat: 50 kohortu 24 Kas – 12 Ara, 52+ 7 Ara sonrası; sürüm ile dönem birlikte değişiyor, ayrılamıyor.

## (e) Sırayı değiştirme ihtiyacı

Yolculuk durağını bitirip sıradaki durağı olan 79 kişi; sıradakini 7 günde açmayan 39.

| 39 kişiden | Kişi |
|---|---|
| 7 günde başka (yolculuk dışı) hikâye okudu | 10 (%26) |
| Yolculuk sayfasında sırası gelmemiş durağa dokundu (`is_current=false`) | 13 (%33) |
| Büyük kartı 2+ ayrı günde görüp açmadı | 5 (%13); bunlardan raftan okuyan 1 |

**Karar kuralı:** en az dörtte biri başka hikâye okuyorsa sıra serbest bırakılır. 10/39 = %26 → kural "serbest bırak" diyor, ama sınırda (9 olsaydı %23). Sırası gelmemiş durağa dokunan 13 kişi ayrı bir işaret: kapalı durağa basıp "sırası gelmedi" cevabı alıyorlar.

### Kod: dört durak herhangi sırayla açılsa sunucuda ne değişir

Okunan: `Services/Journey/JourneyService.cs`, `Services/Avatar/ReaderAvatar.cs` (master 98592da8). Kodlanmadı.

- **Tamamlanma zaten sırasız.** Durak "bitti" sayımı okurun bitirdiği metinlerin kümesinden (`completed.Contains`). Yolculuk dört metin de bitince kapanıyor (`CurrentJourneyAsync`), sıra aranmıyor. Raftan okunan durak bugün de bitmiş sayılıyor; (a)'daki "başka durak" 37 kişi bu yoldan.
- **Kilit tek yerde.** `BuildView` ilk bitmemiş durağı "sıradaki" yapar, gerisi `Upcoming`. `OpenStopAsync` `Upcoming` için `NotCurrentStop` döner. Serbest sıra için: başlangıç yolculuğunda, ücretsiz durakta `Upcoming` da `OpenWithoutAllowanceAsync` ile açılır. Günlük hak harcamaz (bugünkü kural).
- **Gözlük ve aşama sayıyla.** `GlassesJourneyIdsAsync` "yolculuktan en az 2 durak bitmiş" diye sayıyor, hangi 2 olduğuna bakmıyor. `FinishedJourneyIdsAsync` "hepsi bitmiş". Sunucu tarafı sıra değişince doğru kalır.
- **Uygulamada değişmesi gerekenler.** Yol sayfasındaki ortadaki kutu, "2. durak bitti mi"ye bakıyor (`journeyBoxes`, #58). "2 durak bitti mi"ye çevrilmeli. "Sıradaki" büyük kart ilk bitmemiş durakta kalır. Bitiş ekranındaki yürüyüş "bitirilen → sıradaki"yi konumla çiziyor, sırasız okumada geriye yürüyebilir.
- **Değişmeyen:** ücretli yolculuklar (Premium kilidi ve günlük hak) aynen kalır. Yalnız başlangıç yolculuğunun ücretsiz durakları.

## İtirazlar
- *Kendi seçenler zaten istekli okur:* kabul. Aynı gün açanlara bakınca fark kalkıyor, tabloda ayrı.
- *Eşik sınırda:* kabul. %26 tek ölçüm. Karar ekipte; serbest bırakılırsa ölçüm aynı tabloyla 2 hafta sonra tekrar.
