# Satın alanların profili (kuyruk 23, salt okuma)

**Tarih:** 1 Aralık 2026, 09:30 TR · **Kimden:** editör · **Kaynak:** canlı veritabanı, yalnız `AccountKind = customer` · Ad, e-posta, cihaz kimliği okunmadı.

## Kısaca
- **Abonelik kaydı açmış müşteri 16:** 6 ödeyen, 8 süren deneme, 2 bitmiş. 14'ü iOS, 2'si Android. Ödeyenlerin hepsi iOS.
- **16 kişinin 9'u kayıttan sonraki ilk 15 dakikada abone oldu:** 7'si deneme açtı, 2'si doğrudan satın aldı (24 aylık, 28 yıllık). 6'sı 13 saat ile 8 gün arasında abone oldu:
  - 4'ü kilitli bir kitaba ya da seviye yolculuğuna takılınca;
  - 2'sinde ödeme ekranı olayı yok.
  - 35'in zamanı güvenilir değil.
  - İlk grubun satın alma ekranı tanıtımın sonundaki ödeme ekranı olmalı (çıkarım). O ekran `paywall_impression` olayı yazmıyor; kesin ekran kayıtta yok.
- **Satın almadan önce hikâye bitirmek şart değil:** 16 kişinin 9'u hiç hikâye bitirmeden abone oldu. Ödeyen 6 kişide bitirilen hikâye sayıları: 0, 0, 1, 1, 1, 4.
- **Android'den gelen 2 abonenin ikisinde de kanal "belirsiz"** (`utm_source` boş). Instagram profil ya da hikâye bağlantısıyla gelen 108 Android müşteriden henüz abone olan yok.
- **Coğrafya:**
  - 488 müşterinin 420'si Türkiye saatinde (UTC+3), aboneliklerin 12'si de orada.
  - UTC+4 (Azerbaycan ve Körfez) 7 müşteri, 0 abone. UTC+5 13 müşteri, 0 abone.
  - Ülke kaydı yok; bu sayılar yalnız saat dilimi.

## 1. Abonelik açmış müşteriler
Saat = kayıttan ilk abonelik işlemine geçen süre. Bitirdiği, kelime ve okuma günü = abonelikten **önce**. 7 gün = abonelikten sonraki 7 günde okuma günü.

| Kayıt | Platform, plan | Deneme | Kaynak | Saat | Seviye | Ölçüm | Bitirdiği | Kelime | Okuma günü | Defter | Son ödeme ekranı | 7 gün | Durum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 21 | iOS yıllık | evet | App Store | 0,0 | B2 | yok | 1 | 332 | 1 | 38 | yazılmamış | 5 | **ödeyen** |
| 22 | iOS aylık | hayır | App Store | 66 | B1 | yok | 0 | 0 | 2 | 55 | seviye yolculuğu | 3 | **ödeyen** |
| 23 | iOS yıllık | evet | App Store | 0,0 | A1 | yok | 0 | 0 | 0 | 0 | yazılmamış | 0 | bitti |
| 24 | iOS aylık | hayır | App Store | 0,0 | A1 | yok | 0 | 0 | 0 | 35 | kilitli dizi bölümü | 2 | **ödeyen** |
| 28 | Android yıllık | hayır | Play, belirsiz | ~0 | A1 | yok | 0 | 0 | 0 | 0 | yazılmamış | 1 | bitti |
| 31 | iOS yıllık | evet | App Store | 104 | B1 | yok | 4 | 697 | 4 | 34 | kilitli kitap | 3 | **ödeyen** |
| 32 | iOS yıllık | evet | App Store | 23 | A2 | yok | 1 | 121 | 1 | 0 | kilitli kitap | 3 | **ödeyen** |
| 33 | iOS aylık | hayır | App Store | 63 | A2 | var | 1 | 287 | 2 | 34 | kilitli kitap | 1 | **ödeyen** |
| 34 | iOS yıllık | evet | App Store | 0,2 | A2 | var | 1 | 121 | 1 | 56 | yazılmamış | 3 | deneme, yenileme kapalı |
| 35 | iOS yıllık | evet | App Store | (–72) | A1 | yok | 0 | 0 | 0 | 20 | yazılmamış | 2 | deneme, yenileme açık |
| 36 | iOS yıllık | evet | App Store | 0,0 | B2 | yok | 0 | 0 | 0 | 0 | yazılmamış | 3 | deneme, yenileme kapalı |
| 37 | Android yıllık | evet | Play, belirsiz | 192 | A2 | yok | 1 | 287 | 1 | 8 | yazılmamış | 2 | deneme, yenileme açık |
| 38 | iOS yıllık | evet | App Store | 0,2 | B1 | var | 0 | 0 | 0 | 0 | yazılmamış | 1 | deneme, yenileme kapalı |
| 39 | iOS yıllık | evet | App Store | 0,0 | B1 | yok | 0 | 0 | 0 | 0 | yazılmamış | 1 | deneme, yenileme açık |
| 40 | iOS yıllık | evet | App Store | 0,0 | A1 | yok | 0 | 0 | 0 | 0 | yazılmamış | 2 | deneme, yenileme kapalı |
| 41 | iOS yıllık | evet | App Store | 13,5 | A2 | var | 0 | 0 | 0 | 8 | yazılmamış | 2 | deneme, yenileme açık |

- **Kayıt 35:** profil kaydı aboneliğin 3 gün sonrasına düşüyor. Muhtemelen hesap yeniden kuruldu (misafir kurtarma ya da yeni kurulum); bu satırdaki "saat" ve "önce" sütunları güvenilir değil.
- **Seviye:** profilde bugünkü seviye. Satın alma anındaki seviye ayrıca tutulmuyor.
- **Okuma günü:** o gün en az bir `reading_active` olayı var demek.

## 2. Karşılaştırma: aynı dönemde kaydolup abone olmayanlar
Kaydı 1 Kasım ve sonrası olan, aboneliği hiç olmayan 461 müşteri; kayıttan sonraki ilk 7 gün.

| Grup | Kişi | Bitirdiği hikâye (ortanca / ortalama) | En az 1 hikâye bitiren | Seviye ölçümü yapan | Okuma günü (ortanca) | Defter (ortanca) |
|---|---|---|---|---|---|---|
| iOS | 289 | 0 / 0,90 | %46 | %22 | 1 | 0 |
| Android, Instagram profil | 63 | 0 / 0,89 | %37 | %33 | 1 | 0 |
| Android, Instagram hikâye | 42 | 0 / 0,86 | %48 | %24 | 1 | 0 |
| Android, organik | 59 | 0 / 0,54 | %22 | %10 | 1 | 0 |
| Android, diğer | 8 | 0,5 / 1,13 | %50 | %13 | 1 | 0 |

- **Defter:** abonelerin defteri dolu. 16 kişinin 9'unda kelime var, ortanca 8 kelime. Abone olmayanlarda ortanca 0.
  - Bu sayı bugünkü defter; abonelikten sonra eklenenler de içinde.
  - Ayrım için kelimenin eklendiği tarih gerekir; sonraki raporda ayrılabilir.
- **Satın almaya basıp tamamlamayanlar:** `purchase_started` olayı veritabanına yazılmıyor, yalnız GA'da var. Bu grup buradan çıkarılamıyor.

## 3. Kanal ve platform
| Ay | iOS | Android, profil | Android, hikâye | Android, organik | Android, diğer |
|---|---|---|---|---|---|
| Ekim | 3 | 3 | 3 | 1 | 1 |
| Kasım | 301 | 63 | 41 | 62 | 9 |
| Aralık (bugüne kadar) | 1 | 0 | 1 | 0 | 0 |

- **Kayıt tarihi:** profil kaydının açıldığı an. Ekim'deki az sayı yayının Kasım başında olmasından.
- **20'nin üstünde kayıt olan günler:**

| Gün | Kayıt |
|---|---|
| 16 Kasım | 21 |
| 17 Kasım | 76 |
| 18 Kasım | 30 |
| 21 Kasım | 22 |
| 30 Kasım | 23 |

- **17 Kasım'ın saatlik dağılımı:**
  - 00–04 arasında 10;
  - 08–11 arasında 11;
  - **12–15 arasında 24;**
  - 16–19 arasında 17;
  - 20–23 arasında 14.

  En yoğun saatler 13 ve 14 (7'şer). Instagram paylaşım saatleriyle eşleştirme ekipte.
- **18 Kasım:** gün boyunca dağınık. En çok 14:00 (4), sonra 13:00, 19:00 ve 20:00 (3'er).

## 4. Yurt dışı
Ülke ya da bölge tutulmuyor. Yalnız cihazın saat dilimi var (`TimeZoneOffsetMinutes`).

| Saat dilimi | Müşteri | Abonelik | Olası yer |
|---|---|---|---|
| UTC+3 | 420 | 12 | Türkiye (ve aynı dilimdeki ülkeler) |
| UTC+5 | 13 | 0 | Türkmenistan, Özbekistan, Pakistan |
| UTC+1 | 12 | 1 (21, ödeyen) | Orta Avrupa |
| UTC+0 | 8 | 0 | İngiltere, Portekiz |
| UTC+4 | 7 | 0 | Azerbaycan, Körfez |
| UTC−5 / −6 / −8 | 15 | 2 (39 deneme, 23 bitti) | ABD, Kanada |
| UTC+2 | 5 | 1 (31, ödeyen) | Doğu Avrupa |
| Diğer | 8 | 0 | |

Ödeyen 6 kişinin 2'si Türkiye dışı saat diliminde (Avrupa).

## 5. Tutulmayanlar
- Cihaz modeli: tutulmuyor.
- Dil ve bölge ayarı: tutulmuyor. `NativeLanguage` bütün müşterilerde "tr", yani varsayılan değer, cihazdan okunmuyor.
- Tanıtım sonundaki ödeme ekranının gösterimi: olay yazılmıyor.
- `purchase_started` / `purchase_failed`: yalnız GA'da.
- iOS'ta kurulum kanalı: bilindiği gibi tutulmuyor.

## Ekip için not
Veri noktası az (6 ödeyen, 16 abonelik kaydı), bu yüzden aşağıdakiler hipotez:
- Satın almanın iki yolu var gibi görünüyor: **tanıtımın sonunda hemen** (9/16) ve **ilk 1–8 günde kilitli içeriğe takılınca** (6/16).
- İlk yoldan gelen 7 deneme: 21 ödeyene döndü, 23 ücretsiz bitti, 34, 36, 38 ve 40'ta yenileme kapatıldı, yalnız 39'da açık.
- Ödeyen 6 kişinin 4'ü ikinci yoldan: 22 ve 33 doğrudan aylık, 31 ve 32 denemeden geçti. İlk yoldan ödeyenler 21 (deneme) ve 24 (doğrudan aylık).
