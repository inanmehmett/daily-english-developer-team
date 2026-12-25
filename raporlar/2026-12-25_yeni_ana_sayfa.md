# 19(b) Yeni ana sayfa (25 Ara 2026)

PR: Flutter #55 (`feat/home-journey-hero` → `chore/release-1.0.7-54`). Birleştirme ve sürüm Mehmet'in "yap"ıyla. Merak cümlesi için sunucu PR #94 gerekiyor; o gelmezse kartta `descriptionTr` çıkar.

## Yapılanlar
- Üst kart tek satır: selam ve seri. Avatar yalnız yolculuğu olmayan okurda selamın yanında küçük çıkıyor. Dönen büyük görsel ve "İLK HAFTAN · n/7" satırı kalktı.
- Büyük kart:
  - Kapak, Türkçe ad, tek merak cümlesi, seviye ve süre, "Okumaya başla". Düğme okuyucuyu doğrudan açıyor.
  - Altta yol şeridi: avatar, 2. durakta gözlük, sonda eşya. Eşyalar 6 sn'de bir titriyor, yazı yok. Şerit yolculuk sayfasını açıyor.
  - Hak bitince kapak kararıyor; kartta "Yarın açılır", "Premium'la şimdi oku" ve "Yarın hatırlat" çıkıyor.
  - Boy ekrana göre 340–452 pt. Yer yetmezse önce merak cümlesi düşüyor, sonra ad tek satıra iniyor.
- Kartın altında "Başka hikâyeler": okurun seviyesinden hikâyeler, bugün okuyabildikleri önde.
- Kartın içindeki hikâye değişiyor, yolculuk şeritte bekliyor. Sıra:
  1. Yolculuk dışında yarım bırakılmış bir hikâye varsa o çıkıyor ("Kaldığın yerden", düğme "Devam et").
  2. Sıradaki durak Premium kilitliyse seviyeden bugün okunabilen bir hikâye çıkıyor. Premium kapısı şeritte ve yolculuk sayfasında kalıyor.
  3. Aynı durak 3 ayrı günde görülüp açılmadıysa seviyeden başka bir hikâye çıkıyor. Bugün sayılmıyor; durak açılınca ya da değişince sayaç sıfırlanıyor. Yarın açılan durakta bu kural çalışmıyor; orada Premium kapısı ve hatırlatma kalıyor.
  4. Yolculuk bitince sunucu sıradaki yolculuğu zaten atıyor. Sıradaki yolculuk yoksa seviyeden bir hikâye çıkıyor.

  Rafta kartta çıkan hikâye tekrar edilmiyor.
- Ölçüm:
  - `journey_card_shown` olayına `hero_story` (resume / lockedStop / unopened / journeyDone) eklendi.
  - Yeni olay `home_hero_story_tapped`; `hero_story` ve `story_id` alanlarını taşıyor.

## Veri (salt okuma, canlı, 25 Ara)
| Soru | Sonuç |
|---|---|
| Premium kilitli durakta bekleyen ücretsiz müşteri | 6 (coffee-shop-stories 3. durak 2, new-in-town 3. durak 1, world-cities-b1 3. durak 2 ve 5. durak 1) |
| Bunlardan son 14 günde dönen | 6/6 |
| `journeyLocked` ekranı | 26 Kas'tan beri 12 gösterim, 1 satın alma ve deneme (6 Ara, müşteri) |
| Karşılaştırma: `journeyNext` | 52 gösterim, 1 satın alma ve deneme (24 Kas) |

Bu yalnız 1 veri noktası, ders değil. Kilitli durakta kartın değişmesi bu 6 okura her gün okunabilen bir hikâye veriyor. Satış kapısı şeritte duruyor.

## Doğrulama
- `flutter test`: 1654 geçti, 1 atlandı.
- Yeni testler: kart için 7, seçim kuralı ve gün sayacı için 10.
- Ekran görüntüleri: 375×667, 360×640, yazı 1,3, iki satırlık ad, yarın açılan durak, kilitli durak yerine hikâye, büyük yazıda "Kaldığın yerden". Kart hepsinde sığıyor.
- Gerçek iOS ve Android cihazda denenmedi; sürümden önce bütün ekranların görüntüsü verilecek.

## Açık kalanlar
- Şeritteki avatar fotoğraf avatarı seçenlerde çizimi gösteriyor.
- 4. gün kart ilk kareden hemen sonra duraktan başka hikâyeye geçebiliyor (sayaç diskten okunuyor).
- 3 gün ilk tahmin. Ölçü: raftan açma %28'in altına düşerse kart küçültülür.

## Ekip incelemesinden sonra (25 Ara gece)
- Sayaç: eskiden yalnız ana sayfa düğmesi sıfırlıyordu. Şimdi okuyucu her metin açılışında `HeroSeenDays.opened` çağırıyor; yolculuk sayfası, bildirim, okuyucudaki "sıradaki" ve kitap sayfası da sayılıyor. Test: yolculuk sayfasından açılan durak 3 gün sonra da kartta.
- Kart açılıştan sonra hikâye değiştirmiyor: sayaç `runApp`'ten önce diskten yükleniyor ve karar o açılış boyunca sabit kalıyor (gece yarısı geçse de).
- Sürüm 50'nin ekran görüntüsü testindeki eski vitrin slaytı kaldırıldı; silinen bileşene bağlıydı.
- Ekran görüntüleri: `raporlar/ekran_2026-12-25_ana_sayfa/` (7 durum).
- #94 birleşti ve canlıda (Railway `652b188c` SUCCESS, `/health` 200). #53 ve #54 sürüm dalına birleşti. Üçü birlikte: `flutter test` 1660 geçti, 1 atlandı.
- #55 birleştirilmedi (Mehmet). Mağazaya bir şey gönderilmedi.
