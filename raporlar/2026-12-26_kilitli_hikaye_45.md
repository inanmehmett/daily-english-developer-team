# 45 · Kilitli hikâyeye dokunup abone olmayanlar (26 Ara 2026, editör, salt okuma)

**Kaynak:** canlı veritabanı, salt okuma. Müşteri hesapları; test, ekip ve hediye hesapları ile mağaza deneme ortamı dışarıda. Kimlikler md5. Pencere 1 Kas – 26 Ara.
Deneme ve ödeme, panelin tanımıyla (`SubscriptionMetrics`): deneme, abonelik geçmişindeki `TrialStarted` kaydı; ödeme, `Renewed` kaydı ya da `Active` durumu. Okuma sunucu kaydından (`ReadingProgresses`), dönüş sunucu isteğinden.
Kod yazılmadı, hiçbir şey çalıştırılmadı ya da değiştirilmedi.

## Önce: (g) 151 doğru mu?

**Kısmen.** 151'in üçte biri gerçek kilitli sayfa değil.

| 11 Kas – 10 Ara (151'in penceresi) | Tüm hesaplar | Müşteri |
|---|---|---|
| Kilitli sayfa açan | 152 | 144 |
| Yalnız havuz hikâyesine bakan (düğme "Bugün aç") | 60 | 57 |
| En az bir yalnız-Premium hikâyeye bakan | **92** | 87 |
| "Premium'la oku"ya basan (hepsi Premium hikâyede) | **17** | 15 |
| Premium hikâyede basmadan çıkan | **75** | 72 |
| Kilitli içerikten ödeme ekranı gören | 12 | 11 |

- 151'in kaynağı `conversion` olayı (`paywall_impression`, `trigger=locked_book`, `surface=preview_opened`). Yeniden sayınca 152 çıkıyor, aradaki 1 fark pencere kenarından.
- Havuz hikâyesinde ana düğme "Bugün aç" (`book_preview_page.dart:1336`), "Premium'la oku" yok. Olay yine de "kilitli" yazıyor (`BookAccess.openPreview`, `isLocked`). Bu yüzden havuza bakan 60 kişi huniye girmemeli.
- **Düzeltilmiş huni:** 151 / 18 / 133 değil, **92 / 17 / 75**. Basma oranı %12'den %18'e çıkıyor, basmadan çıkan 133'ten 75'e iniyor.
- **94 ile 151 iki ayrı sayım:**
  - **94:** müşteri hesapları, 1 Kas – 25 Ara, `limit_reached` (`locked_content`) olayı. Kitap sayfası, dizi bölümü ve okuyucu engellerini birlikte sayar. Bugün yeniden sayınca 96; bunun 74'ü yalnız-Premium hikâyede.
  - **151:** bütün hesaplar, 30 gün, yalnız kitap sayfası.

## (m) Ödeme ekranı denemesini kullanmış okura "7 gün ücretsiz" diyor mu?

**iPhone: evet.**
- Deneme yazısı sabit bir bayraktan geliyor (`premium_offers.dart:27`, `iosFreeTrialEnabled = true`). Yıllık planda herkese 7 gün gösteriliyor.
- Koddaki not "StoreKit 2 eklentisi giriş teklifini okuyamıyor" diyor, ama bu eskimiş. Kullanılan eklenti sürümünde (`in_app_purchase_storekit` 0.4.7) `isIntroductoryOfferEligible(productId)` var. Bu işlev okurun Apple kimliği için o teklife uygunluğunu doğrudan mağazaya soruyor.
- Uygulama satın almaları zaten StoreKit 2 ile yapıyor.
- Apple, uygun olmayan okura satın alma penceresinde gerçek koşulu gösteriyor. Yani yanlış söz bizim ekranımızda kalıyor, ücret konusunda yanılma yok.

**Android: büyük olasılıkla hayır.**
- Deneme süresi Play'deki teklifin ücretsiz fiyat aşamasından okunuyor (`in_app_purchase_service.dart:585`).
- Play, ürün bilgisinde yalnız okurun uygun olduğu teklifleri döndürüyor. Bu bilgi belgeden, cihazda denenmedi.
- Mağazaya ulaşılamazsa deneme yazılmıyor.

**Sunucu bilgi verebilir mi:** kısmen veriyor.
- Uygulamaya giden yetki bilgisinde `trialState` var (`EntitlementService.ApplyTrialStateAsync`). Ama yalnız okurun **son** aboneliğine bakıyor ve yalnız iki durumu söylüyor: "yenilemeyi kapattı" ve "deneme ödemeden bitti".
- Şu durumlar görünmüyor: denemeden ödemeye geçip sonra bitiren, başka hesapla ya da aynı Apple kimliğiyle deneme kullanan.
- Uygulama bu alanı ödeme ekranında kullanmıyor.
- Hesap düzeyinde tam bilgi `SubscriptionHistories`teki `TrialStarted` kaydından çıkarılabilir: herhangi bir aboneliğinde varsa, deneme kullanılmış demektir.
- Apple'ın kuralı ise Apple kimliği ve abonelik grubu düzeyinde. Aynı telefonda yeni hesap açan okur sunucuya "deneme yok" görünür, Apple ise onu uygun saymaz.
- Bu yüzden iPhone'da asıl kaynak StoreKit'in cevabı olmalı. `trialState = ended` ya da tam geçmiş yedek olur: StoreKit cevap vermezse ya da "hayır" derse deneme yazılmaz.

**Veri:**
- Aynı hesapta 2+ deneme kaydı 0.
- Ödemeden biten 20 denemeden 3'ü sonra iPhone'da ödeme ekranını gördü, 1'i satın almaya bastı. Bugün etkilenen kişi az, ama kilitli sayfaya "7 gün ücretsiz" konunca bu yol büyür.

## (a) Premium kilitli hikâye hunisi (yalnız-Premium hikâye, kişi; 1 Kas – 26 Ara)

| | Sayfayı açan | "Premium'la oku" | Kilitli içerikten ödeme ekranı | 7 günde satın almaya basan* | Sonra deneme | Sonra abone | Ödeyen |
|---|---|---|---|---|---|---|---|
| Toplam | 122 | 17 | 10 | 13 | 2 | 2 | 0 |
| İlk gün | 53 | 10 | 6 | 5 | 2 | 2 | 0 |
| 2–7. gün | 46 | 4 | 3 | 7 | 0 | 0 | 0 |
| 8+. gün | 23 | 3 | 1 | 1 | 0 | 0 | 0 |
| iOS | 76 | 10 | 7 | 8 | 2 | 2 | 0 |
| Android | 46 | 7 | 3 | 5 | 0 | 0 | 0 |

\* Herhangi bir ödeme ekranından. Kilitli sayfadan sonra başka ekrandan satın almaya basanlar da var, bu yüzden bir önceki sütundan büyük.
- 1 kişi sayfayı açtığında zaten aboneydi.
- **Ölçüm açığı:** "Premium'la oku" olayı 14 Ara'dan sonra hiç gelmiyor. 1.0.5 ve sonrasında hiç kaydı yok, oysa 12 Ara'dan sonra 19 kişi sayfayı açtı. Kod olayı hâlâ yazıyor (`showUpgradePrompt`). 19 kişide 0 basma gerçek de olabilir, olay kaybı da (Flutter #10); ayıramıyorum.
- Ayrıca sayfa açıldıktan sonraki 3 saniyede basılırsa olay yazılmıyor: aynı kitap için 3 saniyelik tekrar süzgeci.

## (b) Basmadan çıkan 105 kişi, sonraki 10 dakika

| Ne yaptı | Kişi |
|---|---|
| Ücretsiz bir hikâye açtı | 24 |
| Başka bir kilitli hikâyeye baktı | 18 |
| Uygulamada kaldı, hikâye açmadı | 48 |
| 10 dakika içinde hiç olay yok (çıktı) | 15 |

Ertesi gün dönen 43 (%41), 7 günde dönen 64 (%61). Kilitli sayfada vazgeçen okur uygulamayı bırakmıyor.

## (c) Kişi başına bakılan farklı Premium hikâye

| Bakılan | Kişi | Sonra abone | Ödeyen |
|---|---|---|---|
| 1 | 71 | 0 | 0 |
| 2–3 | 37 | 0 | 0 |
| 4+ | 14 | 2 | 0 |

En çok bakılan 10 (kişi):

| Hikâye | Seviye | Kişi |
|---|---|---|
| Fish on Friday | A1 | 19 |
| The Cat Knows the Time | A2 | 16 |
| Famous People's First Jobs | B1 | 14 |
| The Happy Prince | A2 | 13 |
| Petra: Carved from a Cliff | B1 | 11 |
| The Photo Nobody Took | A2 | 10 |
| The London Eye | A1 | 10 |
| Ten Steps | A1 | 10 |
| The Note That Opened Berlin | B1 | 7 |
| The Train with No Driver | B1 | 7 |

Ayrıca havuz sayfasını açan 154 kişi var.

## (d) Denemeye giriş yolu

Yol, denemeden önceki 2 saatte görülen son ödeme ekranının tetiği.

| Yol | Deneme | Bitmiş | Ödeyen |
|---|---|---|---|
| Onboarding | 24 | 21 | 9 |
| Elle (profil, banner, ayarlar) | 6 | 6 | 3 |
| Yolculuk (`journeyNext`, `journeyLocked`) | 2 | 2 | 0 |
| Kilitli hikâye | 2 | 2 | 0 |
| Bilinmiyor (2 saatte ekran yok) | 2 | 2 | 1 |
| **Toplam** | **36** | **33** | **13** |

Ek 2'deki "kilitli içerikten gelen 4 kişinin 4'ü ödedi" bu tanımla tekrarlanmıyor. Kilitli hikâyeden giren 2 denemenin ikisi de ödemedi. O sayı 1 Ara'ya kadardı ve ödeme ekranının tetiğine bakıyordu (deneme değil). İki tanım farklı; ikisi de çok küçük.

## (e) Satın almaya basıp tamamlamayan uzun okur

Uzun okur: 4+ hikâye bitirmiş ya da 4+ gün gelmiş, ödememiş. Bugün 167 kişi; 38'deki 192 hediye ve deneme ortamını da sayıyordu.

- Hiç aboneliği olmadan satın almaya basan: **26**.
- Plan: yıllık 22, aylık 4. Platform: iOS 14, Android 12.
- Neden:
  - 13 kişide uygulamanın "satın alma iptal" olayı var: mağaza penceresinde vazgeçti.
  - 13 kişide hiçbir olay yok. Mağaza hatası yazan bir olay türü yok, bu yüzden **hata mı vazgeçme mi ölçülemiyor**.
- 22'si sonra yine geldi.

## (f) = 44(f): denemedekiler ne okudu

| | Kişi | 24 saatte açılan / biten | 7 günde açılan / biten | 7 günde yolculuk / kütüphane | Premium hikâye açan | 2+ hikâye açan |
|---|---|---|---|---|---|---|
| Ödeyen | 13 | 23 / 16 | 49 / 37 | 16 / 33 | 6 | 8 |
| Ödemeyen | 20 | 51 / 29 | 67 / 39 | 25 / 42 | 11 | 13 |

- "Premium hikâye": havuzda ve ücretsiz yolculuk durağında olmayan metin.
- Ödemeyenler denemede daha az okumadı, tersine daha çok açtı. Okuma miktarı ödemeyi ayırmıyor.
- **Aylık ödeyen 9:** 5'i son 7 günde geldi. 8'i etkin, 1'i bitti. 7'sinde yenileme açık.

## (h) 18 → 14: 11 Ara'da kalkan ara sayfa mı?

"Premium'la oku"ya basıldıktan sonraki 2 dakikada kilitli içerikten ödeme ekranı çıkanlar:

| Sürüm | Basma | Ekran çıktı |
|---|---|---|
| 1.0.1–1.0.4 (43, 45, 47) | 16 | 0 |
| 1.0.4 (50) | 6 | 3 |
| 1.0.5+ (52, 53) | 0 | ölçülemiyor |

Eski sürümlerde basış ödeme ekranına değil ara sayfaya gidiyordu. Kayıp buradaydı, sayılar küçük olsa da yön tutarlı. 52+ sürümlerde basma olayı hiç gelmediği için "basan ve ödeme ekranını gören eşit mi" **ölçülemiyor**. Ölçmek için olay kaybının (Flutter #10) kapanması ve 1.0.7 verisi gerekir.

## (i) 44'ün grupları

**Paydalar:**
- Kohort 477 kişi (24 Kas – 24 Ara kayıt).
- Hikâye açan 303, en az birini bitiren 243, ikincisini açan 159.
- 230, başka bir kesitten: "hikâye açan 282, bitiren 230" (kişisel yolculuk raporu). Bugünkü sayımda 303 açan, 243 bitiren. Fark geç gelen ilerleme kayıtlarından ve 25 Ara'dan sonra biten hikâyelerden olabilir; doğrulanmadı.
- 159 = 243 bitiren − 84 ikinciyi hiç açmayan.

| Grup | Kişi | İkinci hikâyeyi bitiren | 7 günde gelen | Deneme | Ödeyen |
|---|---|---|---|---|---|
| İkinciyi hiç açmadı | 84 | – | 36 | 2 | 1 |
| Yolculuğun sıradaki durağı | 38 | 29 | 24 | 5 | 4 |
| Sırası gelmemiş durak | 37 | 21 | 28 | 5 | 1 |
| Kendi seçtiği | 84 | 65 | 56 | 7 | 6 |

**37 kişi sırası gelmemiş durağa nasıl ulaştı** (durağın açılışından ±10 dakika):
- 9'u yol sayfasından dokundu. Sayfa onlara kitap sayfasını açıyor (`journey_page.dart:161`).
- 28'inde yol sayfası ya da raf olayı yok: arama, kitap sayfası ya da kaybolan olay.

## (j) İlk yolculuğun 4. hikâyesinden sonra (123 kişi)

| Sonraki ilk hikâye | Kişi |
|---|---|
| Kendi seçtiği | 66 |
| Hiç okumadı | 38 |
| Başka bir yolculuk durağı | 12 |
| Sonraki yolculuğun 1. durağı | 7 |

Kendi seçen 66 kişinin 65'i tek hikâye seçti, 1'i bir diziye döndü.

## (k) İlk teklifi kapatıp en az 1 gün sonra abone olanlar (6 kişi, hepsi iOS)

| İlk teklif | Kaç gün sonra | Plan | Arada biten hikâye | Arada kilitli bakış | Son tetik | Ödedi |
|---|---|---|---|---|---|---|
| elle | 2 | aylık | 1 | 0 | elle | evet |
| profil | 4 | aylık | 2 | 6 | sınır | evet |
| onboarding | 2 | aylık | 2 | 2 | günlük hak bitti | evet |
| elle | 4 | yıllık | 5 | 0 | elle | evet |
| elle | 17 | yıllık | 7 | 6 | kilitli içerik | hayır |
| elle | 19 | yıllık | 13 | 6 | yolculuk kilidi | hayır |

- Geç alanların 4'ü ödedi.
- Arada hikâye bitirmişler (1–13), 4'ü kilitli hikâyeye bakmış.
- Güncel deneme → ödeme oranı: onboarding 9/21 (%43), kilitli hikâye 0/2.

## (l) Ödemeyen 20 deneme

- **Yenilemeyi kapattıktan sonra okuduğu gün sayısı:** 0 gün 11 kişi; 1 gün 5; 2 gün 1; 3 gün 1; 5 gün 2.
- **Denemeden sonraki ikinci okuma günü:**
  - Ödemeyen: 8'inde ikinci gün var (1. gün 6, 8. gün 1, 17. gün 1), 12'sinde yok.
  - Ödeyen: 7/13'ünde var (1. gün 2, 2. gün 2, 3. gün 1, 8. gün 2).
- **7 günde içerik:**
  - Ödemeyen: yolculuk 25, tek hikâye 40, dizi 2.
  - Ödeyen: yolculuk 16, tek hikâye 31, dizi 2.
- **Ses:** ilerleme kaydındaki ses alanı hiçbir okurda dolu değil. **Ölçülemiyor.**

## Ne çıkıyor (hipotez; veri noktası küçük)

1. **Kilitli sayfa düzeltilmiş hâliyle de basmıyor, ama sanıldığı kadar kötü değil.** %12 değil %18 basıyor; basmayanların çoğu uygulamada kalıyor ve geri geliyor. Ek 2'deki kaba hesap 151 ile yapılmıştı. Premium sayfa trafiği gerçekte 92/30 gün, yani hesap üçte bir küçülür.
2. **Ödeme getiren yol bugün yalnız onboarding:** 9/21 ödedi. Kilitli sayfadan ve yolculuktan giren 4 denemenin hiçbiri ödemedi. 4 kişiyle bir şey söylenemez.
3. **iPhone'da "7 gün ücretsiz" yazısı herkese gösteriliyor.** Kilitli sayfaya taşımadan önce düzelmeli (aşağıda, iş 1).
4. **"Premium'la oku" 1.0.5'ten beri ölçülmüyor.** Kilitli sayfa sınaması bu düzelmeden okunamaz.

## Onay bekleyen işlerin maliyeti (`ortak/karar_kaydi.md`, editör tahmini, koddan)

Karar kaydı bu raporu yazarken güncellendi: ücretsiz hikâye önerisi iptal, deneme hakkı ayrı iş. Üçü için:

### 1. Deneme hakkının doğru gösterilmesi: yalnız uygulama, küçük-orta. ~1,5 iş günü.
| Parça | Ne | Tahmin |
|---|---|---|
| Uygunluk sorusu | Yıllık ürün yüklenirken StoreKit'in `isIntroductoryOfferEligible` cevabı alınır (eklentide var, `in_app_purchase_storekit` 0.4.7). Bekleme ya da hata durumunda deneme yazılmaz. `trialState = ended` ise de yazılmaz. `PremiumOffers.displayedTrialDays` ve `in_app_purchase_service.dart:585` tek yerden okur. | 0,5 gün |
| Etkilenen yerler | Ödeme ekranı başlığı, düğmesi ve alt satırı; yolculuk bitişi teklifi (`advanced_reader_page.dart:3533`); deneme teklifi penceresi (`checkFreeTrialOffer`, `yearly.trialDays`); satın alma başarı ekranı. Başarı ekranı yalnız gerçek denemede kalan günü yazıyor; dokunulması gerekmeyebilir, bakılır. | 0,5 gün |
| Testler | Uygun, uygun değil, cevap yok, `ended`; Android değişmez | 0,5 gün |

- 1.0.7'ye girmesi kod açısından mümkün, sunucu işi yok.
- Asıl risk test: StoreKit'in cevabı yalnız gerçek cihazda ya da StoreKit test dosyasıyla denenebilir. Simülatör testi yetmez.
- Android'de iş yok, ama ekibin istediği gerçek hesapla doğrulama yapılmadı.

### 2. Kilitli hikâye sayfası ve Premium ekranı (ücretsiz öneri yok): küçük. ~1–1,5 iş günü, 1'den sonra.
| Parça | Ne | Tahmin |
|---|---|---|
| Düğme | Premium hikâyede, hakkı olana "7 gün ücretsiz oku", olmayana bugünkü düğme (`book_preview_page.dart:1336`). Kaynak 1'deki uygunluk bilgisi. | 0,5 gün |
| Ölçüm, şart | "Premium'la oku" olayı 1.0.5'ten beri hiç gelmiyor; neden bulunmadan sınama okunamaz. Havuz sayfası "kilitli" diye değil ayrı adla yazılır, yoksa taban yine karışır (bkz. (g)). | 0,5 gün |
| Testler, iki boyutta görüntü | | 0,5 gün |

### 3. İlk 4 hikâyede serbest sıra ve 3/4 geçiş: orta. ~3–4 iş günü, #58'in üstüne. Ekibin "asıl iş sunucuda" notu doğru.
| Parça | Ne | Tahmin |
|---|---|---|
| Sunucu, durak açma | `OpenStopAsync`: başlangıç yolculuğunda ücretsiz `Upcoming` durak da hak harcamadan açılır (`OpenWithoutAllowanceAsync`). `BuildView` bu durakları "açılabilir" gösterir. | 0,5 gün |
| **Sunucu, gizli parça** | 2–4. duraklar havuz metni (A1'de 3–4, A2 ve B1'de 2–4; canlıdan okundu). Bugün sırası gelmemiş durağa basan okur kitap sayfasına gidiyor, orada "Bugün aç" **günlük hakkı harcıyor**. Serbest sırada bu durak yolculuk yoluyla açılmalı: kitap sayfası ya da durak açma ucu "bu bir başlangıç durağı" bilgisini kullanır. | 0,5 gün |
| Sunucu, 3/4 geçiş | Bugün sonraki yolculuk yalnız dördü bitince atanıyor (`CurrentJourneyAsync`) ve okurun tek açık ataması var. İstenen kurallar: yarım yolculuk durur, dördüncü sonra bitince ödül verilir. Bunlar için ya iki açık atama ya da kapanmış ama tamamlanmamış atama gerekir; "sıradaki durak", kutu ve aşama hesapları da buna göre. Yeni uç ve testler. | 1–1,5 gün |
| Uygulama | Sırası gelmemiş ücretsiz durağa dokununca doğrudan açılır (bugün kitap sayfası, `journey_page.dart:161`). Kutu "2 hikâye bitti mi"ye bakar (`journeyBoxes`). Bitiş ekranı sıradakinin `hookTr`'sini gösterir, avatar biten sayısına göre durur. Kartta "Sıradaki yolculuğa geç" ve akışı. | 1–1,5 gün |
| Testler, görüntüler | | 0,5 gün |

- Kutu ve aşama sayımı bugün de sırasız (`GlassesJourneyIdsAsync`, `FinishedJourneyIdsAsync`); orası değişmez.
- 44'teki 37 kişi durağı bugün de sırasız açtı: 9'u yol sayfasından, 28'i başka yoldan. Havuz durağıysa hak harcayarak açtılar.

## İtirazlar
- *Havuz sayfasını huniden çıkarmak doğru mu, orada da satış fırsatı var?* Kabul edildi: ayrı tutuldu, silinmedi. Havuz sayfasını açan 154 kişi ayrı satırda. "Premium'la oku" yalnız Premium sayfada var, huni orada ölçülür.
- *Raporun ilk taslağında kilitli sayfa maliyetine "ücretsiz öneri" girmişti.* Karar kaydında iptal edildiği görülünce çıkarıldı.
- *İlk taslak "sunucu deneme bilgisini vermiyor" diyordu.* Yanlıştı, `trialState` var. Düzeltildi, sınırı yazıldı.
- *(d)'deki yol tanımı (son ödeme ekranı, 2 saat) denemeden hemen önceki ekranı yakalar, okuru getiren ilk ekranı değil.* Kabul edildi: yazıldı. 36 denemenin 24'ü onboarding'de, ilk 30 dakikada, yani fark küçük.
- *(e)'de "mağaza hatası" ölçülemiyorsa 13 kişi için sonuç yok.* Kabul edildi: "ölçülemiyor" diye yazıldı. Hata olayı eklemek ayrı iş (kodlama yok).
