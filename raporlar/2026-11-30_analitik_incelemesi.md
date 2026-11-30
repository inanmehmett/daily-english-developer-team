# Analitik incelemesi · 30 Kasım 2026 akşam

**İsteyen:** Mehmet (20:13, "mobil ekip sistem analitiklerini incelesin") · **Hazırlayan:** Nate Gümüş (veri), Sean Büyüt (satış hunisi), Steve Sağlam (ölçüm); itiraz Nassim Talip · **Yöntem:** veri okuma, tek geçiş (README kuralı); koddan doğrulama.
**Kaynaklar:** Google Analytics (mülk 515391109, "Son 28 gün" = 2–29 Kas; veri 11 Kas'tan beri akıyor, yani fiilen 19 gün) · Play Console kontrol paneli (son 28 gün) · editörün sabah sayımı (canlı veritabanı, 30 Kas 02:40) · uygulama kodu (`Projects/github/Flutter`, son işleme 22 Kas).
**Ek (21:00):** Mehmet oturum açtı, App Store Connect okundu (bölüm 3b).

**Önemli sınır:** GA **testçi ve geliştirici hesaplarını ayıramıyor.** GA'daki 546 kullanıcı içinde onlar da var. Karar için müşteri sayıları editörün veritabanı sayımından alınır; GA burada yalnız **oran ve yön** için kullanıldı.

## Sonuç
1. **Huni çalışıyor, en büyük kayıp ödeme ekranında.** Ödeme ekranını görenlerin %17'si satın almaya basıyor, %7'si tamamlıyor. Okuma tarafı sağlıklı: metne başlayanların üçte ikisi bitiriyor.
2. **Gerçek bir hata bulundu:** metni bitiren her 3 kişiden 1'ine "sıradaki metin" kartı **hiç çizilmiyor** (61 kullanıcı). Kod, kart açılırken katalog bellekte değilse öneriyi atlıyor ve kataloğu yüklemeyi de denemiyor. Düzeltme ucuz; ikinci metne geçişi doğrudan etkiler. **Ekip kararı: düzeltilsin** (iş tanımı aşağıda).
3. **Android'de iki uyarı işareti:** Play'de son 28 günde 173 edinme var ama yalnız 99 ilk açılış (%57). Yüklemelerin %43'ü hiç açılmamış görünüyor. Bu bir **hipotez**: iki sayı Play'in kendi tanımları, aynı kişiyi saymıyor olabilirler. Editör kaynak bazında bakacak.
4. **Ölçüm sağlam, üç küçük kusur var:** ses dinleme yalnız 1.0.4'ten beri sayılıyor; aynı dokunuşa iki farklı olay adı gidiyor; GA testçiyi ayıramıyor. Hiçbiri kararı bozmuyor.

## 1. Huni (GA, kullanıcı; testçiler dahil, oran için)
| Adım | Olay | Kullanıcı | Önceki adıma göre |
|---|---|---|---|
| Uygulamayı ilk açtı | `first_open` | 400 | – |
| Tanıtıma başladı | `onboarding_started` | 365 | %91 |
| Tanıtımı bitirdi | `onboarding_completed` | 288 | **%79** |
| Okumaya başladı | `reading_started` | 288 | %100 (tanıtıma göre) · ilk açılışa göre %72 |
| Metni bitirdi | `reading_completed` | 186 | %65 |
| Quiz bitirdi | `quiz_completed` | 145 | %78 |
| Ödeme ekranını gördü | `paywall_shown` | 218 | – (huninin her yerinden) |
| Satın almaya bastı | `purchase_started` | 37 | **%17** |
| Satın alma tamamlandı | `purchase_completed` | 15 | %41 |

- **Okumaya başlama %72:** editörün veritabanından bulduğu %74 ile tutarlı (11–25 Kas, müşteri). İki kaynak aynı şeyi söylüyor.
- **Tanıtımda kayıp 77 kişi (%21):** hangi adımda olduğu GA'da görünmüyor (`onboarding_step` olayının adım parametresi raporda tanımlı değil). Editör veritabanından bakacak. Onboarding'e yeni soru ya da ekran eklemek yasak (Mehmet); buradan çıkacak iş en çok **mevcut bir adımın sadeleştirilmesi** olur.
- **Ödeme ekranı:** 218 kişi gördü, 37 kişi satın almaya bastı. 6 kişi işlemi kendisi iptal etti. **1 kişi 3 kez denedi ve başarısız oldu** (`purchase_failed` 3 olay, 1 kullanıcı). Kodda üç hata türü var: mağaza hazır değil, mağaza hatası, makbuz yok. Hangisi olduğuna editör bakacak; müşteriyse kaybedilmiş bir satış.
- **Bugünkü ödeyen müşteri 6**, hepsi iOS (sabah sayımı). GA'da `app_store_subscription_convert` 3 kez, ₺2.999,97: üç yıllık deneme ücrete dönmüş, sayımla tutarlı.

## 2. "Sıradaki metin" kartı çizilmiyor (kod doğrulandı)
| Olay | Kullanıcı |
|---|---|
| `next_reading_shown` (kart gösterildi) | 197 |
| `next_reading_tapped` (karta dokundu) | 72 (gösterilenlerin %37'si) |
| **`next_reading_skipped_no_catalog` (kart çizilmedi)** | **61** |

- **Kod:** `lib/features/reader/presentation/widgets/next_reading_card.dart:68-73` · `book_list_view_model.dart:371-373`. Kart açılırken `hasCatalog` yanlışsa öneri hiç aranmıyor ve kart yerine boşluk kalıyor. Kod yorumu da bunu açıkça söylüyor: "yükleme TETİKLEMEZ".
- **Neden önemli:** kart, ikinci metne geçişin ana kapısı; gösterildiğinde %37 dokunuyor. Kartı görmeyen 61 kişiden aynı oranla ~22 kişi daha ikinci metne geçebilirdi. Bu bir **tahmin**: kartı görmeyenler görenlerden farklı kişiler olabilir.
- **Olası sebep (hipotez):** okur ana sayfayı hiç görmeden, tanıtımdan doğrudan ilk metne geçiyorsa katalog yüklenmemiş oluyor. Yani en çok **ilk metni** bitiren yeni kullanıcıyı etkiliyor, en pahalı ana. Olayın `surface` parametresi bunu gösterir; editör bakacak.
- **Karar (ekip, 30 Kas):** düzeltilir. Kart açılınca katalog bellekte değilse yüklensin; yüklenene kadar kartın yeri küçük bir bekleme göstergesi olsun; yükleme başarısızsa bugünkü gibi atlansın ve sayılsın. Ölçüm: `next_reading_skipped_no_catalog / (shown + skipped)` bugün %24, hedef %5'in altı; ikinci metne başlama oranı ayrıca izlenir.

## 3. Android
| Play Console, son 28 gün | Değer | Önceki 28 güne göre |
|---|---|---|
| Cihaz edinme | 173 | +%226 |
| Cihaz ilk açılışı | 99 | +%136 |
| Aylık etkin cihaz | 142 | +%178 |
| Ortalama puan | 4,80 | −0,20 |
| Gelir | yok | – |
| Üretim sürümü | 26 Kas, %100 dağıtım | derleme 50 tam yayında (Play doğruladı) |

- **Edinme ile ilk açılış farkı (173 / 99):** yüklemelerin %43'ü açılmamış görünüyor. Play bu iki sayıyı farklı tanımlarla sayıyor: edinme, mağazadan yükleme; ilk açılış, uygulamanın açılıp Play'e bildirmesi. Yine de fark büyük. Kaynak bazında bakılmalı: Instagram'dan gelenler (bio 66, hikâye 43) bu farkın içinde mi? Doğrulanırsa Instagram ekibini de ilgilendirir.
- **`app_remove` (yalnız Android'de var): 59 kullanıcı, 28 günde.** Testçilerin yeniden kurmaları da bunun içinde. Müşteri sayısı editörden.
- Puan 4,80: düşüş 0,20 ama yorum sayısı az, tek bir yorum bunu yapar. Hipotez değil, gürültü.

## 3b. iOS (App Store Connect, son 30 gün; veri 28 Kas'a kadar)
| Gösterge | Değer |
|---|---|
| İlk indirme | 367 (yeniden indirme 7) |
| Gösterim / ürün sayfası görüntüleme | 7.280 / 1.040 |
| Dönüşüm oranı (Apple tanımı) | %7,06 |
| İndirmeden ödemeye, 1. gün / 7. gün | %0,3 / %1,24 (35. gün: veri yetersiz) |
| Etkin plan / ücretli plan | 11 / 5 (veritabanında 29 Kas itibarıyla 6 ödeyen; Apple bir gün geriden geliyor) |
| Gelir | 37 $ |
| Elde tutma | "yeterli veri yok" (yalnız izin veren kullanıcılar) |

- **iOS indirmesi Android'in iki katından fazla** (367 / 173). Bütün ödeyenler de iOS'ta. Satış ve ödeme ekranı kararları önce iOS verisine bakmalı.
- Ürün sayfasını görenlerin yaklaşık üçte biri indiriyor (367 / 1.040). Sayfa iyi çalışıyor; dar boğaz gösterim (7.280'in yalnız %14'ü sayfaya giriyor), yani arama ve öne çıkma.

## 4. Ölçümün kendisi
| Konu | Durum | Etki |
|---|---|---|
| GA testçiyi ayıramıyor | 546 GA kullanıcısı / editörün sayımında 277 okuyan müşteri | GA yalnız oran için; sayılar veritabanından |
| Ses dinleme (`audio_listened`) | yalnız 1.0.4'ten beri (15 Kas düzeltmesi), 40 kullanıcı | Sesin etkisi GA'dan ölçülemez; veritabanında 209 müşteri sesi kullanmış (%75) |
| Aynı dokunuşa iki olay | `cta_clicked` = `purchase_started` (70/37), `offer_selected` = `plan_selected` (57/22) | Kasıtlı (iki yüzey adı); hunide yalnız birini kullanmalı. Silmeye gerek yok |
| `onboarding_step` adım parametresi | GA'da özel boyut olarak tanımlı değil | Tanıtım kaybı GA'dan okunamıyor. Tanımlamak GA ayarı (Mehmet'in hesabı); şimdilik veritabanı yeter |
| Uygulama içi yorum isteği | `store_review_requested` 1 kez | Yeni canlıda; bir hafta sonra bakılır |
| Bildirim | 100 kullanıcıya ulaştı, 27'si açtı (`notification_open`) | Kişi bazında %27; `copy_v4` ile karşılaştırma ayrı raporda |

## Editöre giden işler (kuyruk 20)
Kuyrukta. Özet: (1) tanıtımda hangi adımda kaybediliyor (müşteri, veritabanı) · (2) `next_reading_skipped_no_catalog` hangi yüzeyde, kaçı ilk metin · (3) 3 kez başarısız olan satın alma: hata kodu, müşteri mi · (4) Play'de açılmayan yüklemeler kaynak bazında · (5) "sıradaki metin" düzeltmesi (kod, sonraki derlemeye).

## İtirazlar
| İtiraz | Kim | Sonuç |
|---|---|---|
| GA testçileri sayıyor, oranlar da kayar | Nassim | Kısmen kabul: testçiler her adımı geçme eğiliminde, yani oranlar **iyimser**. Ödeme ekranındaki %17 gerçekte daha düşük olabilir. Kesin oran veritabanından |
| "Sıradaki metin" için yeni derleme gerekir, bu hafta dolu | Kent | Kabul: iş tanımı hazır, derleme Mehmet'in takviminde. Kod küçük; iki okuyucu düzeltmesiyle aynı derlemeye girer |
| Ödeme ekranındaki düşük oran fiyat sorunu mu, zaman sorunu mu | Sean | Açık: 218 kişinin ödeme ekranını **nerede** gördüğü (`surface`) bilinmeden karar yok. Yeni yıl teklifi kararı (10 Ara) bu veriyle verilir |

## Editör cevapları (kuyruk 20; 30 Kas gece, canlı veritabanı, salt okuma)
Kaynak `UserEvents`, 11 Kasım'dan beri. "Müşteri" = `AccountKind = customer` (488 hesap); testçi, geliştirici ve promosyon hesapları hariç. Sayılar kişi sayısıdır.

**20.1 Tanıtım kaybı.** Müşterilerde tanıtım neredeyse kayıpsız. GA'daki %21 kayıp büyük ölçüde testçi ve ölçüm farkından geliyor.

| | Başlayan | 1. adım | 11. adım | 15. adım | Bitiren |
|---|---|---|---|---|---|
| iOS | 170 | 162 | 168 | 168 | **167 (%98)** |
| Android | 93 | 88 | 85 | 86 | **85 (%91)** |

- Gerçek kayıp başta: başlayan ama 1. adım olayı gelmeyen kişiler (iOS 8, Android 5).
- Android'de 5. ve 7. adım arasında 4 kişi daha bırakıyor.
- 6. ve 12. adım koşullu ekranlar (iOS'ta 5 ve 43 kişi görüyor), kayıp sayılmaz.
- 16. adım olayı bitirenlerden daha az kişide var (iOS 124 / 167). Son adım olayı her zaman gönderilmiyor; ölçüm açığı, kayıp değil.

**20.2 `next_reading_skipped_no_catalog`.**
- Müşterilerde 87 olay, 85 kişi. **Hepsi `placement_result` yüzeyinde**, yani tanıtımdaki seviye ölçümünün sonuç ekranında. Bitiş sahnesinde, quiz sonucunda ve kelime quizinde hiç yok.
- Kişinin ilk bitirdiği metinden sonraki 10 dakikada gelen olay: 0.
- Sonuç ekranında katalog henüz yüklenmemiş oluyor ve kart çizilmiyor. Aynı ekranda ana düğme okuru zaten başlangıç yolculuğunun ilk metnine götürüyor (`level_measure_view.dart:975`).
- **20.6'daki kod işi iptal edildi** (editörün kararı; Mehmet 1 Aralık'ta kararı editöre bıraktı). Gerekçeler:
  - Ölçüm sonucunda ana düğme okuru zaten başlangıç yolculuğunun ilk metnine götürüyor; bir öneri kartı tanıtımın son adımında okuru iki yöne çeker.
  - Metin bitişinde kartın atlandığı durum yok.
  - "Atlanma oranı %24" hedefi ölçüm sonucu yüzeyini de saydığı için yanıltıcıydı. Bundan sonra `placement_result` yüzeyi bu ölçüden çıkarılır.
  - Bitiş sahnesinde atlanma görülürse iş yeniden açılır.

**20.3 Başarısız satın alma.** `purchase_failed` olayı veritabanına yazılmıyor, yalnız GA'da var. GA'dan okunacak; bu oturumda tarayıcı aracı yok. Bekliyor.

**20.4 Ödeme ekranı nerede görülüyor.** Müşterilerde `paywall_impression`:

| Tetikleyici | Gösterim | Kişi |
|---|---|---|
| Kilitli dizi bölümü | 683 | 98 |
| Kilitli kitap | 443 | 140 |
| Seviye yolculuğu | 32 | 16 |

- Tanıtım sonunda ve limit dolunca gösterilen ödeme ekranı bu tabloda yok; bu olay o yüzeylerde yazılmıyor.
- `purchase_started` da yalnız GA'da; yüzeye göre satın almaya geçme oranı GA'dan okunacak.

**20.5 Android'de açılmayan yüklemeler.** Play Console'dan okunur; bu oturumda tarayıcı aracı yok. Bekliyor.
