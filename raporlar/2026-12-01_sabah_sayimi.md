# Sabah sayımı · 1 Aralık 2026 (Salı)

**Kimden:** editör (kuyruk 14) · **Saat:** 1 Ara 09:10 TR · **Kaynak:** canlı veritabanı (salt okuma).

**Tanımlar** dünkü raporla aynı:
- "Müşteri" = hesap türü `customer`.
- "Ödeyen" = Production, ücretsiz verilmemiş, iade edilmemiş, deneme değil, erişimi süren abonelik.
- "Dün" = 30 Kasım, TR saatiyle.

## Özet
- **Ödeyen müşteri 6**, hepsi iOS: 3 yıllık, 3 aylık. Dünden değişmedi.
- **Süren deneme 8:** yedisi iOS, biri Android. Dördünün yenilemesi açık.
- **Dün 3 yeni deneme:** kayıt 39, 40, 41, hepsi iOS yıllık. 40'ın yenilemesi bu sabah 08:43'te kapatıldı.
- **Bugün iki deneme bitiyor:**
  - **34:** 16:40, yenileme kapalı, ücret alınmayacak.
  - **35:** 20:25, yenileme açık, yıllık ücrete dönmesi bekleniyor.
- **Dün 23 yeni müşteri:** 14 iOS, 6 Android, 3 bilinmiyor. 7 günün en yükseği; önceki en yüksek gün 27 Kasım'da 13'tü. Müşteri hesaplarından dün 2.620 olay geldi (29 Kasım'da 1.338).

## 1. Süren denemeler
| Kayıt | Platform | Başlangıç | Bitiş | Yenileme |
|---|---|---|---|---|
| 34 | iOS | 24 Kas 16:40 | **1 Ara 16:40** | kapalı |
| 35 | iOS | 24 Kas 20:25 | **1 Ara 20:25** | **açık** |
| 36 | iOS | 25 Kas 14:32 | 2 Ara 14:32 | kapalı |
| 37 | Android | 25 Kas 23:46 | 2 Ara 23:46 | **açık** |
| 38 | iOS | 27 Kas 12:53 | 4 Ara 12:53 | kapalı (30 Kas 07:17'de kapattı) |
| 39 | iOS | 30 Kas 07:00 | 7 Ara 07:00 | **açık** |
| 40 | iOS | 30 Kas 11:51 | 7 Ara 11:51 | kapalı (1 Ara 08:43'te kapattı) |
| 41 | iOS | 30 Kas 17:16 | 7 Ara 17:16 | **açık** |

- **38:** dünkü raporda yenilemesi açık görünüyordu; dün sabah kapattı. Bu hafta en çok olabilecek ödeyen sayısı 9'dan 8'e düştü: 6 ödeyen + 35 + 37.
- **41:** 17:26'da yenilemeyi kapattı. Kayıtta yenileme 19:13'ten beri yeniden açık görünüyor ama abonelik geçmişine "yeniden açıldı" diye bir olay yazılmamış.
  - Görünen o ki sistem yalnız kapatmayı geçmişe kaydediyor. Yenileme oranını ölçerken geçmişe değil, kayıttaki son duruma bakılmalı.
  - Hipotez, 1 veri noktası.

## 2. Ödeyenler
| Kayıt | Plan | Dönem sonu |
|---|---|---|
| 21 | iOS yıllık | 9 Kas 2027 |
| 22 | iOS aylık | **3 Ara 2026** (ilk aylık yenileme) |
| 24 | iOS aylık | 13 Ara 2026 |
| 31 | iOS yıllık | 28 Kas 2027 |
| 32 | iOS yıllık | 29 Kas 2027 |
| 33 | iOS aylık | 23 Ara 2026 |

## 3. Son 7 günde müşterinin en son kullandığı derleme
| Platform | 1.0.1 (43) | 1.0.2 (45) | 1.0.4 (47) | 1.0.4 (50) |
|---|---|---|---|---|
| iOS | 1 | 14 | 0 | **69** |
| Android | 0 | 2 | 17 | **25** |

Android'de derleme 50'deki müşteri 15'ten 25'e çıktı; yayın kullanıcıya ulaşıyor.

## Bugün izlenecekler
- 35'in 20:25'teki yenilemesi. Ücrete dönerse #abonelikler kanalına düşmeli; Slack düzeltmesinden sonraki ilk yenileme olayı olacak.
- 22'nin ilk aylık yenilemesi 3 Aralık'ta.
