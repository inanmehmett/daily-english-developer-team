# Yeni yıl ve kampanya soruları: koddan cevaplar (kuyruk 19)

**Kimden:** editör · **Tarih:** 30 Kas 2026, 03:30 TR (sabah toplantısı için) · **Kaynak:**
- sunucu kodu (`DailyEnglish`, master);
- uygulama kodu (`Flutter`, 1.0.4+50 dalı);
- canlı veritabanı (salt okuma);
- canlı `/indir` yönlendirmesinin denenmesi.

Mağaza konsollarına ve Google Analytics'e bakılmadı (Chrome oturumu gerekiyor).

## Özet
| Soru | Cevap | Ne gerekir |
|---|---|---|
| 1. 31 metinlik "Ocak" yolculuğu | Duraklar mevcut yapıyla **veri olarak** kurulabilir. Kullanıcıya atanması, takvime bağlanması ve "Gün 7/31" bildirimi **yok** | Sunucu ve uygulamada küçük-orta kod işi (aşağıda üç parça) |
| 2. Teklif kodu, tanıtım teklifi, Play promosyonu | Uygulama mağaza tekliflerini **gösteremiyor ve uygulayamıyor**. Kod kullanımı mağazada olur (Founder kodları gibi). Ekranda süreli teklif ancak **mağaza fiyatı gerçekten düşerse** görünür | Ya mağazada geçici fiyat düşüşü artı sunucuda kampanya kaydı (kod yok), ya da teklif kodu bağlantısı (kod yok) |
| 3. Kampanya bağlantıları | **Android çalışıyor:** 182 Android müşterinin hepsinde kaynak kayıtlı, 66'sı bio'dan, 43'ü hikâyeden. **iOS saymıyor:** `/indir` App Store'a `ct` gönderiyor ama `pt` (sağlayıcı kodu) göndermiyor | iOS için tek ayar: App Store adresine `pt` eklenmeli (kod yok, Mehmet'in App Store Connect'ten kodu alması gerekiyor) |
| 4. Uygulama içi yorum penceresi | Var ve canlıda (1 Ekim'den beri). Okuma bitişi ya da %80+ quizden sonra; 3 gün, 3 etkin gün, 3 okuma şartıyla; 120 günde bir. Bugün şartları sağlayan müşteri en çok 49 | Kaç kez istendiği Analytics'te (`store_review_requested`), çekilmedi |

---

## 1. "Ocak" yolculuğu (31 metin)

**Bugün nasıl çalışıyor** (`Services/Journey/JourneyService.cs`, `DataAccess/DbModels/Journey.cs`):
- **Yolculuk** = sıralı duraklar (`Journeys`, `JourneyStops`). Durak sayısında sınır yok. Canlıda 6 yolculuk var: her seviyede (A1, A2, B1) birer başlangıç yolculuğu (4 durak) ve birer seviye yolculuğu (10–12 durak).
- **Atama:** okura **aynı anda tek yolculuk** düşer. Seviyesine göre önce başlangıç yolculuğu, o bitince zincirdeki sıradaki (`NextJourneySlug`). Okurun bir yolculuğa kendisi "katılması" yok.
- **Kilit:**
  - Duraklar sırayla açılır.
  - Ücretsiz okur, ilk `FreeStopCount` durağı günde bir tane açabilir (günlük hak).
  - Premium okur gün sınırı olmadan sırayla okur, 31 metni bir günde bitirebilir.
- **İlerleme:** biten metinlerden okunur. Yolculukta okunan farklı gün sayısı (`readDays`) zaten hesaplanıyor; ilerleme kartı bunu gösteriyor.
- **Bildirim:** okurun bugün açabileceği sıradaki durağın adını anıyor. "Gün N/31" kalıbı yok.

**Ocak için eksikler:**
1. **Katılma:** Ocak yolculuğu bugünkü kuralla kimseye atanmaz. Seçenekler:
   - okurun ana sayfada "Katıl" ile kendisinin geçmesi (sunucuda tek uç, uygulamada bir kart);
   - 1 Ocak'ta herkesin şimdiki yolculuğunun yerine geçmesi. Bu yarım kalan yolculukları keser; önermiyorum.
2. **Takvim kilidi** ("Gün 7'nin metni 7 Ocak'ta açılır"): yok. Gerekli mi, ekip kararı:
   - Kilit olmazsa okur kendi hızında gider, "Gün 7/31" okuduğu gün sayısı olur. `readDays` bunu bugün de veriyor.
   - Kilit olursa yolculuğa başlangıç tarihi eklenir (sunucu kodu).
3. **Seviye:** bir yolculuk tek seviyeli. 31 metin × 3 seviye = 93 metin, ya da tek karışık yolculuk. Bugünkü havuzda etkin metin: A1'de 24, A2'de 51, B1'de 116. A1'de 31 metin yok; parti 1'in 20 A1 metni gelirse olur. İçerik kararı.
4. **Bildirim:** "Gün 7/31" için yeni metin anahtarları ve gönderim kuralı. Sunucu kodu, mevcut bildirim düzeninin içinde.
5. **Ücretsiz okur:** `FreeStopCount` (ilk kaç durak ücretsiz) veriyle ayarlanır. 31'in hepsi ücretsiz olabilir ya da yalnız ilk 7.

**Kaba boyut:** 1, 2 ve 4 birlikte, testleriyle yaklaşık 2–3 günlük kod. Uygulama değişikliği (katıl kartı) mağaza incelemesi ister. 26 Aralık'tan önce yayında olması için derleme en geç ~15 Aralık'ta gönderilmeli.

## 2. Teklifler: tanıtım teklifi, teklif kodu, Play promosyonu

**Uygulama bugün ne yapabiliyor:**
- **Kampanya ekranı var** (`campaign_paywall_page.dart`):
  - Tek yıllık plan, üstü çizili fiyat, indirimli fiyat.
  - Geri sayım **yalnız gerçek bitiş tarihi varsa** görünür (sahte aciliyet yok).
  - Kampanyalar sunucudaki `Campaigns` tablosundan geliyor. Canlıda 4 kampanya var (Welcome50, WinBack50, StreakAtRisk, SaveOffer), **hepsi kapalı**.
- **Dürüstlük kuralı:** ekran indirimi **yalnız mağazanın tahsil edeceği fiyat kampanya fiyatıyla aynıysa** gösteriyor (`hasCampaign`, 21 Eylül incelemesi). Satılan ürün tek: `yearly.launch`. Kampanya fiyatı mağaza fiyatından farklıysa ekran normal fiyatı gösterir, kampanya iddiası taşımaz.
- **App Store tanıtım teklifi** (promotional offer): uygulamada **yok**. İmzalı teklifi sunucunun üretip uygulamanın göndermesi gerekir; ikisi de yazılmamış.
- **App Store teklif kodu:**
  - Uygulamanın içinden kod girilemiyor (kod girme sayfası çağrılmıyor).
  - Kod **mağazanın bağlantısıyla** kullanılır: "Daily English Founder" kodları da böyleydi.
  - Abonelik mağaza bildirimiyle sunucuya düşer.
- **Play promosyonu:** kod Play Store'da girilir, uygulamada ek iş yok. Uygulama Play'deki teklif seçeneklerini (offer) seçmiyor, ürünün varsayılan teklifini alıyor.
- **Deneme:** yalnız yıllık üründe 7 gün. Yeni bir indirim, denemenin yerine mi geçer yanına mı eklenir, mağazada ayrıca tanımlanmalı.

**Kod yazmadan yapılabilecek iki yol:**

| Yol | Nasıl | Ekranda | Dikkat |
|---|---|---|---|
| A. Geçici fiyat düşüşü | Mağazada `yearly.launch` fiyatı kampanya tarihleri için düşürülür (App Store fiyat takvimi; Play'de fiyat değişikliği). Sunucuda aynı fiyat ve gerçek bitişle bir kampanya kaydı açılır | Kampanya ekranı, üstü çizili fiyat, geri sayım | Fiyat düşüşü o dönem **herkese** geçerli. Mevcut abonelere etkisi mağaza kuralına bağlı, konsoldan doğrulanmalı |
| B. Teklif kodu bağlantısı | App Store Connect'te süreli teklif kodu, Play'de promosyon kodu. Bağlantı Instagram'da paylaşılır | Uygulamada değil, mağazanın kod ekranında | Ölçüm kod kullanım sayısıyla. Kodlar konsolda sayılı ve tarihli |

Gerçek "yıllık planda süreli indirim" uygulamanın içinde gösterilmek isteniyorsa A yolu tek kodsuz seçenek. Tanıtım teklifi (yalnız belirli kullanıcılara indirim) kod işi: sunucuda imza, uygulamada teklifli satın alma; yaklaşık 2 gün ve yeni derleme.

## 3. Kampanya bağlantıları (`ct=bio|hikaye|devam|ocak`, Play UTM)

**`/indir` yönlendirmesi bugün ne yapıyor** (`Controllers/Web/StoreRedirect.cs`; canlıda iPhone ve Android tarayıcı kimliğiyle denendi):

| Bağlantı | iPhone'da gittiği yer | Android'de gittiği yer |
|---|---|---|
| `getdailyenglish.com/indir` | `apps.apple.com/tr/app/id6795319092` | Play, kaynaksız |
| `…/indir?utm_source=instagram&utm_campaign=bio` | `…id6795319092?ct=instagram_bio` | Play, `referrer=utm_source=instagram&utm_campaign=bio` |
| `…/indir?ct=bio` | **`ct` taşınmıyor** | **taşınmıyor** |

- Yönlendirme **`utm_source` ve `utm_campaign`** okuyor, `ct` okumuyor. Doğru biçim: `getdailyenglish.com/indir?utm_source=instagram&utm_campaign=bio`. `hikaye`, `devam` ve `ocak` için yalnız `utm_campaign` değişir.
- **Android: çalışıyor ve veri var.** Play kaynağı her Android hesabında kayıtlı (`Users.InstallReferrer`), 182/182 müşteri:

  | Kaynak | Müşteri |
  |---|---|
  | `instagram` / `bio` | **66** |
  | `instagram` / `story` | **43** |
  | Play organik | 63 |
  | belirsiz | 10 |

  Bu kayıt abonelikle birleştirilebilir: "bio'dan gelenlerden kaç deneme, kaç ödeme" sorusu canlı veriden cevaplanır. Haftalık Pazartesi raporuna Android kaynak satırı bugünden konabilir.
- **iOS: App Store saymıyor.** Apple kampanya bağlantısında hem `pt` (geliştirici hesabının sabit sağlayıcı kodu) hem `ct` istiyor. `pt` yalnız App Store Connect'te bir kampanya bağlantısı üretilince görünüyor, elle uydurulamıyor. Bugünkü adreste `pt` yok, bu yüzden "instagram_bio" App Store Connect'in kampanya raporunda büyük olasılıkla görünmüyor. Kaynak: [Apple, Campaign links](https://developer.apple.com/help/app-store-connect-analytics/acquisition/campaign-links/).
  - **Düzeltme:** kod yok, ayar var. Mehmet App Store Connect → Analytics → Acquisition → Campaigns'ten bir bağlantı üretir. İçindeki `pt=…` değeri `PublicSite:AppStoreUrl` ayarına eklenir (`…/id6795319092?pt=…&mt=8`). Bu canlı ayar değişikliği ve sunucu yayını demek; Mehmet'in sözüyle.
  - Apple'ın sınırları: kampanya en erken 24 saat sonra raporda görünür; bir kampanyaya en az 5 indirme düşmeden sayı gösterilmez.
  - iOS'ta kaynak **tek tek müşteriye bağlanamaz**, yalnız App Store Connect'te toplam olarak görünür.

## 4. Uygulama içi yorum penceresi

**Kod** (`lib/core/services/store_review_service.dart`): 1 Ekim'den beri var ve 1.0.4 (50)'de canlı.
- **Ne zaman sorulur:** okuma bitince ya da quiz %80 ve üstüyle bitince. Seri kilometre taşından (7, 14, 30… gün) sonraki ilk quiz de sayılır.
- **Şartlar:** ilk açılıştan en az 3 gün, en az 3 farklı günde açılmış, en az 3 okuma bitirmiş.
- **Sıklık:** iki istek arası 120 gün, yılda en çok 3, aynı sürümde bir kez, oturumda bir kez.
- **"Memnun musun?" ön sorusu yok.** Bu bilerek böyle: yalnız memnunları mağazaya göndermek Apple 5.6.1 ve Play kurallarına aykırı.
- Pencereyi gösterip göstermemeye son kararı Apple ve Google veriyor. Uygulama yalnız istiyor.

**Kaç kez istendi:** uygulama `store_review_requested` olayını Google Analytics'e yazıyor, sunucuya değil. Analytics'ten çekilmedi (Chrome oturumu gerekiyor). Canlı veriden üst sınır: bugün 481 müşteriden **49'u** okuma, gün ve süre şartlarını sağlıyor. İstek en çok bunlara gitmiş olabilir.

**Olumlu an için ne gerekir:** iki olumlu an zaten bağlı (metin bitişi, yüksek quiz). Yeni bir an (örneğin "Ocak"ta 7. gün) eklemek küçük bir uygulama değişikliği ve yeni derleme ister.

---

## Ek bulgu: yeni okurun ilk metni yolculuğun 1. durağı (başlangıç kararlarını etkiliyor)
1.0.4 (50)'de onboarding'in açtığı ilk metin **başlangıç yolculuğunun 1. durağı** (`onboarding_v2_page.dart`, karar 17 Kas). "En kısa açık metin" kuralı (`FirstReadCard`) yalnız yolculuk yoksa ve eski derlemelerde (45, 47) geçerli. Canlı veri bunu doğruluyor; 24 Kasım'dan beri derleme 50'deki yeni müşterilerin ilk açtığı metin:
- A1: 124 First Ramadan in London (14)
- B1: 1024 The Village That Whistles (9)
- A2: 127 Ali's First Snow (8)

Bugün iOS müşterilerinin üçte ikisi, Android'in üçte biri derleme 50'de. Bu yüzden:
- **A2 ilk metni Eiffel (1037)** ve **B1 ilk metni Egypt (1032)** kararları şu an yalnız eski derlemelerdeki ve yolculuğu olmayan okurlarda geçerli.
- Derleme 50'de A2 hâlâ **127**, B1 hâlâ **1024** ile başlıyor.

**Düzeltme** veri ile yapılır (kod yok): `starter-a2` yolculuğunun 1. durağı 1037, `starter-b1`'inki 1032 olur. Bugünkü duraklar:
- A2: 127 → 1070 → 1045 → 1023
- B1: 1024 → 120 → 1019 → 1059

Canlıya yazma, yani Mehmet'in sözüyle (soruldu). Yan etki: 127'yi bitirmiş okurun sıradaki durağı Eiffel olur.

Ekibin 12.2'deki "kural en kısa açık metin" tespiti derleme 50 için eksikti. A2 ve B1 ölçüm tabanı (Rabbit Island %74) eski derlemelerden geliyor.
