# Sabah sayımı · 30 Kasım 2026 (Pazartesi)

**Kimden:** editör (kuyruk 14) · **Saat:** 30 Kas 02:40 TR · **Kaynak:** canlı veritabanı (salt okuma) ve sunucu kaydı.

**Tanımlar:**
- "Müşteri" = hesap türü `customer`; testçi, geliştirici ve promosyon hesapları sayılmaz.
- "Ödeyen" = mağaza ortamı Production, ücretsiz verilmemiş, iade edilmemiş, deneme değil ve erişimi süren abonelik. #abonelikler mesajındaki "Ödeyen müşteri" sayısıyla aynı kural.
- "Dün" = 29 Kasım, Türkiye saatiyle 00:00–24:00.

## Özet
- **Ödeyen müşteri 6**, hepsi iOS: 3 yıllık, 3 aylık. 27 Kasım akşamı 5'ti. Dün kayıt 32 denemeden yıllık ücrete geçti.
- **Süren deneme 5:** dördü iOS, biri Android. Üçünün yenilemesi açık. İlk deneme bitişi 1 Aralık.
- **Dün 10 yeni müşteri:** 7 iOS, 3 Android.
- **Android derleme 50:** son 7 günde 15 müşteri, 26 Kasım'da 1'di. 27 Kasım'dan beri her gün yeni müşteri geliyor, yani yayın kullanıcıya ulaşıyor (veri noktası 4 gün).

## 1. Abonelikler (müşteri)
| Kayıt | Platform, plan | Durum | Yenileme | Dönem | Not |
|---|---|---|---|---|---|
| 21 | iOS yıllık | **Ücretli** | açık | 9 Kas 2026 → 9 Kas 2027 | |
| 22 | iOS aylık | **Ücretli** | açık | 3 Kas → 3 Ara | 3 Aralık'ta yenilenecek |
| 24 | iOS aylık | **Ücretli** | açık | 13 Kas → 13 Ara | |
| 33 | iOS aylık | **Ücretli** | açık | 23 Kas → 23 Ara | |
| 31 | iOS yıllık | **Ücretli** | açık | 28 Kas 2026 → 28 Kas 2027 | Ücrete 27 Kas 17:14'te döndü (aşağıda) |
| 32 | iOS yıllık | **Ücretli** | açık | 29 Kas 2026 → 29 Kas 2027 | **Dün** 11:12'de ücrete döndü |
| 34 | iOS yıllık | Deneme | **kapalı** | 24 Kas → **1 Ara 16:40** | Ücret alınmayacak |
| 35 | iOS yıllık | Deneme | açık | 24 Kas → 1 Ara 20:25 | |
| 36 | iOS yıllık | Deneme | **kapalı** | 25 Kas → 2 Ara 14:32 | |
| 37 | **Android** yıllık | Deneme | açık | 25 Kas → 2 Ara 23:46 | Android'de ilk müşteri denemesi |
| 38 | iOS yıllık | Deneme | açık | 27 Kas → 4 Ara 12:53 | |
| 23, 28 | | Bitti | – | | 26 Kasım raporundaki gibi |

- **Kayıt 31:** deneme bitişini (28 Kas 01:13) beklemeden 27 Kas 17:14'te ücrete döndü. Ücretli dönem 28 Kas 2026'da başladı, 28 Kas 2027'de bitecek. İade riski notu duruyor: bu kullanıcı denemede hiç hikâye bitirmemişti.
- **Kayıt 34:** yenileme kapalı, deneme 1 Aralık 16:40'ta ücretsiz bitecek.
- **Bu hafta biten denemeler:**
  - yenilemesi açık üç deneme: 35 (1 Ara), 37 (2 Ara), 38 (4 Ara);
  - yenilemesi kapalı iki deneme: 34 ve 36.
  - Üçü de ücrete dönerse 4 Aralık checkpoint'inde ödeyen müşteri 9 olur. Bu bir tahmin değil, en çok olabilecek sayı.

## 2. Dünkü #abonelikler olayları
| Saat | Kayıt | Olay | Slack'e gitti mi |
|---|---|---|---|
| 29 Kas 11:12 | 32 | Denemeden yıllık ücrete geçiş | **Hayır** |

- Slack düzeltmesi (sunucu PR #29) 14:18'de yayına girdi. Abonelik akışı kaçırdığı dakikaları sonradan göndermediği için 11:12'deki olay Slack'e hiç düşmedi.
- 14:18'den gece yarısına kadar başka olay olmadı.
- Sunucudan #hatalar kanalına gönderilen deneme mesajı gece yarısına doğru ulaştı (Mehmet gördü).

## 3. Dünkü yeni müşteriler
| Platform | 23 Kas | 24 Kas | 25 Kas | 26 Kas | 27 Kas | 28 Kas | **29 Kas** |
|---|---|---|---|---|---|---|---|
| iOS | 5 | 6 | 4 | 7 | 9 | 3 | **7** |
| Android | 3 | 0 | 1 | 5 | 3 | 4 | **3** |
| Bilinmiyor | 1 | 1 | 1 | 0 | 1 | 3 | 0 |

- Yeni müşteri, müşteri hesabından ilk olayın geldiği güne göre sayıldı.
- Dün olayında platform bilgisi olmayan 4 müşteri, hesabın açıldığı platforma göre dağıtıldı (3 iOS, 1 Android). Önceki günlerde bu dağıtım yapılmadı.
- Dün müşteri hesaplarından 1.338 olay geldi.

## 4. Sürümler: son 7 günde müşterinin en son kullandığı derleme
| Platform | 1.0.1 (43) | 1.0.2 (45) | 1.0.4 (47) | 1.0.4 (50) |
|---|---|---|---|---|
| iOS | 1 | 25 | – | 51 |
| Android | – | 4 | 22 | **15** |

Android'de derleme 50'yi ilk kez kullanan müşteri sayısı:
- 22 Kas: 1
- 27 Kas: 3
- 28 Kas: 6
- 29 Kas: 5
- 30 Kas (gece): 1

22 Kasım'daki tek kayıt muhtemelen erken bir kurulum. Play'deki yayın 27 Kasım'dan beri kullanıcılara ulaşıyor. Konsoldaki dağıtım yüzdesi buradan görünmüyor.

## Yapılmayanlar
- Mağaza konsollarına bakılmadı (Chrome oturumu gerekiyor). Gelir ve iade bilgisi bu sayımda yok.
