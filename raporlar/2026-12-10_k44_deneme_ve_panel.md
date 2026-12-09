# Kuyruk 44: biten denemeler ve panel tutarlılığı (44.1, 44.2)

**Hazırlayan:** editör, 9 Ara akşamı. **Kaynak:** abonelik kayıtları ve geçmişi, bildirim kaydı, deneme e-postası kaydı (salt okuma); sunucu kodu.

## Sonuç
1. **54 ve 57'de panel yanlış.** Mağaza ikisi için de "yenilemeyi kapattı" bildirimini gönderdi (54: 6 Ara 18:20 UTC, denemeden 36 sn sonra; 57: 7 Ara 23:05 UTC). Birkaç saat sonra uygulama aynı denemeyi yeniden doğrulattı ve sunucu yenilemeyi koşulsuz "açık" yazdı.
   - Etkilenen yalnız bu ikisi. Son mağaza sinyali "kapattı" olan diğer 11 kayıt doğru.
   - **Etkisi:** deneme bitiş bildirimi aynı alanı okuyor. 54 (11 Ara) ve 57 (12 Ara) "ücretlendirileceksiniz" metnini alacaktı.
2. **Düzeltme yazıldı, yayında değil:** sunucu dalı `fix/subscription-autorenew-overwrite`.
   - Aynı dönemin yeniden doğrulanması yenileme durumuna dokunmaz.
   - Mağazanın "yenilemeyi yeniden açtı" bildirimi artık işleniyor. Eskiden işlenmiyordu, yani bu iki kişi yeniden açtıysa bunu bilemiyoruz.
   - 54/57 veri düzeltmesi hazır ama çalıştırılmadı: `MigrationScripts/AutoRenewOverwriteFix_2026_12_09.sql` (geri alma dosyasıyla).
3. **Mağazadan gerçek durumu okuyamıyoruz.** Sunucuda App Store Server API anahtarı yok; webhook kayıt tablosu hiç doldurulmamış (0 satır); Railway günlükleri yalnız son dağıtımı tutuyor. En son mağaza sinyali ikisinde de "kapattı".
4. **Deneme hatırlatması (44.2):** son 30 günde bildirim izni olan her iOS denemesine hatırlatma gitti. İzni olmayan 4 Android ve 1 iOS denemesine hiçbir yoldan gitmedi. E-posta istisnası bugün yayına çıktı, ama bu kişilerin doğrulanmış adresi yok.

## 44.2: 9–14 Ara'da biten denemeler
Hatırlatma, bitişten 2 gün önce gider.

| Kayıt | Platform | Bitiş | Yenileme (kayıt) | Bildirim izni | Bildirim | E-posta |
|---|---|---|---|---|---|---|
| 42 | iOS | 9 Ara | kapalı | var | gitti, 7 Ara | — |
| 43 | iOS | 10 Ara | kapalı | var | gitti, 8 Ara | — |
| 44 | iOS | 10 Ara | açık | var | gitti, 8 Ara | — |
| 45 | iOS | 10 Ara | açık | var | gitti, 8 Ara | — |
| 46 | Android | 10 Ara | iptal | yok | gitmedi | adres yok |
| 47 | Android | 11 Ara | açık | yok | **gitmedi (gün 9 Ara)** | **adres doğrulanmamış** |
| 48 | Android | 11 Ara | açık | yok | **gitmedi (gün 9 Ara)** | misafir, adres yok |
| 49 | iOS | 12 Ara | açık | **yok** | gitmeyecek (gün 10 Ara) | misafir, adres yok |
| 52 | iOS | 13 Ara | açık | var | gün 11 Ara | — |
| 54 | iOS | 13 Ara | **kayıtta açık, mağazada kapalı** | var | gün 11 Ara, metin yanlış olur | — |
| 55 | iOS | 14 Ara | kapalı | var | gün 12 Ara | — |
| 57 | iOS | 14 Ara | **kayıtta açık, mağazada kapalı** | var | gün 12 Ara, metin yanlış olur | — |

- **47, 48, 49:** yenilemesi açık, uyarısız ücretlendirilecek üç kişi.
  - Uygulama içi uyarı (ana sayfa) yalnız uygulamayı açarlarsa görünür.
  - 47'nin e-postası var ama doğrulanmamış. Kural gereği gitmedi (yanlış kişiye ödeme e-postası gitmesin diye).
- 30 günlük döküm: bildirim izni olan iOS denemelerinin hepsine (23, 34, 36, 38, 40, 41) hatırlatma gitti. Android 37 ve 46'ya gitmedi (izin yok). Açılma kaydı hiçbirinde yok.

## 44.3
15 Ara sabahı: 12 denemenin sonucu.

## Mehmet'ten beklenen
1. **54/57 veri düzeltmesi:** "çalıştır" dersen 11 Ara bildiriminden önce uygulanır. Kod düzeltmesi yayına çıkmadan çalıştırılırsa, uygulama yeniden doğrulattığında alan yine "açık" olabilir; bu yüzden önce kod, sonra veri.
2. **47:** doğrulanmamış adrese tek seferlik hatırlatma e-postası gitsin mi? Varsayılan: hayır.
