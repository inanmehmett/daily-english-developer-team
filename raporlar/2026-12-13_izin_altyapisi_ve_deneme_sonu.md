# İzin altyapısı ve indirimsiz deneme sonu teklifi (13 Ara 2026, gece)

**İsteyen:** Mehmet, 00:54 ve 00:57.
- "Denemede ve kapatacak olanlara bildirim ya da e-posta gönderelim… ödemeye, premiumda kalmaya ikna teklifi gibi bir şey lazım. Hatta daha önce premiumları kesilenlere de."
- "Teklif indirimsiz olacak. Bu e-postayı ya da uygulama içi bildirimi göndermek için uygun olmak adına ne gerekiyorsa, izin vs. yapalım."

**Masada:** Steve (ürün), Sean (büyüme), Tony (destek, hukuk notları), Don (akış), Dieter (ekran), Kent (geliştirme), Charles (ölçme), Nassim (itiraz). Metinler ayrıca bağımsız bir eleştirmene okutuldu.

**Ekip avukat değildir.** Aşağıdaki hukuki maddeler kaynaklı uyarıdır. İYS kaydı ve tacirlik konusu Mehmet'in mali müşavirine danışılacak.

## 1. Bugün ne var (kod, 13 Ara)

| Yer | Durum | Kaynak |
|---|---|---|
| E-posta tercihi | `EmailNotifications`, varsayılan **açık** (true). Yalnız hizmet e-postası için kullanılabilir; tanıtım onayı yerine geçmez, çünkü onay önceden seçilmiş olamaz. | `UserProfile.cs:94` |
| Bildirim tercihi | `PushNotificationsEnabled`, seri ve yeni içerik ayarları. Tanıtım için ayrı bir izin yok. | `UserProfile.cs:192–198` |
| İzin isteme anları | Seri (bölüm bitişi), deneme başlangıcı, ilk bitiş, yeni hikâye (3. gün). Onboarding'de soru yok. | `notification_consent.dart` (52) |
| Deneme bitiyor | 2 gün kala bildirim; bildirim gidemezse e-posta (canlı, #50). | `TrialReminderEmails` |
| Deneme bitti | Sürüm 52'de bir satırlık bildirim: "Denemen sona erdi. Serin, defterin ve yolculuğun duruyor; her gün bir hikâye ücretsiz devam." Plan yok, düğme yok. | `trialEndedNotice` |
| Ücretsiz sınırlar | Günde 1 yeni metin açma, 25 çeviri; defter **toplam 15 kelime**. | `freemium_limits.dart` |
| Geri kazanım kampanyaları | Hepsi duraklatılmış. `WinBack50` indirimli olduğu için kalıcı olarak kapalı (Mehmet, 10 Ara). | panel |

## 2. Kurallar: neyi ne zaman gönderebiliriz

| Mesaj | Örnek | Kanal | İzin |
|---|---|---|---|
| **Hizmet** | "Denemen 15 Aralık'ta bitiyor", "Denemen bitti, serin duruyor" | bildirim, e-posta, uygulama içi | Ek izin gerekmez. Bugünkü bildirim izni ve hesap e-postası yeter. |
| **Tanıtım** (satın almaya çağırır) | "Premium'la devam et", "Aylık planı dene", "yeni dizi Premium'da" | **uygulama içi** | Ek izin gerekmez; kendi uygulamamızın ekranı. |
| **Tanıtım** | aynısı | **bildirim** | Ayrı, açık, önceden seçili olmayan izin. Apple 4.5.4 bunu şart koşuyor ([kılavuz özeti](https://mjtsai.com/blog/2020/03/05/new-app-store-guidelines-for-push-notifications-and-more)). KVKK'nın Ocak 2026 duyurusu, tanıtım ve hizmet bildirimlerinin tek bir izinde toplanamayacağını söylüyor ([duyuru](https://www.alomaliye.com/2026/01/14/mobil-uygulamalarda-tek-tik-riza-donemi-bitiyor-bildirim-amaclari-ayrilacak/)). **İYS'nin bildirimi de kapsayıp kapsamadığı müşavire sorulacak.** |
| **Tanıtım** | aynısı | **e-posta** | Ayrı açık onay **ve İYS kaydı** ([yönetmelik](https://www.lexpera.com.tr/mevzuat/yonetmelikler/ticari-iletisim-ve-ticari-elektronik-iletiler-hakkinda-yonetmelik)). |

**Premium'u daha önce kesilenler için:**
- İzin almadan onlara tanıtım e-postası ya da bildirimi gidemez.
- **E-postayla izin de istenemez.** Yönetmeliğe göre alıcının e-posta adresine ticari ileti gönderilerek onay istenemez ([madde 7(4)](https://alomaliye.com/2015/07/15/ticari-iletisim-ve-ticari-elektronik-iletiler-hakkinda-yonetmelik/)).
- Bu kişilere ulaşmanın yolu:
  1. Hizmet mesajı: "Denemen bitti, serin ve defterin duruyor; her gün bir hikâye ücretsiz."
  2. Uygulamaya döndüklerinde deneme sonu ekranı (§3). Ekran onlara da bir kez gösterilir.

**Tony'nin ek uyarısı:** Hizmet mesajına "Premium'a geç" düğmesi ya da plan fiyatı eklenirse mesaj tanıtıma döner ve yukarıdaki izinler gerekir. Hizmet mesajları satış cümlesi taşımaz. Satış uygulamanın içinde yapılır.

## 3. Uygulama içi: deneme sonu ekranı (indirimsiz)

**Kime ve ne zaman:**
- Denemesi yenilenmeden biten herkese, bitişten sonraki ilk açılışta, bir kez.
- Eski deneme bitenlere de: bayrak sunucuda tutulur, ilk açılışta bir kez.
- İptal etmiş ama denemesi süren kişiye son gün ana sayfada sakin bir satır (kuyruk 52'deki madde 3) gösterilir. Ekran açılmaz.
- Ödeyenlere, promosyon ve testçilere ekran gösterilmez.

**Ne gösterir (Don, Dieter):**
- **Önce ne yaptığı.** Denemede bitirdiği hikâye sayısı, okuduğu İngilizce kelime, defterindeki kelime, yolculukta geçtiği durak. Yalnız sıfırdan büyük olanlar gösterilir. Hepsi sıfırsa bu bölüm görünmez.
- **Sonra iki yol, eşit ağırlıkta:**
  - **Ücretsiz devam:** ne kaldığı düz yazılır.
  - **Premium:** ne açıldığı ve tam fiyatlı planlar. Aylık plan "küçük adım" olarak öne çıkar. İndirim, geri sayım ya da "son fırsat" yok (ses kuralı 5).
- **Kapatma** her zaman görünür. Ekran bir daha açılmaz. Profil > Premium'dan aynı planlara ulaşılır.
- En alttaki onay kutusu **işaretsiz** gelir: "Yeni dizilerden ve duyurulardan bildirimle haberdar olmak istiyorum." Bu, tanıtım bildirimi iznidir (§4).

**Sean ile Nassim arasındaki tartışma:**
- **Sean:** "Ekranda yalnız Premium olsun, ücretsiz yol küçük bir bağlantı olsun."
- **Nassim:** "Kişi zaten ödemedi. Ücretsiz yolu saklarsak güveni kaybederiz ve kişi uygulamayı siler. Silinen kişiye bir daha satış yapamayız. Mehmet'in 'haksızlık' ölçüsü burada da geçerli."
- **Karar:** iki yol eşit ağırlıkta.
- **Ölçü:** ekranı görenlerin 14 gün içinde satın alma oranı ve 7. gün dönüş oranı. İkincisi düşerse tasarım yeniden konuşulur.

**Neden indirimsiz bir ekranın satabileceği (Steve):**
- 10 Ara verisine göre, denemesi biten 5 kişinin hiçbiri bitişten sonra uygulamayı açmamış. Bugün o kişilere hiçbir şey gösterilmiyor.
- Deneme sırasında okumuş olan okurlar var: kayıt 54'te 78 dakika, kayıt 57'de 83 dakika okuma. Bu kişilere "ne biriktirdiğini" göstermek, fiyatı düşürmeden verilebilecek en güçlü gerekçe.
- Bu bir hipotez, veri noktası 2.

**Taslak metinler** (bağımsız eleştirmenden sonraki hâli §7'de):

| Yer | Metin |
|---|---|
| Başlık | Denemende neler yaptın |
| Satırlar | {n} hikâye bitirdin · {k} İngilizce kelime okudun · Defterinde {w} kelime · Yolculukta {s} durak |
| Ücretsiz kart başlığı | Ücretsiz devam |
| Ücretsiz kart gövdesi | Her gün bir yeni hikâye açarsın. Serin ve yolculuğun duruyor. |
| Premium kart başlığı | Premium |
| Premium kart gövdesi | Her gün istediğin kadar hikâye, bütün diziler ve klasikler. |
| Düğmeler | Premium'la devam et · Ücretsiz devam et |
| Onay kutusu (işaretsiz) | Yeni dizilerden ve duyurulardan bildirimle haberdar olmak istiyorum. |

**Kent'in kontrol edeceği nokta:**
- Ücretsiz planda defter toplam 15 kelime.
- Denemede 40 kelime biriktiren kişinin kelimeleri silinmiyor ve görünüyorsa, "Defterinde {w} kelime" doğru.
- Ama yeni kelime eklenemiyorsa, ücretsiz kartında "defterin duruyor" yazmak eksik bilgi olur.
- **Editör koddan doğrulasın.** Ekleme kapalıysa ücretsiz kart gövdesine şu cümle girer: "Defterine yeni kelime eklemek Premium'da."

## 4. İzin altyapısı (ne gerekiyorsa)

**Sunucu (Kent):**
1. Yeni tablo `MarketingConsents`. Alanlar:
   - `UserProfileId`
   - `Channel`: push ya da email
   - `Granted`
   - `TextVersion`: onay metninin kimliği
   - `Source`: settings, trial_end_screen…
   - `CreatedAt`
   - `IpAddress`
   
   Her değişiklik yeni bir satırdır; geçmiş silinmez. İspat yükü gönderende ([madde 7(10)](https://www.alomaliye.com/?p=18757)).
2. Profil alanları `MarketingPushOptIn` ve `MarketingEmailOptIn`: **varsayılan false**, son durumu tutar. Mevcut `EmailNotifications` alanı tanıtım için **kullanılmaz**.
3. Bildirim türlerine "tanıtım" sınıfı eklenir. Gönderici bu sınıftaki bildirimi yalnız `MarketingPushOptIn = true` olana yollar. Hizmet bildirimleri (deneme, seri) bundan etkilenmez.
4. **E-posta:** tanıtım e-postası gönderen kod **İYS kaydı tamamlanana kadar yazılmaz.** Hazırlık:
   - onay verilince aynı gün "onayını aldık, istediğin zaman şuradan geri alabilirsin" e-postası;
   - her tanıtım e-postasında tek tıkla ret bağlantısı ve `List-Unsubscribe` başlığı.
5. Eski deneme bitenler için `TrialEndScreenShownAt` bayrağı.

**Uygulama (Dieter, Don):**
1. Profil > Bildirimler sayfasında **ayrı** bir anahtar: "Duyurular ve fırsatlar". Altında: "Yeni diziler, yeni özellikler ve Premium duyuruları. İstediğin zaman kapatabilirsin." Varsayılan kapalı. E-posta anahtarı İYS hazır olunca eklenir.
2. Deneme sonu ekranındaki onay kutusu (§3).
3. Onboarding'e ekran ya da soru **eklenmez** (Mehmet'in kuralı).

**Metin ve politika (Tony):**
- Gizlilik politikasına bir paragraf: hangi amaçla, hangi kanaldan, nasıl geri alınır.
- Ayrı bir açık rıza metni (`TextVersion` v1).

**Mehmet'in yapacakları (hesap ve hukuk; ekip dolduramaz):**
1. **Mali müşavire üç soru:**
   - Şirketim yokken (mobil uygulama geliştirici olarak) İYS'ye hizmet sağlayıcı kaydı yapabilir miyim?
   - Uygulama içi anlık bildirim İYS kapsamında mı?
   - Play'deki "tacir" beyanı bununla uyumlu mu?
2. Müşavir "evet" derse İYS kaydı (iys.org.tr).
3. Gizlilik politikası değişikliği yayına girmeden önce son okuma.

## 5. Sıra

| Adım | Ne | Kim | Ne zaman |
|---|---|---|---|
| 1 | Deneme sonu ekranı + eski deneme bitenlere bir kez | editör, uygulama + sunucu | **Sürüm 53.** Satış etkisi buradan gelir; izin beklemez. |
| 2 | Tanıtım bildirimi izni (ayar + onay kutusu + kayıt tablosu + gönderici süzgeci) | editör | Sürüm 53, adım 1 ile aynı ekran |
| 3 | Müşavir soruları, İYS | Mehmet | Takvimi onun |
| 4 | Tanıtım e-postası (onay e-postası, ret bağlantısı, İYS senkronu) | editör | İYS hazır olunca |
| 5 | İlk tanıtım bildirimi (ör. yeni dizi duyurusu) | ekip metni, Mehmet'in "yap"ı | Adım 2 yayında ve müşavir cevabından sonra |

## 6. Ölçü (Charles)
- **Deneme sonu ekranı:** görüntülenme → "Premium'la devam et" dokunuşu → satın alma (14 gün içinde). Platforma göre ayrı.
- **Yan etki:** ekranı görenlerin 7. gün dönüş oranı. Taban: bugün deneme bitenlerin dönüşü 0/5 (veri noktası 5).
- **İzin:** ekranı görenlerin kaçı onay kutusunu işaretledi; ayardan açan ve kapatan sayısı.
- 14 günde yeniden okuma. 20 görüntülenmenin altındaki sonuçlar hipotez sayılır.

## 7. Turlarda elenenler ve itirazlar
| Öneri | Kim | Sonuç |
|---|---|---|
| Eski Premium'lulara "izin verir misin?" e-postası | Sean | **Elendi:** yönetmelik e-postayla onay istemeyi yasaklıyor. |
| Mevcut `EmailNotifications` (varsayılan açık) alanını tanıtım için kullanmak | Kent | **Elendi:** onay önceden seçili olamaz. |
| Hizmet e-postasına "Premium'a dön" düğmesi | Sean | **Elendi** (Tony): mesaj tanıtıma döner. |
| Deneme sonu ekranında yalnız Premium, ücretsiz yol küçük bağlantı | Sean | **Elendi** (Nassim): güven ve Mehmet'in "haksızlık" ölçüsü. |
| İptal eden okura "denemeni uzatalım" (7 gün daha) | Paul | **Elendi:** iptali ödüllendirir, tam fiyat ödeyene haksızlık (10 Ara kuralı). |
| Onay kutusunu deneme başlangıcındaki izin sorusuna eklemek | Don | **Ertelendi:** o anda zaten bir izin soruluyor; oturumda tek istek kuralı. |

## 8. Bağımsız eleştirmen ve tur 3

Eleştirmen yalnız metinleri ve ses kurallarını gördü, gerekçeleri görmedi.

**Kabul edilenler:**
1. **Onay metni belirsizdi (yüksek).**
   - "Duyurular" ve "fırsatlar" kalktı.
   - Kapsam, kanal ve geri alma yolu yazıldı.
   - Ayar anahtarıyla onay kutusunun kapsamı aynı.
   - Altında aydınlatma metni bağlantısı var.
   - **Nassim:** "'Kampanya' indirim çağrıştırır, oysa indirim yapmıyoruz." **Karar:** "kampanya" kalır. Yasal belirlilik için gönderilecek iletinin türü adıyla söylenmeli. İndirimsiz kampanya da kampanyadır (ör. yeni yıl yolculuğu).
2. **Ücretsiz kartta defter sınırı eksikti (yüksek).** Sınır yazıldı. "Bir yeni" yerine "yeni bir".
3. **Premium kartına sınırsız defter eklendi.** Durak satırına "geçtin" eklendi. Başlık değişti.

**Son metinler:**

| Yer | Metin |
|---|---|
| Başlık | Denemede yaptıkların |
| Satırlar | {n} hikâye bitirdin · {k} İngilizce kelime okudun · Defterinde {w} kelime · Yolculukta {s} durak geçtin |
| Ücretsiz kart | **Ücretsiz devam** · Her gün yeni bir hikâye açarsın. Serin, yolculuğun ve defterindeki kelimeler duruyor. Deftere 15 kelimeden fazlasını eklemek Premium'da. *(son cümle editörün kod doğrulamasına bağlı)* |
| Premium kart | **Premium** · Her gün istediğin kadar hikâye, bütün diziler ve klasikler, sınırsız defter. |
| Düğmeler | Premium'la devam et · Ücretsiz devam et |
| Onay kutusu (işaretsiz) | Yeni diziler, yeni özellikler ve Premium kampanyaları hakkında telefonuma bildirim gönderilmesini istiyorum. İstediğim zaman Profil > Bildirimler'den kapatabilirim. *(altında "Aydınlatma metni" bağlantısı)* |
| Ayar anahtarı | **Yenilikler ve kampanyalar** · Yeni diziler, yeni özellikler ve Premium kampanyaları için bildirim. İstediğin zaman kapatabilirsin. |
