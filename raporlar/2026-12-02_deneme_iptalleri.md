# Deneme iptalleri: ne zaman, sonra ne oluyor (kuyruk 29)

**Kimden:** editör · **Tarih:** 3 Aralık 2026, 03:00 TR · **Kaynak:** canlı veritabanı (salt okuma) ve kod. Yalnız `customer` hesaplar, Production. Kişisel bilgi yok, kayıt numarasıyla.

## Özet
- **13 deneme açıldı, 7'sinde yenileme kapatıldı.**
- **Kapatma çoğunlukla ilk iki günde:** ortanca 21 saat. 7 kapatmanın 3'ü ilk 6 saatte.
- **Denemeyi hiç okumadan başlatanlar kapatıyor:**

  | Denemeden önce en az bir hikâye bitirmiş mi | Deneme | Sonuç |
  |---|---|---|
  | Evet | 5 | 3'ü yıllık ödüyor, 1'i kapattı, 1'i ödeme bekliyor |
  | Hayır | 8 | 6'sı kapattı (biri yeniden açtı), 1'i ödüyor, 1'i denemede |

  Tek veri kümesi, küçük sayı: hipotez.
- **Kapatmak memnuniyetsizlik demek olmayabilir.** iOS'ta yenilemeyi kapatan okur deneme bitene kadar Premium'u kullanmaya devam eder. "Unutup ücret ödemeyeyim" diye hemen kapatmak App Store'da yaygın bir davranış.
  - 34 kapattıktan sonra 3 gün daha geldi, 3 hikâye bitirdi.
  - 41 kapattıktan sonra 3 gün daha geldi, 5 hikâye bitirdi ve yenilemeyi yeniden açtı.
- **Bitmeden hatırlatma sözü:** deneme teklifinde "Bitmeden 2 gün önce haber veririz" yazıyor. Sunucu bunu bugüne kadar 8 kişiye gönderdi. **Android kayıt 37'ye gitmedi** (aşağıda).

## 1. Zaman çizelgesi
| Kayıt | Platform | Deneme başladı | Kayıttan sonra | Önce bitirdiği | Yenilemeyi kapattı | Kaç saat sonra | Kapatana kadar bitirdiği | Kapattıktan sonra bitirdiği / gün | Durum |
|---|---|---|---|---|---|---|---|---|---|
| 21 | iOS | 2 Kas 22:01 | 3 dk | 1 | – | – | 12 | – | yıllık ödüyor |
| 23 | iOS | 7 Kas 20:11 | 1 dk | 0 | 14 Kas 12:12 | 160 | 0 | 0 / 0 | bitti, ücret yok |
| 31 | iOS | 21 Kas 01:13 | 4,3 gün | 8 | – | – | 4 | – | yıllık ödüyor |
| 32 | iOS | 22 Kas 19:11 | 23 saat | 1 | – | – | 20 | – | yıllık ödüyor |
| 34 | iOS | 24 Kas 16:40 | 15 dk | 1 | 24 Kas 21:07 | 4,5 | 2 | 3 / 3 gün | bitti, ücret yok |
| 35 | iOS | 24 Kas 20:25 | (hesap sonradan bağlandı) | 0 | – | – | 5 | – | yıllık ödüyor |
| 36 | iOS | 25 Kas 14:32 | 0 dk | 0 | 27 Kas 05:45 | 39 | 0 | 0 / 0 | bitti, ücret yok |
| 37 | Android | 25 Kas 23:46 | 8 gün | 1 | – | – | 5 | – | ödeme bekleniyor (kuyruk 32) |
| 38 | iOS | 27 Kas 12:53 | 11 dk | 0 | 30 Kas 07:17 | 66 | 0 | 0 / 0 | denemede, 4 Ara bitiyor |
| 39 | iOS | 30 Kas 07:00 | 1 dk | 0 | – | – | 2 | – | denemede, yenileme açık |
| 40 | iOS | 30 Kas 11:51 | 1 dk | 0 | 1 Ara 08:43 | 21 | 0 | 0 / 1 gün | denemede |
| 41 | iOS | 30 Kas 17:16 | 13,5 saat | 0 | 30 Kas 17:26 | 0,2 | 2 | 5 / 3 gün | denemede, **yenilemeyi yeniden açtı** |
| 42 | iOS | 2 Ara 12:13 | 0 dk | 0 | 2 Ara 17:57 | 5,7 | 2 | 0 / 0 | denemede |

**Notlar:**
- "Önce bitirdiği": deneme başlamadan önce bitirilen hikâye sayısı.
- Kayıt 35'te deneme, hesap profilinin oluşmasından önce görünüyor. Hesap sonradan bağlanmış; dakika sütunu anlamsız.
- Yenilemenin yeniden açılması geçmişe olay olarak yazılmıyor (1 Ara raporundaki bulgu). 41'in yeniden açtığı yalnız kayıttaki son durumdan görülüyor.

## 2. Kapattıktan sonra
- **Uygulamayı kullanmaya devam eden 3 kişi:** 34, 41 ve 40.
  - 34 ve 41 hikâye bitirmeye devam etti (3 ve 5).
  - 40 bir gün daha geldi, hikâye bitirmedi.
- **Bir daha gelmeyen 4 kişi:** 23, 36, 38 ve 42. Dördü de denemeyi hiç hikâye bitirmeden başlatmıştı; 38 ve 42 dakikalar içinde.

## 3. Deneme ne zaman açılıyor
- 13 denemenin **8'i hesap açıldıktan sonraki ilk 15 dakikada** başladı: 21, 23, 34, 36, 38, 39, 40, 42. 1 Ara alıcı profili raporu da aynı şeyi gösteriyordu.
- Bu 8 kişinin 6'sı o anda hiç hikâye bitirmemişti. Okumadan deneme başlatan okur, uygulamanın ne işe yaradığını görmeden ödeme kararına itiliyor.
- **Hipotez:** deneme teklifinin ilk hikâye bitmeden çıkması kapatmaları artırıyor.
  - Ölçmek için iki yol var:
    - teklifi ilk hikâye bitişine bağlamak;
    - 30 gün boyunca "denemeden önce bitirdiği" sütununa göre ücrete dönüşü izlemek.
  - Karar Don ve Nate'te.

## 4. "Bitmeden hatırlatacağız" sözü
- **Ekranda:** deneme teklif penceresinin dipnotu (`trialOfferFootnote`, `paywall_trigger_service.dart`): "Bitmeden 2 gün önce haber veririz · sonra {fiyat}/yıl".
  - `trialReminderOn` ("{tarih} günü hatırlatacağız") metni dil dosyasında var, ama hiçbir ekranda kullanılmıyor.
  - Ayrıca uygulama içinde, denemenin son 48 saatinde bir kez gösterilen bir hatırlatma ekranı var (`home_page.dart`, `trial_reminder_shown`).
- **Sunucu:** deneme bitişinden 2 gün önce `TrialEnding` bildirimi (`NotificationDispatchService.cs`). Yenilemesi açık okura ücretin ne zaman başlayacağını ve ne zamana kadar vazgeçebileceğini, kapalı okura ücret alınmayacağını söylüyor.

| Kayıt | Gönderim | Metin | O sırada yenileme |
|---|---|---|---|
| 21 | 7 Kas 23:05 | (eski) | açık |
| 23 | 12 Kas 06:05 | (eski) | kapalı |
| 31 | 25 Kas 21:05 | copy_v2 | açık |
| 32 | 27 Kas 09:05 | copy_v4:D1 | açık |
| 34 | 29 Kas 12:05 | copy_v4:D3 | kapalı |
| 35 | 29 Kas 20:05 | copy_v4:D1 | açık |
| 36 | 30 Kas 09:05 | copy_v4:D4 | kapalı |
| 38 | 2 Ara 09:05 | copy_v4:D4 | kapalı |
| **37** | **gitmedi** | – | açık |

- **37 (Android) neden almadı, doğrulanamadı.**
  - 30 Kasım'da adaydı: durum Trial, bitiş 2 Ara 20:46 UTC, bildirim anahtarı var, kategori izinleri engellemiyor, deneme bildirimi cevapsız bildirim sınırından muaf.
  - Bildirim kaydında 24 Kasım'dan sonra hiçbir gönderim yok. Okur 26 Kasım'dan beri uygulamayı açmadı.
  - Gönderim başarısız olsaydı sunucu anahtarı silerdi; anahtar duruyor, yani büyük ihtimalle gönderim denenmedi.
  - Sebep ancak sunucunun 30 Kas 17:05 UTC kaydından görülür (Railway günlüğü, bu oturumdan okunamadı).
  - **Önemi:** yenilemesi açık okur hatırlatma almadan ücretlendirildi (999,99 TL, Play'de beklemede). Ekranda verilen söz bu okur için tutulmadı.
- **39, 40, 41:** hatırlatma 5 Ara'da gitmeli (bitiş 7 Ara). **42:** 7 Ara'da. Sabah sayımında kontrol edilecek.

## 5. App Store Connect
Abonelik iptal sayıları bu oturumdan okunamadı (tarayıcı yok). Tablo yalnız veritabanından.

## Yan bulgular
- **`WebhookEventLogs` tablosu boş:** Apple ve Google bildirimlerinin ham kaydı hiç tutulmuyor. Abonelik geçmişi yalnız `SubscriptionHistories`'te. Kuyruk 32'nin 2. sorusu ("RTDN geldi mi") bu yüzden veritabanından cevaplanamıyor; 37 için geçmişte yalnız deneme başlangıcı var.
- **Dipnot metni:** `trialFootnoteA` "Kart bilgisi istemiyoruz" diyor. iOS ve Android'de mağaza hesabında kayıtlı ödeme yöntemi gerekiyor. Uygulama kart sormuyor, metin bu anlamda doğru, ama okur bunu "ödeme bilgisi gerekmiyor" diye anlayabilir. Metnin kullanıldığı ekran bulunamadı (kodda çağrılmıyor). Not olarak Sean'a.
