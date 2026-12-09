# Bildirim tutma grubu: tasarım notu (kuyruk 45.7, kod yok)

**İsteyen:** tutunma teşhis toplantısı, 9 Ara. **Hazırlayan:** editör, 10 Ara.
**Kaynak:** `PushNotificationLogs` ile `UserEvents`, 10 Kas – 8 Ara; kod `NotificationDispatchService`.

## Sonuç
1. **Önerilen biçim, "tür başına hesapların %10'u", mevcut hacimle sonuç vermez.** En kalabalık tür olan geri dönüş bildirimi günde 31 gönderim. Anlamlı bir farkı görmek için gereken süre 3 ayı aşıyor.
2. **Önerim:** kişi bazında tek bir tutma grubu. Hesapların %20'sine 4 hafta boyunca hatırlatma bildirimi gitmez. Bütün türler birlikte ölçülür: tutma grubunun 24 saatlik ve 7 günlük dönüşü, bildirim alanlarınkiyle karşılaştırılır.
3. **Başlangıç zamanı:** kuyruk 48 (olay kaybı düzeltmesi) yayına çıktıktan sonra. Yoksa ölçüm ortasında taban değişir.
4. **İş tahmini:** kod ve test yarım gün ile 1 gün arası, rapor sorgusu yarım gün. Yayın "yap" ile.

## Bugünkü taban (bildirim alanlar, 24 saat içinde uygulamada iz)
| Tür | Gönderim (29 gün) | Günlük | 24 saatte dönüş |
|---|---|---|---|
| Geri dönüş (WinBack) | 785 | ~31 | %4,8 |
| Kelime tekrarı | 412 | ~8 | %13,3 |
| İlk adım (Activation) | 383 | ~12 | %4,7 |
| Seri başlatma | 363 | ~14 | %21,2 |
| Günün quizi | 345 | ~8 | %21,2 |
| Günlük hatırlatma | 225 | ~6 | %11,6 |
| Seri | 89 | ~3 | %41,6 |

Bu sayılar "bildirim alanların kaçı döndü" sorusunu cevaplıyor. "Bildirim olmasa kaçı dönerdi" sorusunu cevaplamıyor; tutma grubu bunun için. Olay kaybı (%20–25) iki grupta da aynı ölçüde var, oran karşılaştırmasını bozmaz.

## Neden tür başına %10 olmaz
Sınama ölçütü: %5 anlamlılık, %80 güç, iki oranın karşılaştırılması. Kapsam dışı türler (deneme, seri, seri kurtarma) çıkınca günde ~88 gönderim kalıyor.

| Kurgu | Görülecek fark | Gereken gönderim | Mevcut hacimle süre |
|---|---|---|---|
| Geri dönüş, tür başına %10 tutma | %3 → %4,8 | ~8.300 | ~9 ay |
| Geri dönüş, yarı yarıya | %3 → %4,8 | ~3.600 | ~4 ay |
| Bütün türler birlikte, %10 tutma | %8 → %12 | ~4.200 | ~7 hafta |
| **Bütün türler birlikte, %20 tutma** | %8 → %12 | ~2.450 | **~4 hafta** |
| Bütün türler birlikte, yarı yarıya | %8 → %12 | ~1.750 | ~3 hafta |

"Görülecek fark" bir varsayımdır (hipotez): bildirimin dönüşü yaklaşık 1,5 katına çıkardığı varsayıldı. Fark daha küçükse süre uzar.

## Önerilen kurgu
- **Atama:** `hash(UserId) % 100 < 20` ise kişi tutma grubundadır. Atama sabittir; kişi deney boyunca grup değiştirmez.
- **Kapsam dışı (her zaman gider):**
  - deneme bitiş hatırlatması, çünkü ödeme sözü;
  - seri kurtarma ve seri bildirimi, çünkü kayıp hissi doğurur ve sayıları zaten küçük.
- **Kayıt:** gönderilmeyen bildirim de `PushNotificationLogs`'a yazılır: `Variant = "holdout"` ve gönderilecekti zamanı. Böylece iki grubun "bildirim anı" aynı tanımla bulunur.
  - Bu satırlar günlük sınırı ve "cevapsız bildirim" sayacını etkilemez.
  - Bildirim açılma oranının paydasına girmez.
- **Ölçüler:** 24 saatte dönüş; 7 günde dönüş; okuma başlatma. Hepsi grup ve tür bazında, platforma göre ayrı.
- **Süre:** 4 hafta ya da toplam ~2.450 kayıt; hangisi sonra gelirse.
- **Durdurma kuralı:** tutma grubunun 7 günlük dönüşü bildirim alanlardan belirgin düşükse (2 hafta sonra ara bakış), deney erken biter ve herkese gönderilir.

## Turlarda elenenler
- **Tür başına %10 tutma:** süre yetmiyor (tablo). Elendi.
- **Kişi bazında %10:** daha az kişi bildirimsiz kalır ama ~7 hafta sürer. Yedek seçenek.
- **Yarı yarıya bölme:** 3 haftada sonuç verir, ama hesapların yarısını 3 hafta bildirimsiz bırakır. Seri ve kelime tekrarı gibi alışkanlık bildirimlerinde kaybı geri almak zor. Elendi; Mehmet isterse seçilebilir.
- **Yalnız geri dönüş türünde deney:** dönüş oranı düşük (%4,8), 4 ayda bile kesin değil. Elendi.

## İtirazlar (editörün kendi sınaması; ekip turu yapılmadı)
- **"Bildirim alanların dönüşü yeterli kanıt":** kabul edilmedi. Bildirim seçimi zaten dönme olasılığı yüksek kişilere gidiyor (seri sahipleri). Tutma grubu olmadan etki, seçimden ayrılamaz.
- **"Kapsam dışı türler sonucu bozar":** kısmen kabul. Kapsam dışı türler iki grupta da aynı biçimde gittiği için karşılaştırma bozulmaz; yalnız toplam etki biraz düşük ölçülür. Raporda bu not edilir.

## Mehmet'ten beklenen
1. Kurgu onayı: kişi bazında %20, 4 hafta (önerilen); %10, 7 hafta; ya da yarı yarıya, 3 hafta.
2. Başlangıç: kuyruk 48 yayına çıktıktan sonra. Kod için "yap".
