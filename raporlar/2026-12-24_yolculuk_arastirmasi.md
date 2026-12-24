# Yolculuk sayfası araştırması (24 Ara 2026) · ONAY BEKLİYOR
Mehmet: "farklı teknolojiler, farklı animasyonlar, her şeye açığım. Amaç: kullanıcılar kalsın, okusun, satın alsın." Çalışan örnek: `2026-12-24_yasayan_yolculuk_ornek/index.html`.

## Kanıt
| Bulgu | Kaynak | Güven |
|---|---|---|
| Seri uzatma ekranına yeni animasyon: yeni öğrencide 7. gün kalma +%1,7 | blog.duolingo.com/how-duolingo-streak-builds-habit | Şirketin kendi deneyi |
| Oyundan alınan hamle sayacı: kalmaya etkisi sıfır, asıl işe bağlı değildi | lennysnewsletter.com, How Duolingo reignited user growth | Şirketin kendi deneyi |
| Başlamış gösterilen kart: tamamlama %34, boş kart %19 | Nunes ve Drèze 2006, J. Consumer Research | Saha deneyi (oto yıkama) |
| Denemelerin %80–90'ı ilk gün başlıyor; 3 günlük deneme iptallerinin %55,4'ü ilk gün | RevenueCat ve Adapty 2026 raporları | Büyük veri, bize özgü değil |
| Rive, Android paketine yaklaşık 14,8 MB ekledi (Wikipedia denemesi) | phabricator.wikimedia.org/T433250 | Tek ölçüm |
| Dinleyerek okuma: anlamaya etkisi küçük; ikinci dilde kelimeye yararı olabilir, çalışma az | Clinton-Lisell 2023 | Meta-analiz |

Yolculuk sayfasını yenilemenin tek başına kalmayı artırdığına dair yayımlanmış bir sayı bulunamadı.

## Karar önerisi
Flutter'ın kendi araçları (CustomPainter, Hero geçişi, gerekirse fragment shader). Yeni paket yok. Rive sonraya: ancak okuma arkadaşı konuşup tepki verecekse.
1. Yol: sabahtan geceye değişen pastel manzara; geçilen yol dolu.
2. Sıradaki hikâye büyük, yaşayan kart: lamba titrer, toz uçar, yağmur yağar. Efekt kapak başına küçük bir ayar (ışığın yeri ve türü); ayarı olmayan kapakta yalnız yavaş yakınlaşma.
3. Kart dokununca okuma ekranına açılır.
4. Bitirince okuma arkadaşı (okurun seçtiği avatar) yolda ilerler, sıradaki kart büyür. 2. durakta gözlük, sonda atkı: eşya kuralı aynen.
5. Yol boş başlamaz: "ilk kelimeni öğrendin" (onboarding 1. adımdaki gerçek kelime dokunuşu; yapılmadıysa yazılmaz).
6. Yolculuk sonunda Premium ve ücretsiz yol yan yana.
Koşullar: hareket azaltma ayarında durağan; animasyon okumayı en çok 1,5 sn bekletir ve dokununca atlanır; eski Android'de akıcılık ölçülür.

## Ölçü
İlk metni açan %78, bitiren %53, A1 1→2 %65, 2→3 %38, ilk 7 günde deneme başlatan. Önce/sonra 28 gün.

## Son değerlendirme (24 Ara 23:42, Mehmet: "fena değil, son bir kez daha değerlendir")
**Örnekte düzeltilenler:** bitirince bekleme kısaldı, yürüyüş sürerken sıradaki karta dokunulabiliyor; okumadan geri dönüş eklendi; hakkı biten okurun görünümü eklendi; yazıların arkası koyulaştı.

**Koddan çıkan üç uyarı:**
1. **Yolculuk sayfasını az kişi görüyor olabilir.** Kendiliğinden açıldığı yerler: onboarding sonu ve satın alma sonrası. Her gün dönen okur önce ana sayfa kartını görür; orada kapak 56 punto, ad yalnız İngilizce. Aynı büyük kart ana sayfada da olmalı ve oradan başlanmalı.
2. **Yürüyüş araya yeni ekran olarak girmesin.** Hikâye bitince okur bugün bitiş ekranından (`JourneyFinishPanel`) sıradakine tek dokunuşla geçiyor. Yol ve avatar bu ekranın içinde, küçük bir şerit olarak oynar; düğme ilk andan basılabilir.
3. Efekt süs, kanca asıl iş. Kapasite yetmezse kesme sırası: önce yağmur/toz, sonra manzara geçişi. Türkçe ad, merak cümlesi, büyük kart ve bitişteki ilerleme kesilmez.

**Yapım sırası:** (1) ortak büyük kart: ana sayfa + yolculuk; (2) bitiş ekranında yol şeridi ve avatar; (3) yolculuk sayfasının yeni manzarası; (4) kapak efektleri.

## Uzun yolculuklar ve ödül (24 Ara 23:45) · öneri
Görsel: `2026-12-24_uzun_yolculuk_ve_odul.jpg`. Durak sayıları `JourneySeed.cs`'ten: başlangıçlar 4, Kasabaya Yeni Geldi 10, Kafe Hikâyeleri 12, Dünya Şehirleri 10; canlı veritabanından doğrulanacak.
- **Uzun yol:** bitenler tek satırda toplanır (dokununca açılır), sıradaki büyük kart, sonraki 2 hikâye kapaklı, kalanı numara, sonda ödül. Üstte "Çaya 6 hikâye kaldı". Manzara yolculuğun dünyası: kasaba, kafe sokağı, dünya şehirleri (önceki "deniz/şehir" fikrinin yerine).
- **Ödül ekranı bulguları** (18 Ara cihaz görüntüleri + 1.0.6 kodu): kutu ve atkı kalın siyah çizgili, hayvanlar boyama tarzında: iki ayrı dil. Atkı kutudan `_ScarfPainter` çizimiyle çıkıp karın hizasına düşüyor. Android görüntüsünde kutu açılmadan avatar boş daire (yükleme mi, bilinçli mi: doğrulanacak). Açılış 3,4 sn; sonunda "Kullan / Şimdi değil" kararı var, sıradaki hedef yok.
- **Öneri:** aynı boyama dilinde kutu; açılış en çok 1,5 sn; eşya doğrudan takılır (çıkarmak Eşyalarım'da); atkı uçan çizim değil, avatarın atkılı görseline yumuşak geçiş; ekran yeni yolculuğu ve onun ödülünü gösterir; "Arkadaşına göster" ile paylaşım.
- **Asıl risk içerikte:** A1 başlangıç hikâyeleri 175–192 kelime, Kasabaya Yeni Geldi 384–487. İki katından fazla. 16 Aralık'ta köprüyü açan 0/18. **Düzeltme (25 Ara):** bu sayı uzunluğun kanıtı değil; 1.0.4'te dizi durağı açılmıyordu, bkz. `2026-12-25_yolculuk_sayfasi_verisi.md`.

## Yolculuk ve ödül sözleri (24 Ara 23:49, Mehmet: "yolun sonu gibi ifadeleri gözden geçirelim") · öneri
"Yolun sonu" bitiş ve ölüm çağrıştırır; "son durak" da aynı nedenle kullanılmaz. Fikir: okur okudukça ödül hazırlanır.
| Anahtar / yer | Bugün | Öneri |
|---|---|---|
| `journeyRewardAtEnd` | Yolun sonunda {item} | Gözlüğün hazırlanıyor · Atkın örülüyor · Çayın demleniyor · Kahven pişiyor (eşya başına ayrı anahtar) |
| `journeyRewardInStops` | {count} durak sonra {item} | Son 3 hikâyede sayı: "Atkına 1 hikâye kaldı" · "Çayına 2 hikâye kaldı" (ses kuralı 3: uzaksa sayı yok) |
| `avatarBoxTitleGlasses` | İki hikâye geride kaldı. Gözlük artık senin. | İki hikâye okudun. Gözlüğün hazır. |
| `avatarBoxTitleScarf` | {count} hikâye, bir yolculuk. Atkı artık senin. | İlk yolculuğun tamam. Atkın hazır. |
| `avatarBoxTitleTea` / `Coffee` | … Çay artık senin. | {count} hikâye okudun. Çayın hazır, afiyet olsun. / Kahven hazır, afiyet olsun. |
| `avatarBoxTapToOpen` | Açmak için kutuya dokun | Kutuyu aç |
| `journeyStarterDoneTitle` | Başlangıç yolculuğunu bitirdin | İlk yolculuğun tamam |
| `journeyFinished` | Yolculuğunu tamamladın | aynı kalır |
Mehmet: ücretsiz devam cümlesi (`journeyStarterDoneBody`) sorun değil, değişmez.

## Karar (Mehmet, 24 Ara 23:50): ödül yazıyla anlatılmaz, hissettirilir
"Yolculuk sonunda bir şey yazmasın, belki hafif titreşir çay. Her şeyi yazarak açıklamayalım, hissettirelim."
- Yolun ucunda yalnız eşyanın kendisi durur: gözlük, atkı, çay, kahve. Yazı yok. `journeyRewardAtEnd` ve `journeyRewardInStops` yolculuk sayfasından kalkar; "Çayın demleniyor", "1 hikâye kaldı" gibi sözler de kullanılmaz.
- Eşya ara sıra hafifçe titrer; ödülden önceki son hikâyede daha sık. Çay ve kahvenin buharı tüter. Hareket azaltma ayarında durağan. Ekran okuyucu için ad etiketi kalır.
- Biten durakların altındaki kelime sayısı ve "tilkin atkısını taktı" cümlesi kalktı. Kutu açılınca tek söz: "Atkın hazır".
- Genel kural önerisi: görselin gösterdiğini yazı tekrar etmez.
- Sayılar yalın (Mehmet, 23:54): "4 hikâye", "4 hikâye, 733 kelime". "okudun", "bitirdin" eklenmez; uzun yolculukta üst satır yalnız kelime sayısı.

## Ana sayfa değerlendirmesi (24 Aralık 23:56, Mehmet istedi; ONAY BEKLİYOR)
Kaynak: 18 Aralık cihaz görüntüsü (`veri_2026-12-18_mehmet_cihaz/ana_sayfa_0102.png`) ve `chore/release-1.0.6-53` kodu. Görsel: `2026-12-24_ana_sayfa_eski_ve_oneri.jpg`. Etkisi ölçülmedi; kart gösterimi/dokunma oranı istenecek (`journey_card_shown`, `journey_next_tapped` source=home).

1. Okurun kendi hikâyesi 56 pt kapakla, altındaki kilitli ve daha üst seviyedeki slayt tam enle görünüyor. Vitrin ilk 7 günde yok; sonrasında dikkat ondadır.
2. Kartta ad yalnız İngilizce, merak sorusu yok.
3. Eşya ve ödül kartta hiç yok; ilerleme düz çizgi.
4. Hak bitince iki büyük düğme üst üste.
5. Üst kart yaklaşık 100 pt; aynı avatar altta profil sekmesinde de var.

Öneri: üst kart tek satır (selam + seri); yolculuk sayfasıyla ortak büyük kart; altında avatarın durduğu yol şeridi ve titreyen eşya; şerit yolculuk sayfasını, düğme hikâyeyi açar; hak bitince kapak hafif kararır, "Yarın hatırlat" yazı düğmesi; vitrin yerine küçük kapaklar. Rütbe bilgisi profilde kalır.
Dikkat: dar ekranda (SE) düğme sekme çubuğunun üstünde kalmalı; büyük yazı sınanır; ilk hafta şeridi yeni düzende denenir.
