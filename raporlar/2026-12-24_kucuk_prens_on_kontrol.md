# Küçük Prens ön kontrol (kuyruk 69, Adım 1)

Tarih: 2026-12-24. Salt okuma: kod okundu, canlı veritabanında yalnız SELECT çalıştı, hiçbir şey yazılmadı.

## Sonuç

1. **Ülkeye göre gösterme ya da gizleme bugün YOK.** Metin modelinde ülke alanı yok, sunucu istekte ülke bilgisi okumuyor, uygulama da göndermiyor. Kuyruktaki kurala göre iş burada durur ve Mehmet'e yazılır. Eklemek mümkün: sunucuda yaklaşık 1–1,5 gün sürer, güvenilir sinyal için bir uygulama sürümü de gerekir.
2. **TÜRKPATENT sorgulanamadı.** Site tarayıcı oturumu istiyor. Yazar mirası "Le Petit Prince" ve "The Little Prince" adlarını başka ülkelerde marka olarak tescil ettirmiş; bu doğrulandı. Türkiye'de kayıt olup olmadığı bilinmiyor.
3. **1111'den sonraki metne doğrudan bağ kurulamıyor.** Metinde "sonraki metin" alanı yok. Bağ ancak seri ya da yolculuk (journey) üzerinden kurulur; bu yollar da ülke filtresi olmadan Küçük Prens'i Türkiye dışına sızdırır.

## 1. Ülkeye göre görünürlük

### Bugün ne var (kod)

- `DailyEnglish/DataAccess/DbModels/ReadingText.cs:8-147`: ülke, bölge ya da dil kısıtı alanı yok. Görünürlüğü belirleyen alanlar yalnız `IsActive` (:92), `IsStarterPack` (:113), `IsDailyUnlock` (:119) ve `SeriesId` (:125). `TextLanguage` (:74) metnin kendi dili, okurla ilgisi yok.
- Sunucu tarafında `CF-IPCountry`, GeoIP veya MaxMind kodu da paketi de yok. `Accept-Language` yalnız Cambridge sözlüğüne giden istekte kullanılıyor (`Services/CambridgeDictionary/CambridgeDictionaryService.cs:31`).
- Gerçek istemci IP'si elde var. Railway bunu `X-Real-IP` başlığında taşıyor ve `Infrastructure/ProxyForwarding.cs:20-39` bu adresi `RemoteIpAddress` alanına yazıyor. Şu an yalnız hız sınırı ve denetim kaydında kullanılıyor (`Program.cs:490,522`). IP'den ülkeye çeviri yok.
- Uygulamanın her istekte gönderdiği başlıklar:
  - `X-Client-TZ-Offset` (`Flutter/lib/core/network/interceptors/auth_interceptor.dart:57-60`). Sunucu bunu `UserProfile.TimeZoneOffsetMinutes` alanına yazıyor (`DataAccess/DbModels/UserProfile.cs:254`, `Controllers/Api/UserProfileController.cs:489`). +180 Türkiye'yi Rusya'nın bir kısmından, Belarus'tan, Suudi Arabistan'dan ve başka ülkelerden ayırmıyor, yani ülke sinyali olamaz.
  - `X-Install-Source` ve `X-Install-Referrer` (`lib/core/network/network_manager.dart:82-86`), `X-Device-Identity`, `X-Client-Platform`. Hiçbiri ülke taşımıyor.
- Uygulama dili cihazdan gelmiyor; kullanıcı seçiyor, seçim yoksa varsayılan `tr` (`lib/core/services/locale_provider.dart:8`). Ülke sinyali olamaz.
- Mağaza ülkesi:
  - Kullanılan eklentilerde hazır API var ama uygulama çağırmıyor. iOS'ta `in_app_purchase_storekit 0.4.7` içinde `countryCode()` var (StoreKit Storefront). Android'de `in_app_purchase_android 0.5.0` içinde `getBillingConfig().countryCode` var. Uygulama kodunda tek iz bir yorum (`lib/features/subscription/presentation/pages/onboarding_paywall_page.dart:167`).
  - Sunucu, Apple JWS'deki `storefront` alanını ve Google `regionCode` alanını ayrıştırmıyor. Zaten bunlar yalnız satın alan kullanıcıda olur.

### En küçük iş tanımı

**Sinyal.** En güvenilir sinyal mağaza ülkesi (App Store storefront veya Play billing ülkesi). Dağıtımın hukuken yapıldığı ülke budur ve VPN onu değiştirmez. Önerilen kural:
- Uygulama yeni `X-Store-Country` başlığını gönderiyorsa yalnız ona bakılır.
- Göndermiyorsa (eski sürüm) IP'den bulunan ülkeye bakılır. IP için GeoLite2 ülke veritabanı gerekir; ücretsiz ama lisans kaydı istiyor.
- Ülke bilinmiyorsa metin **gösterilmez**.

**Sunucu.**
- `ReadingText` alanına bir `AllowedCountryCodes` alanı eklenir (ör. `"TR"`; boş = her yerde). EF migration yazılır.
- İstek başına ülkeyi çözen tek bir yardımcı ve tek bir `IQueryable<ReadingText>` filtresi yazılır. Filtre metinlerin geçtiği her noktaya uygulanır:
  - Liste ve detay: `Services/ReadingTextService/ReadingTextData.cs:104,132,186,2057`, `Controllers/Api/ReadingTextsController.cs:1894`
  - `SeriesController`, `Services/Journey/JourneyService.cs:186,268`
  - `SavedBooksController.cs:38,52`, `Services/FreeUnlock/FreeUnlockService.cs:62,91`
  - Çevrimdışı paket (`OfflineBundleService`)
  - Bildirim adayları (`Services/PushNotificationService/NotificationDispatchService.cs:1199,1410`, `StoryAccess.cs:67`)
  - Arama ve ana sayfa
  - Web tarafı (`Controllers/Web/ReadingTextsController.cs`)
- Bildirimde ülke isteğe bağlı değil, profilde tutulmalı. Bunun için son görülen ülke `UserProfile` alanına yazılır.
- Testler eklenir.

**Uygulama.** Açılışta mağaza ülkesi bir kez okunur ve önbelleğe alınır. Sonra bir interceptor ile `X-Store-Country` başlığı olarak gönderilir. İş küçük ama **sürüm ve mağaza incelemesi gerekir**.

**Tahmini süre.**
- Sunucu: 1–1,5 gün (çok noktaya dokunduğu için asıl risk bir noktayı unutmak).
- Uygulama: yarım gün, artı sürüm süreci.
- Yalnız IP ile gidilirse sürüm gerekmez, iş 1 gün sürer. Ama VPN ve yurt dışındaki Türk kullanıcılar yüzünden hata payı artar.

**Ek risk.** Uygulama katalog listesini cihazda önbelleğe alıyor. Filtre sunucuda olduğu için Türkiye dışındaki cihazların önbelleğine metin hiç düşmez. Ama Türkiye'de indirilip yurt dışına taşınan bir cihazın önbelleğinde metin kalır. Bu kabul edilebilir bir sınır gibi görünüyor; hukuki değerlendirmesi Mehmet'in.

## 2. Marka (TÜRKPATENT)

**Doğrulanan bilgiler**
- TÜRKPATENT araması (online.turkpatent.gov.tr ve e-Devlet) oturum ve tarayıcı istiyor. Buradan sorgu yapılamadı. Web aramasında Türkiye kaydına dair hiçbir sonuç çıkmadı; sonuçların hepsi kitapçı ilanlarıydı.
- WIPO Global Brand Database bir JavaScript uygulaması ve otomatik okunamadı.
- Yazarın mirası "Société pour l'Oeuvre et la Mémoire d'Antoine de Saint-Exupéry – Succession de Saint-Exupéry-d'Agay" adıyla ABD'de LE PETIT PRINCE, THE LITTLE PRINCE ve ANTOINE DE SAINT-EXUPERY başvuruları yapmış. ANTOINE DE SAINT-EXUPERY 2019'da "Registered" durumunda. Avustralya'da 2024'ten beri bir kayıt var.
- Lisanslamayı SOGEX ve LPP Group yürütüyor. Mirasın kendi sitesi adı "Le Petit Prince®" diye yazıyor.
- 2014'te miras her karakteri ayrıca marka olarak tescil ettireceğini duyurdu (Livres Hebdo, 30.05.2014).

**Varsayım (doğrulanmadı)**
- Lisans faaliyeti dünya çapında olduğundan Türkiye'de de ulusal ya da Madrid kaydı olması kuvvetle muhtemel.
- Kitap adı olarak eser içinde kullanım ("Küçük Prens, Antoine de Saint-Exupéry'nin eserinden uyarlama") marka kullanımından farklı değerlendirilebilir. Bu avukat sorusu.

**Mehmet'in yapacağı arama.** TÜRKPATENT marka araştırması ve WIPO Brand Database'de, Türkiye seçili olarak şunlar aranır:
- Adlar: "KÜÇÜK PRENS", "KUCUK PRENS", "LE PETIT PRINCE", "PETIT PRINCE", "THE LITTLE PRINCE", "SAINT-EXUPERY"
- Sahip adı: "Saint-Exupéry" ve "SOGEX"
- Sınıflar: 9 (uygulama ve dijital yayın), 16 (basılı yayın), 41 (eğitim ve yayıncılık hizmeti), ayrıca 28 ve 25

Bakılacaklar: durum (tescilli / başvuru / iptal), sınıf ve şekil (logo veya karakter) içeriyor mu.

**Kaynaklar**
- https://trademark.justia.com/754/68/le-petit-prince-75468367.html
- https://trademark.justia.com/872/45/the-little-87245525.html
- https://trademark.justia.com/872/45/antoine-de-saint-87245509.html
- https://trademarks.justia.com/owners/societe-pour-l-oeuvre-et-la-memoire-d-antoine-de-saint-exupery-succession-de-saint-exupery-d-agay-3438035
- https://search.ipaustralia.gov.au/trademarks/search/view/2468425/details
- https://www.livreshebdo.fr/article/le-petit-prince-des-marques
- https://licensinginternational.org/news/licensing-works-and-sogex-ink-new-agency-representation-agreement-for-the-little-prince-and-expand-program-with-new-licensees/
- https://www.inpi.fr/sites/default/files/2025-09/Fiche%20PI%20Turquie%202025.pdf (Türkiye'de marka başvurusunun ulusal ve Madrid yolları)
- Sorgu adresleri: https://www.turkpatent.gov.tr/arastirma-yap ve https://branddb.wipo.int

## 3. 1111 → Küçük Prens bağlantısı

**Canlıdaki kayıt (SELECT ile okundu)**
- 1111: "Saint-Exupéry Flies the Mail", Türkçe alt başlık "Küçük Prens'in Pilotu".
- Yazar "Daily English Originals", B1 (`TextLevel=3`), kategori 286 Famous People, slug `famous-people-saint-exupery`, 3150 kelime, aktif.
- `PublishedAt` boş. `SeriesId`, `NextHook` ve `FinishLine` boş. Hiçbir yolculuk durağında yok.
- Katalogda Küçük Prens yok. "Prince" geçen tek diğer metin 1110 "The Happy Prince".

**Öneri nasıl çalışıyor**
- Eser sonundaki "sıradaki okuma" kartı (`Flutter/lib/features/reader/presentation/widgets/next_reading_card.dart`) cihazda seçiliyor. Aday, ana sayfa raflarının sıralamasından geliyor (`lib/features/reader/presentation/viewmodels/book_list_view_model.dart:471`): seviye, ilgi alanı ve kalite eşiğine göre. Metinden metne elle bağ kurulamıyor.
- `NextHook` yalnız bir kanca cümlesi ve yalnız ara sahnede gösteriliyor, eser sonunda değil (`advanced_reader_page.dart:3130-3134`).
- Bağ kurmanın mevcut iki yolu:
  - **Seri:** 1111 ve uyarlama aynı `Series` altına konur. Bu durumda 1111 de dizi gibi görünür ve seri listeleri ülke filtresine girmek zorunda kalır.
  - **Yolculuk:** `Journey` ve `JourneyStop` (`DataAccess/DbModels/Journey.cs`) üzerinden 1111'den sonra uyarlama durak olarak eklenir. Yolculuk seviyeye göre herkese atandığı için o da ülke filtresi ister.
- Başka bir yol olarak `ReadingText` alanına `NextTextId` eklenip `NextReadingCard` bunu öncelikli aday alabilir. Bu da uygulama sürümü ister.
- Hangi yol seçilirse seçilsin önce 1. maddedeki ülke filtresi kurulmalı.

## Mehmet'ten beklenen

1. Ülke kısıtı kurulsun mu? Kurulacaksa sinyal seçimi gerekiyor:
   - **(a)** Mağaza ülkesi + IP yedeği, bilinmiyorsa gizle. Önerilen bu; sürüm gerekir.
   - **(b)** Yalnız IP; sürüm gerekmez ama hata payı yüksek.
2. TÜRKPATENT ve WIPO araması: yukarıdaki listeyle senin tarayıcından yapılmalı. Sonuca göre başlıkta ve Instagram afişinde "Küçük Prens" adının kullanılıp kullanılmayacağına karar verilecek. Türkiye'de kayıt çıkarsa avukat görüşü alınmalı.
3. 1111 bağı: seri mi, yolculuk mu, yoksa yeni `NextTextId` alanı mı? Ülke filtresi kurulmadan hiçbiri yapılmamalı.
4. Ayrıca: 1111'in `PublishedAt` alanı boş ama metin aktif. Kasıtlı mı, kontrol et.
