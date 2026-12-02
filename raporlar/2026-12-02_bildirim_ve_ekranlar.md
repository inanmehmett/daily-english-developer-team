# "Son hatırlatmamız" bildirimi ve ekranlar (kuyruk 28, kısmi)

**Kimden:** editör · **Tarih:** 3 Aralık 2026, 03:30 TR · **Kaynak:** canlı veritabanı (salt okuma) ve kod. **Durum:** 1 ve 2 bitti; 3 (ana sayfa) ve 4 (kariyer) sonraki oturumda.

## 1. Bildirim
**Mehmet'e giden metin:** "kitap ismi, 5 dakika, canın isteyince" E14'tür. Kaynak `PushText.LastComeBackNotice`:
- Başlık: "Son hatırlatmamız"
- Metin: "Bundan sonra seni dürtmeyeceğiz. {hikâye} hazır, {n} dakikalık; canın isteyince buradayız."

E10 ("İlk hikâyen …; bundan sonra yazmayacağız; canın isteyince aç.") ilk hikâyesini hiç bitirmemiş okura gidiyor.

**Hangi hesaba gitti:**
- Mehmet'in e-postasıyla açılmış hesap (`developer`) son 14 günde yalnız şunları aldı: StreakStart, VocabReview, iki kez WinBack (son: 27 Kas, E13b "Merhaba … hazır, müsait olunca uğra"). Bu hesabın son etkinliği 20 Kasım.
- E14'ü son 7 günde 3 `developer` hesabı aldı (29 Kas, 29 Kas, 1 Ara). Üçünün de son etkinliği bildirimden 12–14 gün önceydi.
- Mehmet'in telefonundaki bildirim büyük olasılıkla bu hesaplardan birine ait. Hangisi olduğu kayıttan ayırt edilemiyor.

**Koşul doğru çalıştı mı:**
- E14, o hesapta uzun süre etkinlik yoksa gidiyor. Gittiği üç hesabın üçünde de etkinlik yoktu. Hesap açısından koşul doğru.
- Mehmet uygulamayı **başka bir hesapla** kullanıyorsa sorun koşulda değil, bildirimin cihaza gitmesinde (aşağıda).

**Bulgu: aynı cihaz birden çok hesabın bildirimini alıyor.**
- 665 profilde bildirim anahtarı var, ama farklı anahtar sayısı 607.
- **44 anahtar, 102 profilde ortak.** Tipik durum: misafir hesapla başlayıp sonra giriş yapan ya da hesap değiştiren okur.
- Sunucu anahtarı yeni hesaba kaydederken eski hesaptan silmiyor (`FcmPushNotificationService.SaveTokenAsync`, satır 59–70).
- Sonuç: okur aktif hesabıyla okurken, terk edilmiş eski hesabı adına "Son hatırlatmamız, bundan sonra seni dürtmeyeceğiz" alabiliyor.
- **E14'ü alan 67 müşterinin 10'unun anahtarı başka bir hesapla ortak.**
- **Önerilen düzeltme (sunucu, küçük):** anahtar bir profile kaydedilirken aynı anahtarı taşıyan diğer profillerden silinsin. Test yazılır, yayın Mehmet'in "yap"ıyla.

**E10 ve E14 bugüne kadar** (ilk gönderim 27 Kas):

| Anahtar | Müşteri | 7 günü dolmuş | 7 gün içinde uygulamayı açan |
|---|---|---|---|
| E10 | 13 | 0 | 0 (henüz) |
| E14 | 67 | 0 | 1 (henüz) |

Yedi günlük dönüş ilk kez 4 Aralık'ta ölçülebilir; sayı o zaman anlam kazanır.

## 2. Yolculuk yolu (Başlangıç 1/4)
**Hata doğrulandı (kod).** `journey_page.dart:638`:
```dart
litSegments: math.min(doneCount, centers.length - 1),
```
- Yol parçaları **alttan itibaren, okunan durak sayısı kadar** yakılıyor; hangi durağın okunduğuna bakılmıyor.
- Mehmet'in ekranında 2. durak okunmuş, 1. durak okunmamış. `doneCount = 1`, bu yüzden 1. duraktan 2.ye giden parça dolu çiziliyor, sanki 1. durak geçilmiş gibi.
- Sırasız okumada:
  - **ilerleme çubuğu doğru:** "1/4", okunan sayısı;
  - **yol yanlış:** okunmamış durağın üstünden geçiyor.
- **Önerilen düzeltme (istemci, küçük):** `_RoadPainter` sayı yerine parça listesi alsın. `i` ile `i+1` arasındaki parça, `i` okunmuşsa ve `i+1` okunmuş ya da sıradakiyse yanar. Sonraki derlemeye.

## 3–4. Ana sayfa ve kariyer
Sonraki oturumda:
- seri ne zaman sayılıyor;
- "Başka hikâyeler" sıralaması (A2 okura ilk kart 92 dakikalık B1 kitap);
- "Bugünün işi"nin alt çubukla ilişkisi;
- "Aydın'a 89 gün" ve %57'nin kaynağı.
