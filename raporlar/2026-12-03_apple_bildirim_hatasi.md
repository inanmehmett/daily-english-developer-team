# Apple SUBSCRIBED bildirimleri "işlenemiyor" (kuyruk 35)

**Kimden:** editör · **Tarih:** 3 Aralık 2026, 15:00 TR · **Kaynak:** canlı veritabanı (salt okuma: `AuditLogs`, `Subscriptions`, `SubscriptionHistories`) ve kod (`origin/master` 2f547fc).

## Tek satır
Zarar yok. Slack'teki üç hata, bugünkü üç yeni denemenin (43, 44, 45) satın alma bildirimi. Apple bildirimi, uygulama makbuzu gönderip aboneliği kaydetmeden 3–4 saniye önce yolluyor. Sunucu o an kaydı bulamayıp nedenini yazmadan "başarısız" diyor. Üç kayıt da saniyeler sonra doğru açıldı, erişimler açık. Düzeltme kodda ve testli; canlıya yayın Mehmet'in "yap"ıyla.

## 1. Ne zaman, hangi abonelik
| Bildirim (TR) | Olay kimliği | Eşleşen kayıt | Kayıt açılışı | Fark |
|---|---|---|---|---|
| 09:27:57 | 08f2e30e… | 43, iOS yıllık deneme, Production, müşteri | 09:28:00 | 3 sn |
| 10:58:44 | 016a2851… | 44, iOS yıllık deneme, Production, müşteri | 10:58:47 | 3 sn |
| 11:26:00 | 31d85237… | 45, iOS yıllık deneme, Production, müşteri | 11:26:05 | 4–5 sn |

Sandbox değil, gerçek satın alma. Üçü de bugünün yeni denemeleri.

**Yayından beri aynı şey:** son 30 günde "başarısız" görünen 17 SUBSCRIBED bildiriminin 17'si aynı yarış. Her biri iOS'taki bir ilk satın almaya karşılık geliyor (kayıt 22, 23, 24, 31–36, 38–45). Kayıt her seferinde 0–10 saniye sonra uygulamanın makbuz çağrısıyla açılmış. Hata bugün görünür oldu, çünkü Slack bildirimi yeni bağlandı.

## 2. Neden "Error: null"
- Apple'ın yeni sürüm bildirimlerinde ilk satın alma `SUBSCRIBED` olarak geliyor. Sunucu bunu yenileme gibi işliyor (`HandleAppleRenewalAsync` → `WebhookEventProcessor.ProcessAppleRenewalAsync`).
- Abonelik kaydı henüz yok, bu yüzden `Subscription not found for Apple renewal` uyarısı yazılıp `false` dönüyor.
- Sonuç tek bir doğru/yanlış değeri olduğu için denetim kaydına neden gitmiyor; Slack'e `Error: null` düşüyor.
- Bildirim yine de "işlendi" diye işaretleniyor ve Apple'a 200 dönülüyor; Apple bildirimi yeniden göndermiyor.

## 3. Zarar var mı
- **Yok.** 43, 44 ve 45'in üçü de `Trial`, yenileme açık, bitiş 10 Aralık. Kaydı uygulamanın makbuz doğrulaması açtı (`TrialStarted`).
- **Gerçek risk (bugüne kadar gerçekleşmedi):** uygulama makbuzu hiç gönderemezse (satın almadan hemen sonra kapanırsa, ağ koparsa) kayıt hiç açılmaz. Bildirim de bunu telafi etmiyor; okur ödediği hâlde erişimsiz kalır. Bugüne kadar 17/17 satın almada makbuz geldi.

## 4. Diğer türler (son 7 gün, `AuditLogs`)
| Platform | Tür | Başarılı | Başarısız | Son |
|---|---|---|---|---|
| Apple | DID_RENEW | 4 | 0 | 3 Ara 06:42 |
| Apple | DID_CHANGE_RENEWAL_STATUS | 5 | 0 | 2 Ara 17:57 |
| Apple | EXPIRED | 2 | 0 | 2 Ara 14:35 |
| Apple | SUBSCRIBED | 0 | 8 | 3 Ara 11:26 (hepsi yukarıdaki yarış) |
| Google | 3 (iptal) | 1 | 0 | 3 Ara 09:20 |
| Google | 13 (süresi doldu) | 1 | 1 | 3 Ara 09:20 (başarısız olan 26 Kas) |

- **Kayıt 22 güvende:** ilk aylık yenilemesi bugün 06:42'de `DID_RENEW` ile işlendi (`Renewed`). Bitişi 3 Ocak 14:41, erişimi açık. Yenileme yolu çalışıyor.
- **Kayıt 37 (kuyruk 32):** Google 09:20'de iptal (3) ve süresi doldu (13) bildirimlerini gönderdi. Kayıt `Cancelled`. Play'deki 999,99 TL'lik yenileme ödemesi alınamamış görünüyor. Sabah sayımında Play Console'dan doğrulanmalı.

## 5. Düzeltme (kod hazır, yayın bekliyor)
Dal `fix/apple-subscribed-before-receipt` (`origin/master`'dan). Commit edilmedi, Mehmet'in sözünü bekliyor.
- **İlk satın alma bildirimi** (`SUBSCRIBED` / `INITIAL_BUY`) geldiğinde kayıt henüz yoksa artık hata sayılmıyor. Sunucu bilgi günlüğü yazıyor; denetim kaydına "kaydı makbuz çağrısı açar" notu düşüyor. Slack'e hata gitmiyor.
- **Kayıt varsa** (eski abone yeniden abone oluyorsa) bugünkü gibi yenileniyor.
- **Başarısız her Apple sonucu nedenini yazıyor:** işlem kimliği yok, son kullanma tarihi yok, şu işlem kimliğiyle abonelik güncellenmedi, işlenmeyen tür (adıyla). `Error: null` bitiyor.
- **Testler:**
  - yeni 6 test (`AppleWebhookOutcomeTests`): yarış durumu ve iki tür, yeniden abonelik, kaydı olmayan yenileme, işlem kimliği yok, işlenmeyen tür;
  - bütün takım 1.894 geçti, 3 atlandı.
- **Sonraki adım (ayrı iş, önerilir):** makbuz hiç gelmezse diye bir güvenlik ağı. İlk satın alma bildirimi geldikten 10 dakika sonra kayıt hâlâ yoksa, bildirimdeki hesap kimliğiyle (`appAccountToken`; uygulama bunu satın almaya gömüyor) kayıt açılsın ya da Slack'e gerçek bir uyarı düşsün.
