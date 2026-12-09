# Tutunma ölçümleri (Kuyruk 45.1–45.5), 10 Ara 2026

Salt okuma. Dönem: 9 Kas – 8 Ara 2026 (TR günü), yalnız müşteri hesapları, her tablo platforma göre. Veri çekimi: 9 Ara akşamı. 45.6 ve 45.7 yapılmadı. Kişisel veri yok; yalnız toplamlar.

## Sonuç

1. **İlk gün metin bitirmek en güçlü işaret.** İlk yerel günde en az bir metin bitiren 275 hesabın 1. gün dönüşü **%34,2** (94/275); bitirmeyen 272 hesapta **%16,5** (45/272). Fark 17,7 puan (yaklaşık ±7 puan güven aralığı), iki platformda da aynı yönde. 7. günde fark küçük ve belirsiz: **%10,4 (20/192) ile %6,6 (12/183)**; 3,8 puan fark güven aralığının (±5,6) içinde.
2. **İlk açılan metni %69,0 bitiriyor** (300/435). iOS %72,5, Android %62,2. Seviye düştükçe oran düşüyor: A1 %73,4, A2 %67,6, B1 %62,0. 1. duraklar: 124 (A1) %78,7, 1037 (A2) %67,4, 1032 (B1) %73,9. Bırakan 135 kişinin 69'unda ilerleme kaydı var; bunların 52'si **1. sayfada** kalmış (%75).
3. **Bildirim izni platforma göre çok farklı.** Dönem hesaplarında iOS: izin var %41,3, yok %2,0, bilinmiyor %56,7. Android: var %13,9, **yok %55,9**, bilinmiyor %30,2. **Paylaşılan bildirim adresi hatası sürüyor:** 42 adres / 98 hesap (2 Ara: 44/102); müşteri hesaplarında 46 hesap.
4. **Onboarding ödeme ekranını kapatanların %81,7'si aynı açılışta okumaya geçti** (152/186); **%9,1'i (17) okumadan çıktı**. Android'de çıkan %16,1 (10/62), iOS'ta %5,6 (7/124). "Kapat" ile çıkanlar (%75,3 okudu) "ücretsiz devam" ile çıkanlardan (%87,1) daha az okuyor.
5. **Kelime bakma:** metin başına kişi başı bitirenlerde ortalama **21,6** (ortanca 13), bırakanlarda **4,8** (ortanca 1). Toplantıdaki "okuma başına ~12" iki grubun karışımı; sorun "çok bakıp bırakma" değil, bırakanlar neredeyse hiç bakmadan çıkıyor.

Veri uyarıları (ayrıntı aşağıda): olay hattı olayların ~%20–25'ini kaybetti (`2026-12-09_analitik_firebase_karsilastirma.md`); oranlar geçerli kabul edilir, sayımlar düşüktür. Bitirmeyi olaydan değil, sunucuda yazılan `ReadingProgresses`'ten de aldım (aşağıda). n < 5 olan hücreler "hipotez" işaretli.

## Tanımlar (seçtiklerim)

- **Müşteri:** `Users.AccountKind` boş ya da `customer` (`AnalyticsScope` ile aynı; developer, tester, promo dışarıda). Platform: `Users.SignupPlatform` (ios / android; müşteride boş ya da web yok).
- **Kohort:** dönemde açılan müşteri hesapları: **558** (Android 202, iOS 356).
- **Yerel gün ve dönüş:** panelin `RetentionCalculator` tanımı, aynen: gün = `CreatedAt + 180 dk` (varsayılan TR; profil ofseti kullanılmaz, kohortun 67'sinde ofset 180'den farklı), "1. gün / 7. gün döndü" = kayıt gününden tam 1 / 7 gün sonraki yerel günde **herhangi bir** etkinlik (`UserEvents`, `PaywallAnalyticsEvents` veya `ReadingActivityDaily`); hiç etkinliği olmayan hesap kohorttan düşer (558 → **547**); payda yalnız o ufku görmüş hesaplar (7. gün için 375). Panelin bugünkü D1 %21,7–25,2 ve D7 %7,1–8,5 aralığıyla uyumlu: burada genel D1 %25,4, D7 %8,5.
- **Metin açıldı:** `reading_started` olayı **ya da** `ReadingProgresses` satırı (ilk zaman). **Bitirdi:** `reading_completed` olayı **ya da** `ReadingProgresses.IsCompleted`. Sebep: olay hattı kayıplı; yalnız olayla bitiren 247 hesap, birleşimle 318 (kohortun ilk metin analizinde bu fark bitirme oranını ~%60'tan %69'a çıkarıyor, panel/toplantıdaki "%60" yalnız olaya dayanıyordu).
- **İlk açılan metin:** hesabın en erken açtığı metin. **Seviye:** `ReadingTexts.TextLevel` 1=A1, 2=A2, 3=B1. 1. duraklar `Journeys`/`JourneyStops`'tan: starter-a1 → 124, starter-a2 → 1037, starter-b1 → 1032.
- **Onboarding ödeme ekranı:** `paywall_shown/paywall_dismissed` `UserEvents`'te **yok** (0 satır). Ödeme olayları `PaywallAnalyticsEvents`'te ve orada kapatma olayı yok (onboarding tetiği: 333 gösterim). Onboarding ekranının kapatması `UserEvents`'te `user_action` içinde: `action=offer_dismissed`, `moment=onboarding_end`, `via=close | free_path`. Bunu kullandım.

## 45.1 İlk açılan metni bitirme

İlk metni açan 435 hesap (Android 148, iOS 287).

| Seviye | Platform | Başlayan | Bitiren | Oran |
|---|---|---|---|---|
| A1 | Android | 63 | 43 | %68,3 |
| A1 | iOS | 121 | 92 | %76,0 |
| A1 | Toplam | 184 | 135 | %73,4 |
| A2 | Android | 67 | 41 | %61,2 |
| A2 | iOS | 112 | 80 | %71,4 |
| A2 | Toplam | 179 | 121 | %67,6 |
| B1 | Android | 18 | 8 | %44,4 |
| B1 | iOS | 53 | 36 | %67,9 |
| B1 | Toplam | 71 | 44 | %62,0 |
| C1+ (L6) | iOS | 1 | 0 | hipotez (n=1) |
| **Hepsi** | Android | 148 | 92 | %62,2 |
| **Hepsi** | iOS | 287 | 208 | %72,5 |
| **Hepsi** | Toplam | 435 | 300 | %69,0 |

**1. durak metinleri.** Önce "ilk açılan metni bu olanlar", sonra "bu metni hiç açan":

| Metin | Platform | İlk metin: başlayan / bitiren / oran | Hiç açan: açan / bitiren / oran |
|---|---|---|---|
| 124 First Ramadan in London (A1 durak 1) | Android | 23 / 17 / %73,9 | 40 / 31 / %77,5 |
| | iOS | 52 / 42 / %80,8 | 82 / 67 / %81,7 |
| | Toplam | 75 / 59 / %78,7 | 122 / 98 / %80,3 |
| 1037 Eiffel (A2 durak 1) | Android | 18 / 11 / %61,1 | 29 / 22 / %75,9 |
| | iOS | 28 / 20 / %71,4 | 48 / 32 / %66,7 |
| | Toplam | 46 / 31 / %67,4 | 77 / 54 / %70,1 |
| 1032 Egypt (B1 durak 1) | Android | 8 / 5 / %62,5 | 12 / 8 / %66,7 |
| | iOS | 15 / 12 / %80,0 | 25 / 18 / %72,0 |
| | Toplam | 23 / 17 / %73,9 | 37 / 26 / %70,3 |

Küçük gruplar (n < 20) oynak; 1032 Android (n=8) ve 1037 Android ilk metin (n=18) yorum için zayıf. Bitirme oranının yolculuk 1. durağında (%67–79) genel ilk metinden (%69) belirgin farkı yok.

**Bırakanın kaldığı sayfa.** Tam istenen ölçü (`reading_active` sayfası ÷ toplam sayfa) **ölçülemiyor**: `reading_active` yükünde yalnız `readingTextId` ve `durationMs` var, sayfa alanı yok (ne `reading_started` ne `reading_completed`'ta da). Vekil olarak sunucu tarafındaki `ReadingProgresses.CurrentPage / TotalPages` kullandım (sayfa 1'den başlar). Sınır: bırakan 135 kişinin yalnız **69'unda** ilerleme satırı var; 66'sında yok (satır sayfa değişince ya da okuyucu kapanınca yazılıyor olabilir; "1. sayfa" kaydı gerçekte "hiç kaydedilmedi" olabilir).

| Platform | Bırakan | İlerleme kaydı olan | 1. sayfada kalan | 2. sayfadan %50'ye kadar | %50 üstü, son sayfa değil | Son sayfada kalan | Ort. kalınan oran |
|---|---|---|---|---|---|---|---|
| Android | 56 | 29 | 17 | 5 | 7 | 0 | %47,0 |
| iOS | 79 | 40 | 35 | 3 | 2 | 0 | %39,0 |
| Toplam | 135 | 69 | 52 | 8 | 9 | 0 | %42,4 |

- Seviyeye göre (kayıt olan 69): A1 26 kişi (19'u 1. sayfada), A2 27 (22), B1 15 (10), C1+ 1 (hipotez). Metinler ortalama 3,0–3,4 sayfa.
- Son sayfaya gelip bitirmeyen: 0 (kayıtlı olanlarda). Yani bırakma ağırlıkla başta; son sayfa bırakma yok.
- Ek vekil: bırakanın bu metindeki toplam `reading_active` süresi ortancası **51 sn** (Android 64, iOS 42); 25 bırakanın hiç `reading_active` olayı yok (olay kaybı ya da çok erken çıkış).
- **Öneri (kod, bu işin dışı):** `reading_active` yüküne `page` ve `totalPages` eklensin; bırakma için çıkışta tek olay (`reading_exit`: metin, sayfa, toplam sayfa, süre). O zamana kadar bu tablodaki sayfa 1 payı (%75) kesin sayı değil, üst sınır.

## 45.2 İlk gün bitirme ve dönüş (ana soru)

Kohort 547 hesap. "İlk gün" = kayıt günü yerel (TR) takvim günü; "bitirdi" = o günde `reading_completed` ya da `ReadingProgresses.CompletedAt`.

| Grup | Platform | n | 1. gün uygun | 1. gün dönen | 1. gün % | 7. gün uygun | 7. gün dönen | 7. gün % |
|---|---|---|---|---|---|---|---|---|
| İlk gün bitirdi | Android | 83 | 83 | 31 | %37,3 | 55 | 7 | %12,7 |
| İlk gün bitirdi | iOS | 192 | 192 | 63 | %32,8 | 137 | 13 | %9,5 |
| **İlk gün bitirdi** | **Toplam** | **275** | 275 | 94 | **%34,2** | 192 | 20 | **%10,4** |
| İlk gün bitirmedi | Android | 112 | 112 | 12 | %10,7 | 77 | 5 | %6,5 |
| İlk gün bitirmedi | iOS | 160 | 160 | 33 | %20,6 | 106 | 7 | %6,6 |
| **İlk gün bitirmedi** | **Toplam** | **272** | 272 | 45 | **%16,5** | 183 | 12 | **%6,6** |
| Hepsi | Android | 195 | 195 | 43 | %22,1 | 132 | 12 | %9,1 |
| Hepsi | iOS | 352 | 352 | 96 | %27,3 | 243 | 20 | %8,2 |
| Hepsi | Toplam | 547 | 547 | 139 | %25,4 | 375 | 32 | %8,5 |

"Bitirmedi" grubunun içi:

| Alt grup | Platform | n | 1. gün | 1. gün % | 7. gün uygun | 7. gün dönen | 7. gün % |
|---|---|---|---|---|---|---|---|
| Metin açtı, bitirmedi | Android | 51 | 7 | %13,7 | 35 | 4 | %11,4 (hipotez, n=4) |
| Metin açtı, bitirmedi | iOS | 71 | 17 | %23,9 | 52 | 4 | %7,7 (hipotez, n=4) |
| Metin açtı, bitirmedi | Toplam | 122 | 24 | %19,7 | 87 | 8 | %9,2 |
| İlk gün hiç metin açmadı | Android | 61 | 5 | %8,2 | 42 | 1 | %2,4 (hipotez, n=1) |
| İlk gün hiç metin açmadı | iOS | 89 | 16 | %18,0 | 54 | 3 | %5,6 (hipotez, n=3) |
| İlk gün hiç metin açmadı | Toplam | 150 | 21 | %14,0 | 96 | 4 | %4,2 (hipotez, n=4) |

Yorum:
- 1. günde bitirenle bitirmeyen arasında 2,1 kat fark (%34,2 / %16,5); Android'de 3,5 kat (%37,3 / %10,7), iOS'ta 1,6 kat (%32,8 / %20,6). Basamak da var: hiç açmayan %14,0, açıp bırakan %19,7, bitiren %34,2.
- 7. günde fark küçük (%10,4 / %6,6) ve istatistik olarak belirsiz; 7. gün dönen sayıları çok az (32 kişi toplam).
- **Nedensellik kanıtlanmadı:** ilk gün bitirenler zaten daha niyetli olabilir. "İlk metni bitirt" önerisi bu veriden bir hipotez; kesin test ancak ilk metni kolaylaştıran bir deneme ile olur.
- 1. gün dönüşü "herhangi bir olay" tanımıyla; bildirimle gelip hemen çıkan da dönmüş sayılır.

## 45.3 Bildirim

**İzin dağılımı** (`UserProfiles.OsNotificationPermission`; boş = istemci bildirmemiş: eski sürüm ya da izin hiç sorulmamış):

| Kapsam | Platform | n | İzin var | İzin yok | Bilinmiyor | FCM adresi olan |
|---|---|---|---|---|---|---|
| Dönem hesapları | Android | 202 | 28 (%13,9) | 113 (%55,9) | 61 (%30,2) | 164 |
| Dönem hesapları | iOS | 356 | 147 (%41,3) | 7 (%2,0) | 202 (%56,7) | 346 |
| Dönem hesapları | Toplam | 558 | 175 (%31,4) | 120 (%21,5) | 263 (%47,1) | 510 |
| Tüm müşteri hesapları | Android | 257 | 28 (%10,9) | 123 (%47,9) | 106 (%41,2) | 203 |
| Tüm müşteri hesapları | iOS | 435 | 155 (%35,6) | 7 (%1,6) | 273 (%62,8) | 424 |
| Tüm müşteri hesapları | Toplam | 692 | 183 (%26,4) | 130 (%18,8) | 379 (%54,8) | 627 |

- Okunması: Android'de bildirim izni isteyen ve cevap alınan hesapların çoğu **reddetmiş** (113 yok / 28 var); iOS'ta reddeden neredeyse yok (7) ama yarıdan fazlası **bilinmiyor**. iOS'ta izin var 147 iken adresi olan 346: adresi olan çoğu hesap izinli olduğunu bildirmemiş, yani "adres var" iznin kanıtı değil (kodda not: Android'de adres izinsiz de alınıyor).
- Bildirim gönderilebilir üst sınır (izin var **ve** adres var): dönemde 160 hesap (Android 16, iOS 144) = kohortun %28,7'si. Bilinmiyor grubu (263) için gerçek izin oranı bilinmiyor; bu en büyük ölçüm boşluğu.
- Bu ölçüm hesabın şimdiki durumu; "ne zaman soruldu" bilgisi `OsNotificationPermissionAt`'te var, bu işte incelenmedi.

**Paylaşılan bildirim adresi hatası: düzelmedi (veride).** Şu an:

| Kapsam | Adresi olan hesap | Benzersiz adres | Birden çok hesapta olan adres | Etkilenen hesap | En çok hesap / adres |
|---|---|---|---|---|---|
| Tüm hesap türleri | 828 | 772 | **42** | **98** | 8 |
| Yalnız müşteri-müşteri paylaşımı | 627 | 606 | 19 | 40 | 3 |

- 2 Ara'daki sayı 44 adres / 102 hesaptı; şimdi 42 / 98: neredeyse aynı. Müşteri hesabı olup adresi başka bir hesapla (müşteri, tester vb.) paylaşan: 46 hesap / 25 adres (Android 24, iOS 22).
- Paylaşılan satırların en yeni adres güncellemesi 2 Ara; sonrasında yeni paylaşım oluşmamış görünüyor, eski satırlar da temizlenmemiş.
- Kod: `FcmPushNotificationService.SaveTokenAsync` yerel kopyada `ReleaseTokenFromOtherAccountsAsync` çağırıyor (adresi başka hesaplardan boşaltır; dosya 9 Ara 20:05'te değişmiş). Düzeltme **yalnız adres yeniden kaydedildiğinde** çalışır; eski 98 satır kendiliğinden temizlenmez, tek seferlik veri temizliği gerekir (yazma işi, burada yapılmadı). Düzeltmenin canlıda olup olmadığını veritabanından ayırt edemedim.
- Sonuç: "açık"; etkilenen 98 hesap (müşteri tarafında 46). Öncelik kararı 11 Ara'da.

## 45.4 Ödeme ekranı (onboarding) → okuma

Onboarding sonu teklifini (`offer_dismissed`, `moment=onboarding_end`) kapatan **186 kişi** (her biri bir oturum; Android 62, iOS 124). Aynı dönemde 222 gösterim (tüm hesap türleri).

**Oturum tanımı (zorunlu değişiklik):** `sessionId` ile birebir eşleşme **imkânsız**: kapatma olayı ile okuma olayları farklı `SessionId` taşıyor (okuma ekranı kendi oturum kimliğini üretiyor; 198 kapatma oturumunun 0'ında aynı oturumda `reading_started` var; olaylar yan yana ama kimlik bir fazla). Bu yüzden "aynı oturum" = kapatmadan sonraki **30 dakika içinde ve yeni bir `app_open` olmadan** ilk `reading_started`.

| Platform | Kapatma yolu | n | Aynı oturumda okudu | % | Sonra dönüp okudu | Okumadan devam | Çıktı, hiç okumadı |
|---|---|---|---|---|---|---|---|
| Android | close | 36 | 23 | %63,9 | 3 | 2 | 8 |
| Android | free_path | 26 | 24 | %92,3 | 0 | 0 | 2 |
| Android | Toplam | 62 | 47 | %75,8 | 3 | 2 | 10 |
| iOS | close | 49 | 41 | %83,7 | 2 | 2 | 4 |
| iOS | free_path | 75 | 64 | %85,3 | 5 | 3 | 3 |
| iOS | Toplam | 124 | 105 | %84,7 | 7 | 5 | 7 |
| **Toplam** | close | 85 | 64 | %75,3 | 5 | 4 | 12 |
| **Toplam** | free_path | 101 | 88 | %87,1 | 5 | 3 | 5 |
| **Toplam** | **Hepsi** | **186** | **152** | **%81,7** | **10** | **7** | **17 (%9,1)** |

- "Sonra dönüp okudu": aynı açılışta okumadı ama sonraki açılışta/30 dk sonra `reading_started` var. "Okumadan devam": aynı oturumda başka olay (gezinme) var ama sonra hiç okuma yok. "Çıktı, hiç okumadı": kapatmadan sonra oturumda başka olay yok ve sonrasında da okuma yok. Satır toplamı bu üç sütun + "okudu" = n.
- Alt grup sayıları küçük: Android free_path "çıktı" 2, iOS "çıktı" 3–4 hücreler **hipotez** (n < 5). Android close'ta çıkış 8/36 (%22) iOS close 4/49 (%8) görünüyor ama n küçük.
- Tetik alanı: `moment=onboarding_end`. `paywall_shown/dismissed` onboarding tetiğinde hiç yazılmadığı için `PaywallAnalyticsEvents`'ten (333 onboarding gösterimi) kapatma/oturum bağı kurulamıyor.
- Ödeme ekranını **hiç kapatmadan** uygulamadan çıkanlar bu tabloda yok (kapatma olayı olmayanlar); bu grup ayrı ölçülmedi.

## 45.5 Kelime bakma

Birim: kişi × metin çifti. Metin başına bakış, `word_lookup` yükündeki `readingTextId` ile eşleşir. **Sınır:** bu alan yalnız 1.0.4+47 ve sonrası sürümlerde var (dönemin ~9.100 / 19.100 kelime bakışı); bu yüzden yalnız build 48+ ile okuma açan kişi-metin çiftleri alındı (n = 472, A1–B1; 7 çift C1+ dışarıda). Kelime bakışı sayısı olay sayısıdır (aynı kelimeye tekrar basma dahil); olay kaybı bakışları da eksiltir.

| Seviye | Grup | Çift | Toplam bakış | Çift başına ort. | Ortanca | ≥1 bakışı olan |
|---|---|---|---|---|---|---|
| A1 | Bitiren | 142 | 3.757 | 26,5 | 16 | %91 |
| A1 | Bırakan | 37 | 239 | 6,5 | 1 | %54 |
| A2 | Bitiren | 139 | 2.601 | 18,7 | 10 | %91 |
| A2 | Bırakan | 64 | 219 | 3,4 | 1 | %61 |
| B1 | Bitiren | 64 | 1.092 | 17,1 | 12 | %95 |
| B1 | Bırakan | 26 | 152 | 5,9 | 4 | %73 |
| **Hepsi** | **Bitiren** | **345** | **7.450** | **21,6** | **13** | %92 |
| **Hepsi** | **Bırakan** | **127** | **610** | **4,8** | **1** | %61 |

Platforma göre:

| Platform | Grup | Çift | Çift başına ort. | Ortanca |
|---|---|---|---|---|
| Android | Bitiren | 105 | 18,5 | 11 |
| Android | Bırakan | 33 | 4,9 | 2 |
| iOS | Bitiren | 240 | 22,9 | 13 |
| iOS | Bırakan | 94 | 4,8 | 1 |

(Seviye x platform kırılımı appendix sorgusunda; Android B1 gibi hücrelerde n < 20.)

- Bırakanların %39'u o metinde **hiç kelimeye bakmamış**; bitirenlerin %92'si bakmış. Bitirenin bakış sayısı doğal olarak daha fazla okuduğu için yüksek (daha çok sayfa, daha çok zaman); bakış/sayfa ya da bakış/dakika ile normalize edilmedi.
- A1 bitirenin ortalaması en yüksek (26,5) ve A2/B1'de düşüyor: "A2 okura metin ağır geliyor, çok bakıyor" şüphesi (toplantı, Don) bu veride **desteklenmiyor**; A2'de bakış A1'den az.
- Bu ölçüm bırakma nedenini göstermez; bırakanlar bakacak kadar okumadan çıkıyor (45.1: %75'i 1. sayfada).

## Ölçülemeyenler ve sınırlar

| Konu | Neden | Öneri |
|---|---|---|
| Bırakanın `reading_active` sayfası | Yükte sayfa alanı yok | `page`/`totalPages` ekle; vekil `ReadingProgresses` (bırakanların yarısında kayıt var) |
| Onboarding ödeme: birebir `sessionId` | Okuma olayları ayrı oturum kimliği taşıyor | Okuma olaylarına ana oturum kimliğini ekle; şimdilik 30 dk + `app_open` vekili |
| Onboarding `paywall_dismissed` | `UserEvents`'te yok, `PaywallAnalyticsEvents`'te yok | Kapatma olayını `PaywallAnalyticsEvents`'e yaz |
| Kelime bakma metin eşleşmesi | `readingTextId` yalnız build 47+ | Eski build'ler dışarıda, n = 472 çift |
| İzin "bilinmiyor" (%47) | İstemci bildirmemiş | İzin durumunu her açılışta gönder |
| Olay kaybı | Hat ~%20–25 olay kaybediyor (yayınlanmamış düzeltme bekliyor) | Oranlar geçerli, sayımlar düşük; bitirme `ReadingProgresses` ile tamamlandı |
| Yerel gün | Panel gibi sabit UTC+3; kohortun 67'sinde profil ofseti farklı | Karşılaştırılabilirlik için bilerek |

## Ek: SQL (yeniden çalıştırmak için; salt okuma, `~/.claude/bin/de-prod-psql-ro -f dosya.sql`)

Zaman penceresi: `2026-11-08 21:00Z` (9 Kas 00:00 TR) – `2026-12-08 21:00Z` (9 Ara 00:00 TR). Müşteri = `Users.AccountKind IS NULL OR = 'customer'`.

<details><summary>Ortak önek 1: kohort, açılışlar, bitirenler, ilk metin (45.1)</summary>

```sql
WITH
cust AS (
 SELECT u."Id" uid, u."SignupPlatform" plat, p."CreatedAt" created
 FROM "Users" u JOIN "UserProfiles" p ON p."UserId"=u."Id"
 WHERE (u."AccountKind" IS NULL OR u."AccountKind"='customer')
   AND u."SignupPlatform" IN ('ios','android')
   AND p."CreatedAt" >= '2026-11-08 21:00+00' AND p."CreatedAt" < '2026-12-08 21:00+00'
),
opens AS (
 SELECT uid, tid, min(t) first_open FROM (
   SELECT e."UserId" uid, (e."PayloadJson"::jsonb->>'readingTextId')::int tid, e."OccurredAt" t
     FROM "UserEvents" e JOIN cust c ON c.uid=e."UserId" WHERE e."EventType"='reading_started'
   UNION ALL
   SELECT r."UserId", r."ReadingTextId", r."StartedAt" FROM "ReadingProgresses" r JOIN cust c ON c.uid=r."UserId"
 ) x WHERE tid IS NOT NULL GROUP BY uid, tid
),
fin AS (
 SELECT uid, tid FROM (
   SELECT e."UserId" uid, (e."PayloadJson"::jsonb->>'readingTextId')::int tid
     FROM "UserEvents" e JOIN cust c ON c.uid=e."UserId" WHERE e."EventType"='reading_completed'
   UNION
   SELECT r."UserId", r."ReadingTextId" FROM "ReadingProgresses" r JOIN cust c ON c.uid=r."UserId" WHERE r."IsCompleted"
 ) y WHERE tid IS NOT NULL
),
firsttext AS (
 SELECT DISTINCT ON (o.uid) o.uid, o.tid, o.first_open FROM opens o ORDER BY o.uid, o.first_open, o.tid
),
ft AS (
 SELECT f.uid, c.plat, f.tid, t."TextLevel" lvl, (fin.uid IS NOT NULL) finished
 FROM firsttext f JOIN cust c ON c.uid=f.uid JOIN "ReadingTexts" t ON t."Id"=f.tid
 LEFT JOIN fin ON fin.uid=f.uid AND fin.tid=f.tid
)
```

</details>
<details><summary>45.1a İlk metin: seviye x platform</summary>

```sql
SELECT coalesce(plat,'TOPLAM') plat, coalesce('L'||lvl::text,'TOPLAM') lvl, count(*) starters, count(*) filter (where finished) finishers, round(100.0*count(*) filter (where finished)/count(*),1) pct
FROM ft GROUP BY GROUPING SETS ((plat,lvl),(plat),(lvl),()) ORDER BY 1,2;
```

</details>
<details><summary>45.1b İlk metin 1. durak metinleri</summary>

```sql
SELECT coalesce(plat,'TOPLAM') plat, tid, count(*) starters, count(*) filter (where finished) finishers, round(100.0*count(*) filter (where finished)/count(*),1) pct
FROM ft WHERE tid IN (124,1037,1032) GROUP BY GROUPING SETS ((plat,tid),(tid)) ORDER BY 2,1;
```

</details>
<details><summary>45.1c 1. durak metinlerini hiç açanlar</summary>

```sql
, st AS (SELECT o.uid, o.tid, c.plat, (fin.uid IS NOT NULL) finished FROM opens o JOIN cust c ON c.uid=o.uid LEFT JOIN fin ON fin.uid=o.uid AND fin.tid=o.tid WHERE o.tid IN (124,1037,1032))
SELECT coalesce(plat,'TOPLAM') plat, tid, count(*) opened_ever, count(*) filter (where finished) finishers, round(100.0*count(*) filter (where finished)/count(*),1) pct
FROM st GROUP BY GROUPING SETS ((plat,tid),(tid)) ORDER BY 2,1;
```

</details>
<details><summary>45.1d Bırakanın kaldığı sayfa (ReadingProgresses)</summary>

```sql
, q AS (
 SELECT ft.plat, ft.lvl, ft.tid, r."CurrentPage" cp, r."TotalPages" tp, r."ReadingTimeMinutes" rtm,
   (SELECT coalesce(sum((e."PayloadJson"::jsonb->>'durationMs')::bigint),0) FROM "UserEvents" e WHERE e."UserId"=ft.uid AND e."EventType"='reading_active' AND (e."PayloadJson"::jsonb->>'readingTextId')::int=ft.tid) act_ms,
   (r."Id" IS NOT NULL) has_prog
 FROM ft LEFT JOIN "ReadingProgresses" r ON r."UserId"=ft.uid AND r."ReadingTextId"=ft.tid
 WHERE NOT ft.finished
)
SELECT coalesce(plat,'TOPLAM') plat, count(*) quitters, count(*) filter (where has_prog) with_progress,
 count(*) filter (where has_prog and cp=1) page1,
 count(*) filter (where has_prog and cp>1 and cp::float/tp<=0.5) upto50,
 count(*) filter (where has_prog and cp>1 and cp::float/tp>0.5 and cp<tp) over50_notlast,
 count(*) filter (where has_prog and cp=tp and tp>1) lastpage,
 count(*) filter (where has_prog and tp=1) onepage_text,
 round(avg(100.0*cp/tp) filter (where has_prog)::numeric,1) avg_ratio,
 round((percentile_cont(0.5) within group (order by act_ms))::numeric/1000) med_active_s,
 count(*) filter (where act_ms=0) zero_active
FROM q GROUP BY ROLLUP(plat) ORDER BY 1;
```

</details>
<details><summary>Ortak önek 2: kohort, aktif günler, ilk gün bitirme (45.2)</summary>

```sql
WITH
cust AS (
 SELECT u."Id" uid, u."SignupPlatform" plat, p."CreatedAt" created, p."TimeZoneOffsetMinutes" tz,
        (p."CreatedAt" + interval '180 minutes')::date d0
 FROM "Users" u JOIN "UserProfiles" p ON p."UserId"=u."Id"
 WHERE (u."AccountKind" IS NULL OR u."AccountKind"='customer')
   AND u."SignupPlatform" IN ('ios','android')
   AND p."CreatedAt" >= '2026-11-08 21:00+00' AND p."CreatedAt" < '2026-12-08 21:00+00'
),
act AS (
 SELECT uid, dy FROM (
   SELECT e."UserId" uid, (e."OccurredAt" + interval '180 minutes')::date dy FROM "UserEvents" e JOIN cust c ON c.uid=e."UserId"
   UNION ALL
   SELECT x."UserId", (x."CreatedAt" + interval '180 minutes')::date FROM "PaywallAnalyticsEvents" x JOIN cust c ON c.uid=x."UserId"
   UNION ALL
   SELECT r."UserId", r."LocalDate" FROM "ReadingActivityDaily" r JOIN cust c ON c.uid=r."UserId"
 ) z GROUP BY uid, dy
),
cohort AS (SELECT c.* FROM cust c WHERE EXISTS (SELECT 1 FROM act a WHERE a.uid=c.uid)),
done AS (
 SELECT uid, t FROM (
   SELECT e."UserId" uid, e."OccurredAt" t FROM "UserEvents" e JOIN cust c ON c.uid=e."UserId" WHERE e."EventType"='reading_completed'
   UNION ALL
   SELECT r."UserId", r."CompletedAt" FROM "ReadingProgresses" r JOIN cust c ON c.uid=r."UserId" WHERE r."IsCompleted" AND r."CompletedAt" IS NOT NULL
 ) w
),
opened AS (
 SELECT e."UserId" uid, e."OccurredAt" t FROM "UserEvents" e JOIN cust c ON c.uid=e."UserId" WHERE e."EventType"='reading_started'
 UNION ALL
 SELECT r."UserId", r."StartedAt" FROM "ReadingProgresses" r JOIN cust c ON c.uid=r."UserId"
),
grp AS (
 SELECT c.uid, c.plat, c.d0,
  EXISTS (SELECT 1 FROM done d WHERE d.uid=c.uid AND (d.t + interval '180 minutes')::date = c.d0) fin0,
  EXISTS (SELECT 1 FROM opened o WHERE o.uid=c.uid AND (o.t + interval '180 minutes')::date = c.d0) open0,
  EXISTS (SELECT 1 FROM act a WHERE a.uid=c.uid AND a.dy = c.d0 + 1) r1,
  EXISTS (SELECT 1 FROM act a WHERE a.uid=c.uid AND a.dy = c.d0 + 7) r7,
  ((now() + interval '180 minutes')::date - c.d0) age
 FROM cohort c
)
```

</details>
<details><summary>45.2 İlk gün bitirme ve 1./7. gün dönüş</summary>

```sql
SELECT coalesce(plat,'TOPLAM') plat,
 CASE WHEN fin0 THEN '1 bitirdi' WHEN open0 THEN '2 acti-bitirmedi' ELSE '3 hic acmadi' END grup,
 count(*) n, 
 count(*) filter (where age>=1) d1_uygun, count(*) filter (where age>=1 and r1) d1_donen, round(100.0*count(*) filter (where age>=1 and r1)/nullif(count(*) filter (where age>=1),0),1) d1_pct,
 count(*) filter (where age>=7) d7_uygun, count(*) filter (where age>=7 and r7) d7_donen, round(100.0*count(*) filter (where age>=7 and r7)/nullif(count(*) filter (where age>=7),0),1) d7_pct
FROM grp GROUP BY GROUPING SETS ((plat,grup),(grup),(plat)) ORDER BY 1,2;
```

</details>
<details><summary>45.3a Bildirim izni</summary>

```sql
WITH c AS (
 SELECT u."SignupPlatform" plat, p."OsNotificationPermission" perm, p."FcmToken" tok, p."UserId" uid,
   (p."CreatedAt" >= '2026-11-08 21:00+00' AND p."CreatedAt" < '2026-12-08 21:00+00') in_period
 FROM "Users" u JOIN "UserProfiles" p ON p."UserId"=u."Id"
 WHERE (u."AccountKind" IS NULL OR u."AccountKind"='customer') AND u."SignupPlatform" IN ('ios','android'))
SELECT 'donem' kapsam, plat, count(*) n, count(*) filter (where perm is true) izin_var, count(*) filter (where perm is false) izin_yok, count(*) filter (where perm is null) bilinmiyor,
 count(*) filter (where tok is not null and tok<>'') has_token,
 count(*) filter (where perm is true and tok is not null and tok<>'') izin_var_token
FROM c WHERE in_period GROUP BY ROLLUP(plat)
UNION ALL
SELECT 'tum_musteri', plat, count(*), count(*) filter (where perm is true), count(*) filter (where perm is false), count(*) filter (where perm is null), count(*) filter (where tok is not null and tok<>''), count(*) filter (where perm is true and tok is not null and tok<>'')
FROM c GROUP BY ROLLUP(plat) ORDER BY 1,2;
```

</details>
<details><summary>45.3b Paylaşılan FCM adresi (adres basılmaz, yalnız sayı)</summary>

```sql
WITH t AS (SELECT p."UserId" uid, p."FcmToken" tok, coalesce(u."AccountKind",'customer') kind, u."SignupPlatform" plat
 FROM "UserProfiles" p JOIN "Users" u ON u."Id"=p."UserId" WHERE p."FcmToken" IS NOT NULL AND p."FcmToken"<>''),
sh AS (SELECT tok, count(*) accs FROM t GROUP BY tok HAVING count(*)>1)
SELECT 'tum hesap' kapsam, (SELECT count(*) FROM t) token_li_hesap, (SELECT count(DISTINCT tok) FROM t) benzersiz_token, count(*) paylasilan_token, coalesce(sum(accs),0) etkilenen_hesap, coalesce(max(accs),0) en_cok FROM sh
UNION ALL
SELECT 'yalniz musteri', (SELECT count(*) FROM t WHERE kind='customer'), (SELECT count(DISTINCT tok) FROM t WHERE kind='customer'), count(*), coalesce(sum(a),0), coalesce(max(a),0)
FROM (SELECT tok, count(*) a FROM t WHERE kind='customer' GROUP BY tok HAVING count(*)>1) z;
```

</details>
<details><summary>45.4 Ödeme ekranı (onboarding_end) kapatma → okuma</summary>

```sql
WITH cust AS (SELECT u."Id" uid, u."SignupPlatform" plat FROM "Users" u WHERE (u."AccountKind" IS NULL OR u."AccountKind"='customer') AND u."SignupPlatform" IN ('ios','android')),
d AS (
 SELECT e."UserId" uid, e."SessionId" sid, c.plat, min(e."OccurredAt") t_dismiss,
        (array_agg(e."PayloadJson"::jsonb->>'via' ORDER BY e."OccurredAt"))[1] via
 FROM "UserEvents" e JOIN cust c ON c.uid=e."UserId"
 WHERE e."EventType"='user_action' AND e."PayloadJson"::jsonb->>'action'='offer_dismissed' AND e."PayloadJson"::jsonb->>'moment'='onboarding_end'
   AND e."OccurredAt" >= '2026-11-08 21:00+00' AND e."OccurredAt" < '2026-12-08 21:00+00'
 GROUP BY e."UserId", e."SessionId", c.plat
),
r AS (
 SELECT d.*,
  (SELECT min(e."OccurredAt") FROM "UserEvents" e WHERE e."UserId"=d.uid AND e."EventType"='reading_started' AND e."OccurredAt">=d.t_dismiss) t_read,
  (SELECT min(e."OccurredAt") FROM "UserEvents" e WHERE e."UserId"=d.uid AND e."EventType"='app_open' AND e."OccurredAt">d.t_dismiss) t_nextopen,
  EXISTS (SELECT 1 FROM "UserEvents" e WHERE e."UserId"=d.uid AND e."SessionId"=d.sid AND e."OccurredAt">d.t_dismiss AND (e."EventType" IN ('word_lookup','sentence_translated') OR e."PayloadJson"::jsonb->>'action' IN ('journey_stop_started','shelf_item_opened'))) sid_read_like,
  EXISTS (SELECT 1 FROM "UserEvents" e WHERE e."UserId"=d.uid AND e."SessionId"=d.sid AND e."OccurredAt">d.t_dismiss + interval '2 seconds') any_later_in_session
 FROM d
),
k AS (
 SELECT r.*, (t_read IS NOT NULL AND t_read < t_dismiss + interval '30 minutes' AND (t_nextopen IS NULL OR t_read < t_nextopen)) same_launch_read,
   (t_read IS NOT NULL AND (t_read >= t_dismiss + interval '30 minutes' OR (t_nextopen IS NOT NULL AND t_read >= t_nextopen))) later_read
 FROM r
)
SELECT coalesce(plat,'TOPLAM') plat, coalesce(via,'hepsi') via, count(*) dismissals,
 count(*) filter (where same_launch_read) okudu_ayni_acilis,
 round(100.0*count(*) filter (where same_launch_read)/count(*),1) pct_okudu,
 count(*) filter (where not same_launch_read and (sid_read_like or any_later_in_session)) okumadan_devam,
 count(*) filter (where not same_launch_read and not sid_read_like and not any_later_in_session and not later_read) cikti_hic_okumadi,
 count(*) filter (where not same_launch_read and later_read) cikti_sonra_dondu_okudu,
 count(*) filter (where not same_launch_read and not later_read) hic_okumadi_toplam
FROM k GROUP BY GROUPING SETS ((plat,via),(plat),(via),()) ORDER BY 1,2;
```

</details>
<details><summary>45.5 Kelime bakma</summary>

```sql
WITH cust AS (SELECT u."Id" uid, u."SignupPlatform" plat FROM "Users" u WHERE (u."AccountKind" IS NULL OR u."AccountKind"='customer') AND u."SignupPlatform" IN ('ios','android')),
pairs AS (
 SELECT e."UserId" uid, (e."PayloadJson"::jsonb->>'readingTextId')::int tid
 FROM "UserEvents" e JOIN cust c ON c.uid=e."UserId"
 WHERE e."EventType" IN ('reading_started','reading_active')
   AND e."OccurredAt" >= '2026-11-08 21:00+00' AND e."OccurredAt" < '2026-12-08 21:00+00'
   AND split_part(e."AppVersion",'+',2) ~ '^[0-9]+$' AND split_part(e."AppVersion",'+',2)::int >= 48
 GROUP BY 1,2
),
fin AS (
 SELECT e."UserId" uid, (e."PayloadJson"::jsonb->>'readingTextId')::int tid FROM "UserEvents" e WHERE e."EventType"='reading_completed'
 UNION SELECT r."UserId", r."ReadingTextId" FROM "ReadingProgresses" r WHERE r."IsCompleted"
),
lk AS (
 SELECT e."UserId" uid, (e."PayloadJson"::jsonb->>'readingTextId')::int tid, count(*) n
 FROM "UserEvents" e WHERE e."EventType"='word_lookup' AND e."PayloadJson"::jsonb ? 'readingTextId'
   AND e."OccurredAt" >= '2026-11-08 21:00+00' AND e."OccurredAt" < '2026-12-08 21:00+00' GROUP BY 1,2
),
x AS (
 SELECT c.plat, t."TextLevel" lvl, (fin.uid IS NOT NULL) finished, coalesce(lk.n,0) n
 FROM pairs p JOIN cust c ON c.uid=p.uid JOIN "ReadingTexts" t ON t."Id"=p.tid
 LEFT JOIN fin ON fin.uid=p.uid AND fin.tid=p.tid LEFT JOIN lk ON lk.uid=p.uid AND lk.tid=p.tid
)
SELECT coalesce('L'||lvl::text,'TOPLAM') lvl, coalesce(plat,'TOPLAM') plat, CASE WHEN finished THEN 'bitiren' ELSE 'birakan' END grup,
 count(*) pairs, sum(n) lookups, round(avg(n),2) mean_per_pair, percentile_disc(0.5) within group (order by n) median,
 round(100.0*count(*) filter (where n>0)/count(*),0) pct_with_lookup
FROM x WHERE lvl<=3 GROUP BY GROUPING SETS ((lvl,plat,finished),(lvl,finished),(plat,finished),(finished)) ORDER BY 1,2,3;
```

</details>
