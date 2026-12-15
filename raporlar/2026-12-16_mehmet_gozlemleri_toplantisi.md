# Mehmet'in 10 gözlemi: ekip toplantısı (16 Ara 2026, gece)

**İsteyen:** Mehmet, 16 Ara 00:35. "52 yayına girdi. Gözlemlerimi ilgili kişiler toplantıyla gözden geçirsin. **Amaç para kazanmak, bunu unutmayalım.**"
**Masada:** Steve (ürün, son kapı), Don (akış), Dieter (arayüz), BJ (davranış), Sean (gelir), Nate (veri), Paul ve Charles (metin, ölçme; 5 ve 8), Kent (geliştirme), Nassim (itiraz). Bağımsız göz: taslağı görmemiş ayrı alt ajan (kullanıcıya giden metinler, görünüm ve satış kararları).
**Kaynak:** Kod, Mehmet'in bilgisayarındaki depolar, yalnız okuma. Uygulama `origin/chore/release-1.0.5-52` (yayındaki 52), sunucu `origin/master` (yerel kopya, son fetch 13 Ara 23:11; sonrası görülmedi). Veri: depo raporları. Canlı veritabanı bu oturumda okunmadı; sayı gereken yerler editöre iş olarak yazıldı.

**Para çerçevesi (Sean, toplantının başında):** Uygulamada satış üç anda oluyor: (1) onboarding sonu ödeme ekranı, (2) günlük ücretsiz hak bitince yolculuk kartındaki "Premium'la şimdi oku", (3) kilitli içerik ve sınırlar (çeviri 25, defter 15). (2) ve (3)'ün ikisi de **okuru ertesi güne taşımaya** bağlı: okumayı bırakan kişiye satış anı hiç gelmiyor. Bu yüzden her gözlem iki soruyla tartıldı: okur daha çok okuyor mu, satış anına daha temiz mi geliyor?

---

## 1. "Okumaya devam et" hiçbir yerde görünmüyor; yolculuk zorunlu mu olsun?

**Kod (doğrulandı):**
- `home_page.dart:1084`: `ContinueReadingCard` yalnız `JourneyHomeCard`'ın **yedeği**. Sunucu yolculuk verince hiç çizilmiyor.
- `home_page.dart:1115, 1132, 1264`: yarıda kalan metinler (`_continueReadingIds`) vitrin ve raflardan **bilerek çıkarılıyor**.
- Sonuç: yolculuk dışında yarıda kalan bir metne ana sayfadan dönülemiyor. **Düzeltme (tur 4):** Kitaplar sekmesinde en üstte yarım kalan son kitabın rafı **var** (`book_list_page.dart:462`, `_buildContinueShelf`). Toplantıda "yok" demiştik, yanlıştı.
- **Ekibin hatası:** 10 Ara toplantısında "Kaldığın yer kartı zaten var" denip iş kapatıldı (`raporlar/2026-12-10_surum51_planlama_toplantilari.md:180`). Kart vardı ama yolculuk varken hiç görünmüyordu. Koda bakıldı, koşula bakılmadı.

**Veri (depoda, 10 Ara):** Kayıpların %28'i "metni açtı, bitirmedi" basamağında. Bırakanların ilerleme kaydı olanlarda 1. sayfada kalanlar en çok %75 (raporun kendi düzeltmesine göre üst sınır). Hiç okumadan gidenlerle birlikte kaybın %55'i değer görmeden gidiyor. Kaynak: `raporlar/2026-12-10_kullanici_kayip_noktalari.md`.

**Tur 1**
- **Don:** Yolculuğu seçmeli yapmak (her gelene "başlamak ister misin?" diye sormak) karar yükünü geri getirir; yolculuğun var oluş sebebi bu. Onboarding'e soru da eklenmez (Mehmet'in kuralı). Sorun yolculukta değil, devam yolunun kapanmış olmasında.
- **Sean:** Satış anı (2) yolculuğun günlük kilidinde doğuyor. Yolculuğu kaldırırsak en çok dokunulan satış düğmesi de gider. Keşfetmek isteyen için Kitaplar sekmesi zaten var.
- **Steve:** Yolculuk kalır, hep varsayılan. Üstüne tek bir kural: okurun yolculuk dışında yarıda kalmış, erişimi açık bir metni varsa, ana sayfanın en üstünde, yolculuk kartının üstünde **"Kaldığın yer"** kartı çıkar. Bu kart kuyruk T0000000000'daki H4 kartıyla (neden bıraktın kartının yerine) **aynı kart**: iki ayrı kart yapılmaz.
- **Dieter:** Ana sayfa yığılmasın diye kart tek satırlık kapak + iki satır + "Devam et". Yolculuk kartı altında aynen kalır.
- **Nate:** Şu soru veriyle cevaplanmalı: ödeyenler hangi yoldan geldi, yolculuk mu kitaplık mı? Cevap gelene kadar yolculuğu küçültmeyiz.

**Tur 2 (itiraz)**
- **Nassim:** "Kaldığın yer" kartı yolculuğu ikinci sıraya iter; okur yolculuğu bırakıp rastgele metinlere dağılır, günlük kilit (satış anı) seyrekleşir. **Cevap (Steve), kabul edildi:** kart yalnız şu koşulların hepsi tutunca çıkar. Metin yolculukta değil. Son 7 günde açılmış. En az bir sayfa okunmuş, bitmemiş. Okurun erişimi açık. Okur kartı aynı metin için 3 açılışta görüp dokunmadıysa o metin için bir daha çıkmaz; sayaç metin başına (tur 3). Yolculuk durağı yarıda kaldıysa ayrı kart çıkmaz, yolculuk kartının düğmesi "Devam et" olur.
- **BJ:** Kartta "neden bıraktın" sorusu kalırsa okur suçlanmış hisseder. **Kabul:** soru karttan tamamen çıkar (bkz. 5).

**KARAR 1 (tur 3 ile güncel: 14 gün, sayaç metin başına, kilitli metin için Premium değişkeni, Kitaplar'da "Yarım kalanlar" rafı):** Yolculuk zorunlu değil ama varsayılan kalır; "başlamak ister misin" sorusu yok. Ana sayfaya koşullu "Kaldığın yer" kartı gelir, H4 ile tek iş, sürüm 53. Yolculuk durağı yarıda kaldıysa kartın düğmesi "Devam et" olur.
**Ölçü:** Kartın gösterim ve dokunma oranı. Kartı gören okurlarda yarıda kalan metni bitirme oranı, 53 öncesi ve sonrası. Günlük kilide ulaşan okur sayısı düşmemeli (Nassim'in şartı).
**Veri işi (editör, salt okuma):** (a) Son 30 günde yarıda kalan metinlerin yüzde kaçı yolculuk dışı (tur 3, B21). (b) Gerçek ödeme yapan her müşterinin ödemeden önceki son 3 olayı. Hangi ekrandan geldi: onboarding, yolculuk kartı, kilitli kitap, sınır ya da seri?

## 2. "Yarın hatırlat"a basınca 22:00 kuruluyor ama uygulama yeniden açılınca düğme yine çıkıyor

**Kod (hata doğrulandı):**
- `journey_reminder.dart`: bildirimi kuruyor (kimlik 2010, okurun ilk okuma saati, yoksa 19:00), ama "kuruldu" bilgisini hiçbir yere **yazmıyor**.
- `journey_finish_panel.dart:194`: "Hatırlatma kuruldu" durumu yalnız ekranın belleğinde. Uygulama kapanınca kayboluyor, düğme baştan çıkıyor.
- Bildirim kuruludur; yalnız ekran bunu bilmiyor. Okur tekrar basarsa yeni bildirim eskisinin yerine geçer (aynı kimlik), çift bildirim olmaz.
- Mehmet'te 22:00 çıkması doğru: onboarding'de seçtiği okuma saati.

**KARAR 2 (Kent, itirazsız):** Kurulan hatırlatmanın zamanı ve durak kimliği cihazda saklanır. Kart açılınca bekleyen bildirim varsa düğme "kuruldu" hâlinde çizilir. Zamanı geçince ya da durak açılınca kayıt silinir. Sürüm 53, 3. maddeyle aynı iş.

## 3. "Yarın hatırlat" düğmesi çok geniş; sağdaki boşluğa zil + "Hatırlat"

**Tur 1**
- **Dieter:** Katılıyorum. Kartta şimdi iki tam genişlik düğme var, ikisi de aynı ağırlıkta görünüyor. Seviye ve "yarın açılır" satırlarının sağı boş. Oraya 44×44 pt dokunma alanlı zil, altında küçük yazı. Kart ~56 pt kısalır, ana sayfada vitrin yukarı çıkar.
- **Sean:** Kartta tek geniş düğme "Premium'la şimdi oku" kalır; satış anı netleşir. Ücretsiz yol kaybolmaz, yerinde ve görünür.
- **BJ:** Zil evrensel bir işaret. Ama kurulunca ne olduğunu söylemeli, yoksa "bastım mı?" diye tekrar basılır (2. maddedeki karışıklığın kaynağı bu).

**Tur 2 (itiraz)**
- **Nassim:** Ücretsiz yolu küçültüp Premium'u büyütmek karanlık desen sayılır mı? **Cevap (Steve), kabul edilmedi:** Ücretsiz yol aynı kartta, aynı yerde, adıyla duruyor; gizlenmiyor, yalnız boyu küçülüyor. README madde 9 testi: okur nasıl yaptığımızı bilse rahatsız olmaz. Şart: zilin yazısı her zaman görünür, yalnız simge olmaz.

**KARAR 3:** Zil düğmesi, sürüm 53. Metinler aşağıdaki son tabloda. Dieter'in kontrol listesine şunlar yazılır: zil yazısı küçük ekranda ve en büyük yazı boyutunda okunur olmalı, Premium düğmesinin yanında soluklaşmamalı.
**Ölçü ve geri alma:** 53 öncesi ve sonrası 4 hafta. Okunacak oranlar: hatırlatma kuran okur oranı, kartta Premium'a dokunma oranı, ücretsiz okurun ertesi gün dönmesi. Hatırlatma kurma oranı yarıdan fazla düşer ve ertesi gün dönüş de düşerse eski geniş düğmeye dönülür.

## 4. Gözlük, atkı, çay neye göre kazanılıyor? Mehmet henüz hiç kazanmadı

**Kural (SON TANIM, 12 Ara; kod #66/#67 canlıda):**
- Aşama = **bitirilen farklı yolculuk sayısı**. Seviye ve yolculuk türü fark etmez. Sıra sabit: 1. yolculuk gözlük, 2. atkı, 3. çay.
- Hangi yolculuğun bittiği önemsiz; sayı önemli. Bir yolculuk bir kez sayılır, aşama yalnız artar.
- Mehmet'in ekranında başlangıç yolculuğu 0/4: henüz bir yolculuk bitmediği için eşya yok. Kural doğru çalışıyor.

**Mehmet'in sorusu, farklı seviyede farklı yolculuk (Tur 1):**
- **Don:** Haklı bir nokta. Başlangıç yolculuğu 4 durak. Seviye yolculukları daha uzun (kodda 12 duraklı örnek var; gerçek uzunlukları editör veritabanından çıkaracak). İkinci eşya, ilkine göre çok daha geç gelebilir.
- **Sean:** Uzun yolculuk satış için kötü değil: ücretsiz okur günde bir durak açar, "atkıya 3 durak" hedefi Premium'la beklemeden okumanın somut sebebi olur. Ama sebep görünür olmalı.
- **Charles:** Seviyeye göre farklı eşya olursa A1 okuru "küçük" eşya alır, A1 okuru küçümsenmiş olur. Herkese aynı sıra kalsın.

**Tur 2:** **Nassim:** 12 durak ücretsiz okur için 12 gün demek; ikinci eşyaya ulaşan pek olmaz, ödül unutulur. **Cevap:** Uzunluk verisi gelmeden kural değişmez. Veri 8 duraktan uzun yolculuk gösterirse eşik "yolculuk sayısı" yerine "bitirilen durak sayısı" (ör. 4, 12, 24) olarak yeniden önerilir. Kabul.

**KARAR 4:** Kural şimdilik aynı. Yolculuk sayfasında "Yolun sonunda gözlük" satırı zaten var (52), yeterli. **Veri işi (editör):** Her yolculuğun durak sayısı. Kaç okur bir yolculuğu bitirdi ve 52'den beri `avatar_item_earned` kaç kez düştü?

## 5. "The Good Plates yarım kaldı, neden bıraktın?" kartı. Ne hissettirir, ne işimize yarar? Yerine yıldız

**Kod:** `abandon_reason_strip.dart`, olaylar `abandon_reason_shown/answered` (sürüm 51'den beri). Cevapların sayısı bu oturumda okunmadı.

**Tur 1**
- **BJ:** Okura "sen bıraktın, hesap ver" der. Ses kuralı 4 ihlali. Üstelik sorulduğu anda okur devam edemiyorsa (H3) iki kat kötü.
- **Charles:** Bu sorunun cevabı ancak yüzlerce cevapla anlamlı olur. Bırakma yeri (hangi sayfa, kaçıncı saniye) zaten davranıştan ölçülüyor ve daha güvenilir.
- **Paul:** Metin kalitesini ölçmek istiyorsak doğru soru, **bitiren** okura sorulan "nasıl buldun?". Mehmet'in yıldız önerisi bu.
- **Sean:** Kitap önizlemesinde "★ 4,6 · 52 okur" gibi bir satır, okurun metni açma kararını kolaylaştırır. Mağaza ve kitap uygulamalarında yaygın bir sosyal kanıt.
- **Nate:** İki tuzak var. (a) Az oyda puan gürültü olur: 3 kişiden 5,0. (b) Yalnız bitirenler oy verir, puanlar 4–5'e yığılır, metinleri ayırmaz. Bu yüzden içeride puanı bitirme oranıyla birlikte okuyacağız. Dışarıda yalnız yeterli oy varsa göstereceğiz.

**Tur 2 (itiraz)**
- **Nassim:** Uygulama içi yıldız, mağaza yorumu isteğine bağlanırsa ("5 verdiyse mağazaya yönlendir") Google'ın kuralını çiğneriz. **Kabul:** Google, inceleme penceresinden önce ya da açıkken okura soru sorulmasını, "uygulamayı beğendin mi?" gibi görüş sorularını da yasaklıyor ([Google Play In-App Review API](https://developer.android.com/guide/playcore/in-app-review)). Hikâye yıldızı mağaza yorumu isteğiyle **hiçbir koşulla bağlanmaz**; aynı ekranda da çıkmaz.
- **Nassim:** Okur metni bitirir bitirmez bir şey daha sorulursa bitiş ekranı uzar (bitiş → avatar → seri zaten var). **Kabul:** Yıldız bitiş ekranının içinde tek satır. Ayrı pencere değil, atlanabilir, dokununca kaybolur.

**KARAR 5:**
1. "Neden bıraktın?" sorusu kaldırılır, yerine 1. maddedeki "Kaldığın yer" kartı gelir. H4'teki "Ara vermenin bir sebebi var mıydı?" bağlantısı da yapılmaz. Sürüm 53.
2. Bitiş ekranında 5 yıldızlı değerlendirme satırı. Her metin için okur başına bir oy; önizlemede "Senin puanın" satırından değiştirilebilir. Sürüm 53. Sunucuda `ReadingTextRatings` tablosu ve ortalama.
3. Önizlemede puan **53'te gösterilmez** (tur 3, B28). Son 30 günde 20'den çok bitireni olan metin sayısı yeterliyse ayrı kararla açılır: en az 20 oy, yarım yıldız çizimi, tek ondalık, oy sayısı, filtre yok.
4. Panelde metin başına ortalama, oy sayısı ve bitirme oranı yan yana; içerik kararları buradan.
**Veri işi (editör):** 51'den beri `abandon_reason_answered` dağılımı ve gösterim/cevap oranı. Karar buna bağlı değil, kayıt için.

## 6. Seri kutlama ekranı (alevli, rozet ekranına benzeyen) görünmüyor

**Kod (doğrulandı):** Ekran **52'de var**: Flutter PR #18 (`3bb2b7ec`), 52 dalının içinde, `streak_milestone_page.dart`. Çıkma koşulları (`StreakMilestone.claim`):
- Seri tam **bir** artmalı. Önbellekten sunucuya atlama (0 → 5) kutlanmaz.
- Artış o gün o cihazda yapılmış bir etkinlikten gelmeli.
- Günde en çok bir kez, cihaz başına (`streak_celebrated_on`).
- Okuma sırasında beklenir, okuyucudan çıkınca gösterilir.

**Neden görünmedi? Bilinmiyor; olası nedenler (hipotez):**
- 52'yi kurduğundan beri serisi bir artmamış olabilir: o gün zaten serisi işlemiş, ya da seri kırılıp 1'den başlamış ve telafi gelmiş.
- Aynı gün test derlemesinde kutlama görülmüş, cihazdaki "bugün kutlandı" kaydı kalmış.
- Misafir hesapta sunucunun döndüğü seri ile cihazdaki seri farklı.

**KARAR 6 (Kent):** Varsayımla düzeltme yok. Editör Mehmet'in hesabında 52'den beri `streak_celebration_shown` olayına ve seri geçmişine bakar, nedeni yazar. Kod hatası çıkarsa 53'e girer. Mehmet'ten bir şey istenmiyor.

## 7. Okuma ekranında ekran kapanmasın

**Kod (`screen_awake_controller.dart`):**
- Ses çalarken ekran açık kalıyor.
- Ses yokken son dokunuştan sonra sayfanın beklenen okuma süresi kadar (en az ~90 sn) açık tutuluyor, sonra telefonun kendi kilidi devreye giriyor.
- **Asıl sorun:** Ekran kilitlenince ya da uygulama arka plana gidince ses **duruyor** (`advanced_reader_page.dart:1270`, `StopSpeech`).
- Bu sınır 10 Kasım'da konmuştu: telefon okuyucuda bırakılınca hiç kilitlenmiyordu.

**Tur 1**
- **Don:** Mehmet haklı. Okur metni dinlerken telefona bakıyor; ses bir sayfa bitip dururken ekran kararıyor, kilit açılınca ses de durmuş oluyor.
- **Kent:** Sınırı tamamen kaldırmak, okuyucuda unutulan telefonun pilini bitirir (eski hata). Orta yol: okuyucu açık ve önde olduğu sürece ekran açık; **10 dakika** hiç dokunma ve ses olmazsa bırak.
- **Sean:** Daha büyük fırsat ekran kapalıyken dinlemek: "podcast gibi dinle". Premium için güçlü bir değer olabilir. Ama önce sesin ne kadar kullanıldığını bilmeliyiz.

**Tur 2:** **Nassim:** Arka planda dinleme 53'e sıkıştırılırsa okuma süresi ve XP doğrulaması bozulur (süre yalnız önde sayılıyor). **Kabul:** 53'te yalnız ekran süresi değişir. Arka planda dinleme ayrı karar, veriden sonra.

**KARAR 7:** Okuyucuda ekran, son dokunuştan ya da sesin bitmesinden **10 dakika** sonraya kadar açık kalır; düşük güç modunda eski süre geçerli. Sürüm 53. **Açıkça:** 53'te ekran kilitlenince ses yine durur; bu ayrı bir iş. Arka planda dinleme toplantısı XP ve süre doğrulamasının arka planda nasıl korunacağıyla birlikte hazırlanır. **Veri işi:** son 14 günde ses açılan okuma oturumlarının oranı (`audio_listened`). Oran anlamlıysa (%25 üstü) "ekran kapalıyken dinle" Premium özelliği olarak ayrı toplantıya gelir.

## 8. Okuma parçaları uzun mu? Kısa ve uzun metinlerin bitirme oranları

**Elde olan:** Güvenilir metin bazlı veri yok. 10 Aralık raporunun metin tablosu olay sayımı hatası yüzünden aynı raporun içinde geri çekildi; tur 1'de oradan sayı alınmıştı, silindi (tur 4). Bırakmanın ortanca 51. saniyede, çoğunlukla 1. sayfada olması (üst sınır) açılış sorununa işaret edebilir; hipotez.

**Tur 1**
- **Charles:** "Kısa metin daha çok bitirilir" beklenen bir sonuç; anlamlı olan **farkın büyüklüğü**. Seviye içinde karşılaştırmak şart: A1 metinleri hem kısa hem kolay, karıştırırsak uzunluğu değil seviyeyi ölçeriz.
- **Paul:** Metinleri kısaltmak kolay. Ama bitirme eşiği sayfa ise (1. sayfa), kısaltmak yerine açılışı güçlendirmek gerekebilir. Veri ikisini ayırmalı.
- **Sean (para):** Kısa metin = günde daha çok bitiş = daha çok kutlama ve seri. Ama ücretsiz okur günde bir metin açabiliyor; metin kısalırsa ücretsiz okurun bir günlük değeri de kısalır, Premium'a ihtiyaç artabilir ya da okur "bu kadar mı" deyip gidebilir. İkisi de mümkün, veri karar verir.

**Anlamlı fark tanımı (Charles, Nate onayladı):**
- Aynı seviyede metinler kelime sayısına göre üç dilime ayrılır.
- Kısa dilimin bitirme oranı uzun dilimden **en az 10 puan** yüksekse ve iki dilimde de **en az 100 başlatan** varsa, uzunluk anlamlı sayılır.
- Bırakma sayfası da yazılır: bırakmaların çoğu 1. sayfadaysa uzunluk değil açılış sorunu.

**KARAR 8:** Karar veriden sonra verilir. Editöre salt okuma işi (aşağıda). Sonuç gelene kadar yazar ekibine giden yeni metin siparişlerinde uzunluk aynı kalır. Sonuç anlamlı çıkarsa yeni hedef uzunluk Paul'den, metin seviyesi denetimi Charles'tan geçer.

## 9. Baba Yaga son sayfada vurgu kayıyor (kalın başlık)

**Kod:**
- `reader_text.dart`: `**kalın**` ve `### başlık` işaretleri ekrandan önce kırpılıyor; vurgu ve sayfalama kırpılmış metne göre hesaplanıyor.
- Sunucu cümleleri ayrı bölüyor (`SentenceUtils`). Ses klipleri sunucunun cümle sırasına bağlı.
- **Hipotez:** Son sayfadaki kalın satır sunucuda ayrı cümle sayılıyor, istemcide sayılmıyor (ya da tersi); bu yüzden ses doğru yerde, vurgu bir cümle kaymış.
- Baba Yaga'nın metni veritabanında, bu oturumda okunmadı.

**KARAR 9 (Kent):** Editör, Baba Yaga (1045) son sayfasında sunucu cümle listesi ile istemcinin vurgu aralıklarını yan yana çıkarır, nedeni bulur ve düzeltir. Aynı durumun başka metinlerde olup olmadığını tarar (son sayfasında `**` ya da `#` geçen metinler). Sürüm 53, düzeltme sunucu tarafındaysa sürüm beklemez.

## 10. Eşya kazanınca kutu açılışı, ses, "Kullan", profilde eşya tak-çıkar

**Şimdiki tasarım (SON TANIM, 52):** Yolculuk bitince avatar 600 ms'de yeni hâline geçiyor, yazı yok. Ekip bunu ekran yığılmasın diye sade tutmuştu (bitiş → avatar → seri).

**Tur 1**
- **BJ:** Mehmet haklı: 600 ms'lik sessiz geçiş, 4 ya da daha çok günlük emeğin ödülü için az. Kazanma anı okurun "başardım" dediği an. Bunu hissetmeyen okur eşyayı kovalamaz. Kutu açılışı bu hissi verir.
- **Dieter:** Rozet kutlamasının kâğıdı ve halkaları üstünde bir hediye kutusu. Kapak açılır, eşya yükselir, avatara ön izleme olarak takılır. Toplam ~2,5 sn, dokununca atlanır. Altta iki düğme (son metinler tabloda). Ses kısa bir kutu açılışı. Telefon sessizdeyse ya da uygulamanın sesi kapalıysa çalmaz (tur 3'te düzeltildi). Titreşim `mediumImpact`.
- **Sean:** Eşya görünür bir hedef olursa (yolculuk sayfasında "atkıya 3 durak") Premium'la beklemeden okumanın sebebi olur. Kutlamanın kendisi **satış yapmaz** (K64 kuralı: satan kutlama kutlama olmaktan çıkar).
- **Don:** Profilde "Eşyalarım" alanı: kazanılan her eşya ayrı ayrı takılıp çıkarılır, kazanılmamışlar silik ve kilitli görünür, "Yolun sonunda" yazar. Şimdiki tek anahtar ("Eşyalarım görünsün") bunun yerine geçer.

**Tur 2 (itiraz)**
- **Nassim:** "PUBG sandığı" rastgele ödül çağrıştırır. Rastgele ödül kumar dinamiği; çocuk ve genç kullanıcıda risk, mağaza incelemesinde de dikkat çeker. **Kabul:** İçerik rastgele **değil**: kutudan ne çıkacağı yolculuk sayfasında önceden yazıyor. Görsel dil "hediye paketi"; "sandık", "şans", "nadir" kelimeleri ve parıltı/ışık patlaması yok.
- **Nassim:** Kutlama sırası uzuyor: bitiş + kutu + seri, üç tam ekran. **Kabul:** Kutu açıldığı gün seri kutlaması kısa hâliyle (başlık + şerit, alev animasyonu yok) gösterilir. Rozet penceresi o gün çıkmaz, ertesi açılışa kalır.
- **Kent:** Görseller (6 hayvan × 3 eşya, takılı ve takılı değil) ve ses dosyası lisans ister. **Kabul:** ses ücretsiz lisanslı kütüphaneden ya da üretilmiş, lisansı depoya yazılır.

**KARAR 10:** Kutu açılışı, "Avatarıma ekle" ve profilde eşya göster/gizle. Bu tasarım işi, kod değil. **Tur 3:** tasarım karar 4'ün verisinden sonra başlar (B36). Dieter ve BJ prototipi `raporlar/veri_2026-12-16_kutu/` altına yapar, Mehmet'e video olarak gider. **Mehmet onaylamadan kodlanmaz** (yeni format; Reels'teki "karar vermeden üretme" kuralının uygulamadaki karşılığı). Hedef sürüm 54.
**Ölçü:** Eşya kazananlarda bir sonraki yolculuğun 1. ve 2. durağını açma oranı, kutu öncesi ve sonrası. Kutudan sonraki 7 günde Premium alımı, sayı küçük, yalnız not.

---

## Kullanıcıya giden metinler (SON HÂL, tur 3; bağımsız gözden sonra)
| Yer | Metin |
|---|---|
| Zil, kurulmamış | boş zil simgesi, altında "Hatırlat" |
| Zil, kurulmuş | dolu zil, altında "Bugün {saat}" ya da "Yarın {saat}" (her çizimde cihazın tarihine göre hesaplanır) |
| Kurulunca kısa ileti | "Tamam, yarın saat {saat} için hatırlatma kurduk." (saat ekli yazılmaz: "19:00'te" yanlış olur) |
| Bildirim izni yoksa | "Hatırlatmak için bildirim izni gerekiyor. Ayarlardan açabilirsin." Düğme: "Ayarlara git" |
| Kurulmuşken zile dokununca | "Yarın saat {saat} için hatırlatma kurulu." Düğmeler: "Tamam" / "Vazgeç" |
| Vazgeçince | "Tamam, hatırlatmıyoruz." |
| Kaldığın yer kartı | Üst: "Kaldığın yer" · {Ad}. Alt: "Kaldığın yerden devam et." + ilerleme çubuğu. Sayfa sayısı yazılmaz (sayfa yazı boyutuna göre değişiyor, söz tutulmaz). Düğme: "Devam et" |
| Kaldığın yer, deneme bitince kilitlenen metin | Üst aynı. Alt: "Bu hikâye Premium'da. İstersen kaldığın yerden devam edelim." Düğme: "Premium'a bak" |
| Yolculuk, durak yarıda | Düğme: "Devam et" |
| Bitiş ekranı yıldız satırı | "Bu hikâyeyi nasıl buldun?" + 5 yıldız |
| Oydan sonra | "Sağ ol, puanın kaydedildi. İstediğin zaman değiştirebilirsin." |
| Önizleme, okurun kendi oyu | "Senin puanın: ★★★★☆" (dokununca değişir) |
| Önizleme puanı (karar 5.3'teki şart sağlanırsa) | "★ 4,6 · 52 oy" |
| Kutu ekranı başlığı | "{n} hikâye, bir yolculuk. Gözlük artık senin." (atkın, çayın: her eşyanın eki ayrı yazılır, türetilmez) |
| Kutu ekranı düğmeleri | "Avatarıma ekle" / "Şimdi değil"; altta küçük: "Eşyalarım'dan istediğin zaman ekleyebilirsin." |
| Profil alanı | "Eşyalarım"; her eşyada "Göster" / "Gizle" |
| Kilitli eşya | "1. yolculuğu tamamlayınca", "2. yolculuğu tamamlayınca", "3. yolculuğu tamamlayınca" |
| Hata: oy kaydedilemedi | "Puanını şu an kaydedemedik. Birazdan tekrar dener misin?" |
| Hata: hatırlatma kurulamadı | "Hatırlatmayı kuramadık. Birazdan tekrar dener misin?" |

## Bağımsız göz (taslağı görmemiş alt ajan, 40 bulgu) ve tur 3
Ekip her bulguyu karara bağladı. Koda dayanan iddialar yeniden kontrol edildi: okuma ilerlemesi sayfa numarası olarak saklanıyor (`last_read_manager.dart`, `pageIndex`), eşyalar varsayılan olarak avatarda görünüyor (`avatar_store.dart`, `avatarItemsHidden`).

**Kabul edilenler (metinler yukarıda):**
- **A1–A17, metinler:** Çoğu kabul edildi. "Yarın {saat}'te" eki yanlıştı: 19:00 ve 20:00'de "-de" gerekir. "Bitti" kelimesi ses kuralı 4'e aykırıydı. "52 okur" yanlıştı, sayı oy sayısı. "Tak" çay için yanlış Türkçeydi. Mehmet'in kendi kelimesi "Kullan"dı; ekip gerekçe yazmadan "Tak"a çevirmişti. Ayrıca sayfa sayılı satır söz tutmuyordu, kilitli eşyadaki "Yolun sonunda" yanlış yolculuğu gösteriyordu ve izin ile hata metinleri eksikti.
- **B19, zil:** Ölçü ve geri alma eşiği eklendi (aşağıda karar 3'e ek).
- **B21, kart:** "Yarıda kalanların yüzde kaçı yolculuk dışı" veri işine eklendi. Düşük çıkarsa öncelik yolculuk kartının "Devam et" düğmesine kayar.
- **B23, B24, kart koşulları:** Sayaç metin başına; yeni metin yarıda kalınca sıfırlanır. Süre 7 değil 14 gün.
- **B25, kilitli metin:** Deneme bitince kilitlenen yarım metin için ayrı kart değişkeni (yukarıdaki tablo). Ses kuralı 5'e uygun, ölçülür.
- **B26, Nassim'in şartı:** Günlük kilide ulaşan ücretsiz okur oranı 53'ten sonraki 4 haftada 53 öncesinin 5 puan altına düşerse kartın koşulları daraltılır (yalnız son 3 gün).
- **B27, Kitaplar sekmesi:** "Yarım kalanlar" rafı eklenir, sürüm 53. Kart kapansa da yarım metne dönüş yolu kalır.
- **B28, yıldız eşiği:** Önizlemedeki puan satırı **ertelendi**. Önce veri: son 30 günde 20'den çok bitireni olan metin sayısı. Yıldız 53'te toplanır, içeride Bayes ortalamasıyla okunur.
- **B29, gösterim:** Eşiği geçen her metnin puanı gösterilir, filtre yok.
- **B30, Apple:** Apple da uygulama içi yorum istemini kendi API'siyle sınırlıyor, özel yorum istemlerine izin vermiyor ([App Review Guidelines 5.6.1](https://developer.apple.com/app-store/review/guidelines/#5.6.1)). Kod kuralı: hikâye puanı `requestReview` koşullarında hiç kullanılmaz; yıldız verilen oturumda mağaza yorum istemi çağrılmaz.
- **B31, oy değiştirme:** Önizlemede "Senin puanın" satırı, dokununca değişir.
- **B32, içerik kararı:** En az 20 oyu olan, ortalaması 3,5'in ve bitirme oranı %40'ın altında kalan metin Paul'e yeniden yazıma gider.
- **B33, B34, ekran:** Karar 7 açıkça yazıldı: 53'te ses kilitlenince yine durur, bu ayrı iş. Düşük güç modunda eski süreye (~90 sn) dönülür. 10 dakika, sayfa sürelerinin üst sınırının (editör `maxPageBudget` değerini yazar) rahat üstünde seçildi.
- **B36, kutu önceliği:** Kutu tasarımı karar 4'ün verisinden sonra başlar. 4 haftada beklenen eşya kazanan sayısı 100'ün altındaysa öncelik düşer; kaynak yolculuğa ulaşmayı artıran işlere (H1, kaldığın yer) gider.
- **B37, ses:** Koşul "sessiz **ya da** uygulama sesi kapalı" olarak düzeltildi. Kutu sesi, telefonun sessiz anahtarına uyan ayrı bir ses oturumunda (ambient) çalar.
- **B38, kutu:** Eşyanın silueti ve adı açılıştan önce kutunun üstünde görünür. Sahte belirsizlik yok.
- **B39, rozet:** Rozet ertesi güne taşınmaz; aynı gün, kutunun ardından kısa şerit hâlinde gösterilir.
- **B40:** Gece yarısından sonra gün yeniden hesaplanır (A2 ile çözüldü). "Turlarda elenenler" bölümü eklendi.

**Reddedilenler ve gerekçesi:**
- **B22, kart ve zil için %10–20 kontrol grubu: reddedildi.** Mehmet'in kuralı (9 Ara): "küçük örneklemli tek seferlik testler yerine en iyi uygulamayla bütün olarak düzenle, kararlı ölçüyle uzun pencerede değerlendir". Ayrıca okurun bir kısmından iyileştirmeyi saklamak istemiyor (11 Ara, hatırlatma tutma grubu reddi). 53 bütün olarak çıkar, 4 haftalık pencerede okunur, sonuçlar "nedensel değil" diye işaretlenir. Nassim bu kararın altına şerh düştü: "53'teki yedi değişikliğin hangisinin işe yaradığını hiçbir zaman bilemeyeceğiz."
- **B35, "ekran kapalıyken dinleme" Premium olmasın: karar ertelendi.** Veri gelince ayrı toplantıda tartılır; şikâyet riski o toplantının gündemine yazıldı.

**Mehmet'e çıkan (B18):** Okurun onboarding'de kendi seçtiği okuma saati 22:00 ise hatırlatma 22:00'de gelir. README madde 9 ise "09–21 dışında bildirim yok" diyor. Kural, bizim gönderdiğimiz bildirimler için yazılmıştı. Bu bildirimi ise okur kendisi kuruyor, saatini de kendisi seçmiş. Ekibin önerisi: okurun kendi seçtiği saat kuralın dışında kalsın ve madde 9'a bu istisna yazılsın. Ekip kendi kuralını sessizce esnetmiyor; karar Mehmet'in.

## Turlarda elenenler
- "Okuma yolculuğuna başlamak ister misin?" sorusu (madde 1): karar yükünü geri getirir ve onboarding kuralına aykırı.
- "Neden bıraktın?" kartı ve H4'teki "Ara vermenin bir sebebi var mıydı?" bağlantısı (madde 5).
- Sayfa sayılı "{n} sayfa okudun, {k} sayfa kaldı" satırı: sayfa, yazı boyutuna göre değişiyor.
- "Yarın {saat}'te" eki, "Hatırlatma kaldırıldı.", "Sağ ol." (tek başına), "52 okur", "Yolculuğun bitti. Gözlüğün hazır.", "Tak", "Yolun sonunda".
- Önizlemede puanın 53'te gösterilmesi: veri gelene kadar ertelendi.
- Seviyeye göre farklı eşya (madde 4): A1 okuru küçümsenmiş hisseder.
- "Sandık" dili, rastgele ödül, parıltı patlaması (madde 10).
- Okuyucuda ekran kilidinin tamamen kaldırılması: telefon okuyucuda unutulunca pil biter; 10 dakika sınırı kondu.
- Kart ve zil için kontrol grubu: Mehmet'in kuralı.

## Öncelik ve sürüm (Steve, para etkisine göre)
| Sıra | İş | Neden önce | Sürüm |
|---|---|---|---|
| 1 | H1 (yolculuğun 1. durağı ücretsiz) + H2 ara çözümü, sunucu | Yerel kopyada `master`'da görünmüyor (13 Ara 23:11'e kadar). 52'de ilk durağa gelen her yeni okur "Premium'la şimdi oku" görüyor. Satış değil kaçış: ilk hikâyeyi okumadan ödeme isteniyor | sunucu, sürüm beklemez |
| 2 | Kaldığın yer kartı + "neden bıraktın" kaldırma (1, 5.1) | Kaybın en büyük basamağı (yarıda bırakma) | 53 |
| 3 | Zil + hatırlatma kalıcılığı (2, 3) | Satış düğmesi netleşir, ücretsiz yol doğru çalışır | 53 |
| 4 | Baba Yaga vurgusu (9) | Okuma deneyiminde görünen hata | 53 / sunucu |
| 5 | Ekran 10 dk açık (7) | Küçük iş, dinleyen okuru tutar | 53 |
| 6 | Yıldız değerlendirme (5.2, 5.4), önizlemede gösterim sonra | İçerik kararlarına veri | 53 |
| 7 | Seri kutlaması teşhisi (6) | Önce neden | salt okuma |
| 8 | Kutu açılışı ve eşya alanı (10) | Önce karar 4 verisi, sonra tasarım ve Mehmet onayı | 54 ya da sonrası |
| — | Veri işleri (1, 4, 5, 7, 8) | Kararların dayanağı | salt okuma, hemen |

## İtirazlar
Her maddenin "Tur 2" bölümünde, kabul edilip edilmediğiyle birlikte.

---

## Tur 4: Mehmet'in kararı ve bağımsız denetim (16 Ara 00:51 sonrası)

**Mehmet'in kararı (00:51):** "Kullanıcı kaçta isterse o saatte bildirim gider." B18 kapandı.
- README madde 9 güncellendi: okurun kendi seçtiği saatteki hatırlatma kuralın dışında. Gece bandı (09:00–23:00 dışı) yalnız saatini bizim seçtiğimiz bildirimlere uygulanır.
- Koddan çıkan iki iş:
  - Uygulama okurun seçtiği hatırlatmayı zaten o saatte kuruyor (`notification_service.dart:37`).
  - **Sunucu kurmuyor.** `NotificationDispatchService.cs:459` genel bandın dışındaki her push'u atlıyor. Onboarding'de "Sabah" seçenin saati 08:00, push'u 09:00'da gidiyor. 23:00 sonrası seçen hiç push almıyor. `MobileController.cs:227` seri saatini 09–22 dışında reddediyor.
  - Bu kısıtlar okurun kendi seçtiği saatler için kalkıyor.

**Bağımsız denetim** (taslağı görmemiş ayrı alt ajan, 26 bulgu). Mehmet'in sorusu: "Hata yaptık mı, unuttuğumuz yer var mı, vasat iş yapıyor muyuz?"
- Denetçinin hükmü: "vasatın biraz üstünde, ama para hedefine göre zayıf". Ekip bu hükmü kabul etti.
- Ekibin kendi koda karşı kontrolü üç hata daha buldu:
  - Kitaplar sekmesinde "devam" rafı var; toplantıda "yok" demiştik.
  - Hatırlatma bildiriminin başlığı ("Hikâyen açıldı: {title}") bildirim kuralı 4'e (ad yalnız gövdede, Türkçe) ve kural 8'e (22 karakter) aykırı.
  - Sunucunun gece bandı, yukarıda.

### Hatalarımız (kabul)
1. **Satışa en doğrudan dokunan işi unuttuk.** Deneme sonu ekranı ve izin altyapısı (T00000000) 53'e planlıydı; toplantıda hiç anılmadı. Kendi 13 Aralık raporumuz "satış etkisi buradan gelir" diyordu. **53'te 1. sıraya alındı.**
2. **H3'ü unuttuk:** Bir kez açılan metin sonradan kapanıyordu. Düzeltme #70 ile 13 Ara 23:11'de `master`'a birleşti. Canlıda olup olmadığı doğrulanacak. Yeni kartın "Bu hikâye Premium'da" hâli H3 canlıda doğrulanmadan açılmaz; aksi hâlde okurun açtığı metni ona satarız.
3. **H1 (yolculuğun 1. durağı ücretsiz) kodlanmamış görünüyor.** Yerel depoda bu iş için dal ya da commit yok; son fetch 13 Ara. 52'de yeni okur ilk durakta "Premium'la şimdi oku" görüyor olabilir. **Sunucuda en önce bu yapılacak.** Dağıtım için Mehmet'in "yap"ı gerekiyor. Bunu Mehmet'e ayrıca sormamıştık.
4. **Kuyrukta birbiriyle çelişen üç madde bıraktık:** H4 kartı, T000000000.3 ("ücretsiz durakta Premium kelimesi geçmez") ve karar 3. Editör yukarıdan aşağı işlediği için ikisini birden yapabilirdi. H4 ve T000000000.3 "[YERİNE GEÇTİ]" diye işaretlendi; tek geçerli tanım T00000000000.
5. **Karar 3, yazılı kuralımızı tek cümleyle ezdi:** "Teklif olan her ekranda ücretsiz yol aynı görünürlükte" (`ortak/butun_plan.md`). Kural açıkça değiştirildi (aşağıda, karar 3').
6. **"Bir derleme, bir konu" kuralını çiğnedik:** 53'e sekiz konu koymuştuk. Kapsam ikiye bölündü (aşağıda).
7. **Geri çekilmiş veriyi kullandık:** Karar 8'deki "Two Cups %59, Baba Yaga %40" ve "%75" sayıları. Silindi ya da düzeltildi.
8. **Karar 4'te eldeki veriye bakmadık.** Başlangıç yolculuğu 4, köprü 6 durak (`raporlar/2026-12-11_yolculuk_plani.md`). Başlangıcı bitiren okur %22 (18/83), köprüyü açan 0/18 (`raporlar/2026-12-11_profil_resmi.md`). Yani okurların beşte dördü ilk ödülü hiç görmüyor. "Kural doğru çalışıyor" deyip geçmek vasat bir cevaptı. Karar 4' aşağıda.
9. **Mehmet'in üç isteğini ölçülemeyen eşiklerin arkasına ittik:** kutu ("100 kazanan" eşiği pratikte hiç aşılmaz), önizleme puanı (tanımsız "yeterli"), arka planda dinleme (%25, kaynaksız). Bu, adı konmamış bir retti. Aşağıda düzeltildi.
10. **"Kullan" kelimesini gerekçesiz değiştirdik.** Mehmet "Kullan" demişti; "Tak" elendikten sonra da "Avatarıma ekle"ye geçtik. Tomris tur 4'te baktı: "Kullan" üç eşyada da doğru Türkçe. Mehmet'in kelimesi geri geldi.
11. **Metinler kendi içinde çelişiyordu:** Zilde "Bugün/Yarın" yazarken iletide sabit "Yarın" vardı. Hatırlatma saatinin kaynağı da iki farklı yazılmıştı. Kod: `dailyReminderHours.first`, yani onboarding dilimi (Sabah 8, Öğle 12, Akşam 20, Gece 22) ya da Bildirimler sayfasında seçilen saat; ikisi de yoksa 19:00.
12. **Karar 10, onaylı K64 alevini küçültüyordu** ve rozet için iki farklı kural yazmıştık. Düzeltildi: alev olduğu gibi kalıyor.
13. **Toplantı kuralları eksik kaldı:** mağaza durumu iki konsoldan okunmadı (yalnız Mehmet'in sözü var), Türkçe sorumlusu masada yoktu, Sean'ın "yaygın bir sosyal kanıt" sözü ve bazı eşikler kaynaksızdı. Eşikler aşağıda "başlangıç değeri, veriyle değişir" diye işaretlendi.
14. **10 Aralık'taki bir karar sessizce düştü:** "Yarım metin ikinci kez açılmazsa daha kısa metin öner". Karar 8'in verisine bağlandı.

### Kontrolde düzeltilen olgular
- **Okuma seriyi işletiyor.** `ReadingSessionService.cs:166`, XP kazanıldıysa. Kuyruktaki "seri yalnız quiz ve kelimeyle artar" notu yanlıştı, düzeltildi. Kenar durum: günlük XP tavanı dolduysa okuma seriyi işletmiyor olabilir. Karar 6 teşhisine eklendi.
- **Sesli okumada ekran kararmıyor:** ses sayfayı kendisi çeviriyor (`audio_controller.dart:1498`). Kararma sessiz okumada oluyor: sayfa süresi 90 sn ile 6 dk arası (`reading_session_tracker.dart:31–32`). 10 dakika bu en uzun sürenin üstünde (doğrulandı). Asıl kayıp, ekran kilitlenince sesin durması.

### Güncellenen kararlar (tur 4; önceki metinle çelişirse bunlar geçerli)

**Kapsam: iki derleme, her biri tek konu.**
| | Konu | İçerik |
|---|---|---|
| **Sunucu, sürüm beklemez** | Hatalar ve saat | H1, H3'ün canlıda doğrulanması, H2 ara çözümü, okurun seçtiği saatte push, Baba Yaga düzeltmesi sunucudaysa |
| **53** | **Satış anı ve devam yolu** | 1) Deneme sonu ekranı ve izin (T00000000). 2) Zil, kalıcılık ve saat değiştirme (karar 2, 3'). 3) Hatırlatma bildirimi metni. 4) "Kaldığın yer" kartı ve "neden bıraktın"ın kaldırılması (karar 1, K1a şartıyla). 5) H2 istemci etiketi. 6) Baba Yaga düzeltmesi istemcideyse |
| **54** | **Ödül ve okur sesi** | Eşya eşiği (4'), kutu açılışı ve "Kullan" (10'), eşya alanı, yıldız (5), ekran 10 dk (7) |

- 53 ve 54 arasında en az 2 hafta olacak. Böylece iki konunun etkisi kabaca ayrılır.
- Kontrol grubu yine yok. Mehmet'in 11 Aralık kuralı hatırlatmayı okurdan saklamamayı söylüyor; 9 Aralık ilkesi de bütün olarak düzenlemeyi istiyor. Denetçi ilkenin ilk kullanımında bir tutma grubu olduğunu hatırlattı. Ekip ret kararında kaldı. Nassim şerhini yineledi.

**Karar 3' (zil ve ücretsiz yol kuralı).**
- `ortak/butun_plan.md` kuralı açıkça değişti. Eski kural: "ücretsiz yol aynı görünürlükte". Yeni kural: "Ücretsiz yol aynı kartta, adıyla ve dokunulabilir hâlde görünür. Boyutu Premium düğmesiyle eşit olmak zorunda değil."
- Gerekçe: Mehmet'in kendi tasarım isteği (zil), satış anının netleşmesi ve README madde 9 testi (okur nasıl yaptığımızı bilse rahatsız olmaz).
- T000000000.3 ("ücretsiz durakta 'Premium' kelimesi geçmez") H1 ile anlamını yitiriyor: 1. durak artık hiç "yarın" olmuyor. 2. ve sonraki duraklarda "Premium'la şimdi oku" dürüst bir teklif, çünkü durak gerçekten yarın açılıyor.
- Zil kurulu hâldeyken dokununca üç seçenek: "Tamam", "Saati değiştir", "Vazgeç". Saat seçici her saati kabul eder (Mehmet 00:51).
- **Ölçü:** Taban küçük (10 Ara: bitiş ekranındaki soruya bir ayda 5 dokunuş). Bu yüzden oran yerine mutlak sayılar 4 hafta izlenir: zile dokunan, kartta Premium'a dokunan, ertesi gün dönen ücretsiz okur. Geri alma şartı: kartta Premium'a dokunma artmaz **ve** ertesi gün dönüş düşerse eski geniş düğmeye dönülür.

**Karar 1' (kart).**
- Kart koşulu: 14 gün. Birden çok yarım metin varsa en son açılan gösterilir.
- **Şart (K1a):** Son 30 günde yarım kalan metinlerin %25'ten azı yolculuk dışıysa kart yapılmaz. Bunun yerine yalnız yolculuk kartındaki "Devam et" yapılır ve Kitaplar'daki mevcut raf son 3 yarım metni gösterecek şekilde genişler.
- "Yarım kalanlar" adıyla yeni bir raf yapılmıyor (raf zaten var).
- Ölçü: yarıda kalan metnin 7 gün içinde bitirilme oranı, 53 öncesi ve sonrası. Bu ölçü kartı görmüş olmayı gerektirmiyor.

**Karar 4' (eşya eşiği, ekip kararı, hipotez).**
- Gözlük: ilk yolculuğun **2. durağı** bitince.
- Atkı: ilk yolculuk bitince.
- Çay: ikinci yolculuk bitince.
- Gerekçe: Okurların %78'i başlangıç yolculuğunu bitirmiyor. İlk ödül ilk iki günün içine çekiliyor, böylece "başardım" hissi dönüş kararından önce geliyor.
- Görseller birikimli (`{hayvan}_{0,1,2}`), sıra değişmediği için yeni görsel gerekmiyor. Sunucu aşama hesabı değişir; geriye dönük atama aynı kuralla ve kutlamasız.
- Ölçü: 2. durağı bitirenlerde 3. durağa geçme oranı. Taban, 52 öncesi verisi.

**Karar 10' (kutu, "Kullan", eşya alanı).**
- Kutu ve "Kullan" 54'te yapılır. "100 kazanan" eşiği kaldırıldı: 4' ile gözlüğü çok daha fazla okur kazanacak.
- Tasarımı ekip verir (README: Mehmet'e soru değil, sonuç). K64'te olduğu gibi video Mehmet'e gösterilir.
- Kutu açılan gün K64 alevi **tam** hâliyle gösterilir. Rozet aynı gün kısa şerit olur, ertesi güne taşınmaz. Kutu başlığı yine "{n} hikâye, bir yolculuk. Gözlük artık senin." Gözlük ilk yolculuğun 2. durağında geldiği için gözlükte başlık şöyle: "İki hikâye geride kaldı. Gözlük artık senin." Tomris, "bitti" kelimesini ses kuralı 4 yüzünden kullanmadı.
- **Eşya alanı:** Görseller birikimli olduğu için eşyayı tek tek gösterip gizlemek yeni katmanlı görsel ister: 6 hayvan × eşya katmanları. Kent maliyeti 54 planlamasında yazar. O zamana kadar profilde eşyalar listelenir, hepsi birlikte göster/gizle (mevcut anahtar).

**Karar 5' (yıldız).**
- 54'te toplanmaya başlar.
- Önizlemede ortalama şu şartla açılır: en az 20 oyu olan metin sayısı 30'a ulaşınca. Gösterim yarım yıldızlı, Mehmet'in istediği gibi. "Yeterli" artık tanımlı.
- Olay: `story_rating_shown` eklendi.

**Karar 7' (ekran ve dinleme).**
- 10 dakika kuralı 54'te.
- **Arka planda dinleme Premium'a bağlanmaz.** Temel bir düzeltmeyi satışa çevirmek olur; denetçi ve Don aynı fikirde, ekip kabul etti. %25 eşiği kaldırıldı.
- Kent 54 planlamasından önce iş büyüklüğünü yazar. Öneri: dinleme süresi okuma süresinden ayrı sayılır, XP doğrulaması bozulmaz.

**Karar 8'.**
- Dilim başına başlatan eşiği 100 yerine **30**. Pencere 30 gün; yetmezse 60 güne uzar.
- Kısa ve uzun metin arasındaki 10 puan eşiği başlangıç değeri; veriye göre değişebilir.
- "Yarım metin ikinci kez açılmazsa daha kısa metin öner" kararı bu verinin sonucuna bağlandı.

**Karar 6'.**
- Teşhise iki soru eklendi: (a) okuma seriyi artırdı mı (XP tavanı), (b) Mehmet'in hesap kimliği. Hesap kimliğini editör panelden Mehmet'in e-postası ya da cihazından bulur; Mehmet'e sorulmaz.

### Son metin değişiklikleri (Tomris, tur 4)
| Yer | Metin |
|---|---|
| Kurulunca ileti | "Tamam, {Bugün/Yarın} saat {saat} için hatırlatma kurduk." |
| Kurulmuşken pencere | "{Bugün/Yarın} saat {saat} için hatırlatma kurulu." Düğmeler: "Tamam" / "Saati değiştir" / "Vazgeç" |
| Hatırlatma bildirimi | Başlık: "Yeni hikâyen açıldı" (19 karakter). Gövde: "{Türkçe ad} hazır. Yolculuğun kaldığın yerden devam ediyor." Türkçe ad yoksa: "Sıradaki hikâyen hazır. Yolculuğun kaldığın yerden devam ediyor." |
| Kutu düğmeleri | "Kullan" / "Şimdi değil"; altta küçük: "Eşyalarım'dan istediğin zaman kullanabilirsin." |
| Profil | "Eşyalarım"; tek anahtar "Eşyalarım görünsün" (54'te katman maliyeti netleşene kadar) |
| Kilitli eşya | Gözlük: "İlk yolculukta 2. hikâyeden sonra". Atkı: "İlk yolculuğu tamamlayınca". Çay: "İkinci yolculuğu tamamlayınca" |

### Turlarda elenenler (tur 4)
- Tek derlemede sekiz konu.
- "Kitaplar'a yeni Yarım kalanlar rafı" (raf zaten var).
- "100 kazanan" kutu eşiği.
- "%25 ses" eşiği ve "arka planda dinleme Premium" fikri.
- "Avatarıma ekle".
- "Hikâyen açıldı: {title}" bildirim başlığı.
- Rozetin ertesi güne taşınması.
- Kutu gününde alevin küçültülmesi.

### Mehmet'e çıkan
- Sunucu PR'ı (H1 + H2 ara çözümü + okurun seçtiği saatte push) hazır olunca dağıtım için "yap". Editör hazır olunca soracak.
- Başka soru yok.
