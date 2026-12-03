# Sabah sayımı · 3 Aralık 2026 (Perşembe)

**Kimden:** editör (kuyruk 14) · **Saat:** 3 Ara 15:30 TR (geç; acil iş 35 önce yapıldı) · **Kaynak:** canlı veritabanı (salt okuma).

Tanımlar 30 Kasım raporuyla aynı. "Dün" = 2 Aralık, TR saatiyle.

## Özet
- **Ödeyen müşteri 7**, hepsi iOS: 4 yıllık, 3 aylık. Dünden değişmedi.
- **22'nin ilk aylık yenilemesi işlendi:** bugün 06:42, Apple'ın yenileme bildirimiyle (`DID_RENEW`). Yeni dönem sonu 3 Oca 2027.
- **37 (Android) ücrete dönmedi:** Google bugün 09:20'de iptal ve süresi doldu bildirimlerini gönderdi; kayıt `Expired`, yenileme kapalı. Ödeme alınamamış görünüyor (kuyruk 32, Play Console'dan doğrulanacak).
- **Bugün 3 yeni deneme:** 43, 44 ve 45, hepsi iOS yıllık, yenilemesi açık. Slack'e "webhook failed" diye düşen olaylar bunlar; zarar yok, düzeltme canlıda (kuyruk 35, PR #35).
- **Süren deneme 8**, hepsi iOS. 6'sının yenilemesi açık; 42 bugün 11:29'da yenilemeyi yeniden açtı.
- **Dün 10 yeni müşteri:** 4 iOS, 4 Android, 2 bilinmiyor (1 Ara'da 14). Müşterilerden dün 1.635 olay (1 Ara'da 2.152).

## 1. Süren denemeler
| Kayıt | Başlangıç | Bitiş | Yenileme |
|---|---|---|---|
| 38 | 27 Kas 12:53 | **4 Ara 12:53 (yarın)** | kapalı |
| 39 | 30 Kas 07:00 | 7 Ara 07:00 | **açık** |
| 40 | 30 Kas 11:51 | 7 Ara 11:51 | kapalı |
| 41 | 30 Kas 17:16 | 7 Ara 17:16 | **açık** |
| 42 | 2 Ara 12:13 | 9 Ara 12:13 | **açık** (bugün yeniden açtı) |
| 43 | 3 Ara 09:27 | 10 Ara 09:27 | **açık** |
| 44 | 3 Ara 10:58 | 10 Ara 10:58 | **açık** |
| 45 | 3 Ara 11:25 | 10 Ara 11:25 | **açık** |

- 38 yarın ücretsiz bitecek.
- 39, 40 ve 41'e deneme hatırlatması 5 Aralık'ta gitmeli. 37'de gitmemişti (kuyruk 29); 5 Aralık'ta gönderim kaydından kontrol edilecek.

## 2. Ödeyenler
| Kayıt | Plan | Dönem sonu |
|---|---|---|
| 21 | iOS yıllık | 9 Kas 2027 |
| 22 | iOS aylık | **3 Oca 2027** (bugün yenilendi) |
| 24 | iOS aylık | **13 Ara 2026** (ilk aylık yenileme) |
| 31 | iOS yıllık | 28 Kas 2027 |
| 32 | iOS yıllık | 29 Kas 2027 |
| 33 | iOS aylık | 23 Ara 2026 |
| 35 | iOS yıllık | 1 Ara 2027 |

## 3. Son 7 günde müşterinin en son kullandığı derleme
| Platform | 1.0.1 (43) | 1.0.2 (45) | 1.0.4 (47) | 1.0.4 (50) |
|---|---|---|---|---|
| iOS | 1 | 7 | 0 | **80** |
| Android | 0 | 1 | 4 | **40** |

## Doğrulanamayan
- 22'nin yenilemesinin ve bugünkü üç denemenin #abonelikler kanalına düşüp düşmediği. Slack'e bu oturumdan bakılamıyor.
- 37'nin Play siparişinin son durumu (kuyruk 32). Play Console'dan bakılması gerekiyor.

## Yarın izlenecekler
- 38'in denemesi 12:53'te bitiyor (yenileme kapalı).
- PR #35'ten sonraki ilk iOS satın alma: Slack'e hata düşmemeli. Denetim kaydında "the receipt call creates the subscription" notu görünmeli.
- 5 Ara: 39–41'in deneme hatırlatması.
