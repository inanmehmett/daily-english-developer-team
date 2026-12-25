# Denemeler neden ödemeye dönmüyor? (25 Ara 2026) · ön analiz, veri bekliyor
**İsteyen:** Mehmet, 25 Ara 12:35. **Tek geçiş**, veri okuma. Yeni sorgu yapılmadı; kaynaklar aşağıdaki depo raporları.

Güncel toplam (25 Ara): 36 deneme, 3 sürüyor, 33 bitti, 13 ödedi (%39), 20 ödemedi. Kişi başı döküm yalnız 11 Ara'ya kadar var (26 deneme, 16 kapatan).

## Bilinen
- 16 kapatanın 8'i ilk gün, 4'ü ilk 11 dakikada kapattı (`2026-12-11_kuyruk52_olcum.md`).
- 16 kapatanın 10'u, kapattığı günün sonuna kadar toplam 10 dakikadan az okumuştu (aynı tablo: #1, 2, 4, 6, 7, 8, 9, 11, 13, 15; #1 ölçülememiş olabilir).
- Kapattıktan sonra 7/16 kişi en az bir gün daha geldi. Deneme bitince okuyan 0/11.
- Denemeden önce hikâye bitirmemiş 8 kişinin 6'sı kapattı (biri yeniden açtı); bitirmiş 5 kişinin 1'i (`2026-12-02_deneme_iptalleri.md`).
- 11 Ara'ya kadar ödeyen 7 kişinin hepsi iOS; Android'de 4 deneme, 4 kapatma.

## Bilinmeyen
- Nedenin kendisi (fiyat, zaman, içerik). "Neden vazgeçtin?" kartının cevapları depoda raporlanmamış.
- 11 Ara sonrası denemeler; ödeyenlerle ödemeyenlerin aynı ölçüyle karşılaştırması.

## Ana hipotez
Okur uygulamayı tanımadan deneme açıyor, ücret alınmasın diye hemen kapatıyor, denemede okuma alışkanlığı kurmuyor. İstenen veri: editör kuyruğu, 25.


## Editör verisi (25 Ara gece, kuyruk 25 · salt okuma, canlı)
Tanımlar `2026-12-11_kuyruk52_olcum.md` ile aynı. Müşteri = `AccountKind='customer'`. Deneme = `TrialStarted` satırı olan, hediye olmayan abonelik, başlangıç 1 Kas sonrası. Ödeme = `Renewed`, ya da denemeden 1 saat sonra gelen `Purchased`. Kapatma = ilk `AutoRenewDisabled`/`Cancelled`. Kimlik yazılmadı.

**Kohort: 36 deneme. 13 ödedi, 20 kapattı ve ödemedi, 3 sürüyor.** Yenilemesi açıkken ödemeye dönmeyen yok.

### (a) "Neden vazgeçtin?" kartı
- Kart 18 Ara'dan (1.0.6+53) beri **2 kez gösterildi, 1 kez cevaplandı**: "not_enough_use" (yeterince kullanmadım), iOS, 21 Ara.
- Yazılı not yok.
- 1 veri noktası: hipotez bile değil. Kart yalnız 53 sürümünde ve yalnız kapatma sonrasında çıkıyor; 18 Ara öncesi kapatanlar onu hiç görmedi.

### (b) Kişi başı (36)
`*` Profil kaydı deneme başladıktan sonra oluşmuş: misafir hesap birleştirmesi. Süre ölçülemedi.

| # | Başlangıç | Platform | Kayıttan sonra | Önce bitirdiği hikâye | Kapatma (TR) | Başlangıçtan sonra | Yeniden açtı | Sonuç |
|---|---|---|---|---|---|---|---|---|
| 1 | 02 Nov | iOS | 3 dk | 1 | – | – | – | ödedi |
| 2 | 07 Nov | iOS | 1 dk | 0 | 14 Nov 12:12 | 160.0 sa | hayır | kapattı |
| 3 | 19 Nov | Android | kayıt sonradan* | 0 | 19 Nov 19:10 | 0.0 sa | hayır | kapattı |
| 4 | 21 Nov | iOS | 4.3 gün | 6 | – | – | – | ödedi |
| 5 | 22 Nov | iOS | 0.9 gün | 1 | – | – | – | ödedi |
| 6 | 24 Nov | iOS | 15 dk | 2 | 24 Nov 21:07 | 4.5 sa | hayır | kapattı |
| 7 | 24 Nov | iOS | kayıt sonradan* | 1 | – | – | – | ödedi |
| 8 | 25 Nov | iOS | 0 dk | 0 | 27 Nov 05:45 | 39.2 sa | hayır | kapattı |
| 9 | 25 Nov | Android | 8.0 gün | 1 | 03 Dec 09:20 | 177.6 sa | hayır | kapattı |
| 10 | 27 Nov | iOS | 11 dk | 0 | 30 Nov 07:17 | 66.4 sa | hayır | kapattı |
| 11 | 30 Nov | iOS | 1 dk | 0 | – | – | – | ödedi |
| 12 | 30 Nov | iOS | 1 dk | 0 | 01 Dec 08:43 | 20.9 sa | hayır | kapattı |
| 13 | 30 Nov | iOS | 0.6 gün | 0 | 30 Nov 17:26 | 0.2 sa | hayır | kapattı |
| 14 | 02 Dec | iOS | 0 dk | 0 | 02 Dec 17:57 | 5.7 sa | hayır | kapattı |
| 15 | 03 Dec | iOS | 0 dk | 0 | 04 Dec 23:54 | 38.4 sa | hayır | kapattı |
| 16 | 03 Dec | iOS | 3 dk | 0 | – | – | – | ödedi |
| 17 | 03 Dec | iOS | 1 dk | 0 | 15 Dec 12:05 | 288.7 sa | hayır | ödedi (ödedikten sonra kapattı) |
| 18 | 03 Dec | Android | 2 dk | 0 | 06 Dec 00:07 | 51.4 sa | hayır | kapattı |
| 19 | 04 Dec | Android | 1 dk | 0 | 11 Dec 10:36 | 166.4 sa | hayır | kapattı |
| 20 | 04 Dec | Android | 10 dk | 0 | 10 Dec 22:28 | 147.0 sa | hayır | kapattı |
| 21 | 05 Dec | iOS | 2 dk | 0 | 11 Dec 01:49 | 124.2 sa | hayır | kapattı |
| 22 | 06 Dec | iOS | 0 dk | 0 | 10 Dec 16:27 | 108.3 sa | hayır | kapattı |
| 23 | 06 Dec | iOS | 19.3 gün | 14 | 06 Dec 21:20 | 0.0 sa | hayır | kapattı |
| 24 | 07 Dec | iOS | 1 dk | 0 | 07 Dec 10:05 | 0.1 sa | hayır | kapattı |
| 25 | 07 Dec | iOS | 1 dk | 0 | 08 Dec 02:05 | 3.9 sa | hayır | kapattı |
| 26 | 10 Dec | iOS | 0 dk | 0 | 20 Dec 02:19 | 225.9 sa | hayır | ödedi (ödedikten sonra kapattı) |
| 27 | 12 Dec | iOS | 18.8 gün | 11 | 17 Dec 22:09 | 125.8 sa | hayır | kapattı |
| 28 | 13 Dec | Android | 1 dk | 0 | – | – | – | ödedi |
| 29 | 13 Dec | Android | 1 dk | 0 | 20 Dec 23:07 | 168.0 sa | hayır | ödedi (ödedikten sonra kapattı) |
| 30 | 14 Dec | iOS | 1 dk | 0 | – | – | – | ödedi |
| 31 | 14 Dec | iOS | 1 dk | 0 | – | – | – | ödedi |
| 32 | 15 Dec | iOS | 1 dk | 0 | – | – | – | ödedi |
| 33 | 16 Dec | iOS | 0 dk | 0 | 16 Dec 01:01 | 0.1 sa | hayır | kapattı |
| 34 | 20 Dec | iOS | 0 dk | 0 | – | – | – | sürüyor |
| 35 | 23 Dec | iOS | 1 dk | 0 | – | – | – | sürüyor |
| 36 | 23 Dec | iOS | 24 dk | 0 | – | – | – | sürüyor |

- **Kayıttan hemen sonra başlayan:** 36'nın 27'si ilk 15 dakikada denemeye girdi (onboarding sonu).
- **Önce hikâye bitirmeyen:** 36'nın 28'i. Bunlardan ödeyen 9, kapatan 16, sürüyor 3.
- Önce en az bir hikâye bitiren 8 kişiden ödeyen 4, kapatan 4 (bunlardan ikisi #23 ve #27, denemeden önce uzun süre okuyan eski okurlar).
- **Yeniden açan yok:** kapatıp sonra ödemeye dönen kimse yok. #17, #26 ve #29 önce ödedi, aboneliği sonra kapattı.

### (c) Ödeyen ve ödemeyen, aynı pencere
- Ödemeden sonrası sayılmadı. Sürenler (3) dahil değil.
- Okuma dakikası gün düzeyinde: başlangıç günü bütünüyle sayılıyor.

| Pencere | Grup | Kişi | Bitirilen hikâye (ortanca) | Okuma dk (ortanca) | Aktif gün (ortanca) | Deftere kelime (ortanca) | Hiç bitirmeyen |
|---|---|---|---|---|---|---|---|
| İlk 24 saat | ödedi | 13 | 1 | 17,0 | 1 | 0 | 5 |
| İlk 24 saat | ödemedi | 20 | 1 | 6,4 | 1 | 0 | 6 |
| İlk 3 gün | ödedi | 13 | 1 | 26,5 | 1 | 0 | 5 |
| İlk 3 gün | ödemedi | 20 | 1 | 8,1 | 2 | 0 | 6 |
| İlk 7 gün | ödedi | 13 | 1 | 26,9 | 1 | 0 | 5 |
| İlk 7 gün | ödemedi | 20 | 1 | 8,1 | 2 | 0 | 6 |

- Ayıran şey bitirilen hikâye sayısı değil, okuma süresi. Ödeyenin ortancası ilk 24 saatte yaklaşık 2,7 kat (13 ve 20 kişi, ders değil, güçlü hipotez).
- Ödeyenin 3 ve 7 günlük değeri az artıyor: pencere ödeme anında kesiliyor.
- Deftere kelime ekleme iki grupta da ortancada 0; ayırt etmiyor.

### (d) İlk 1 saatte kapatanlar (5)
| # | Platform | Kapatma (başlangıçtan dk) | O gün okuma dk | Sonraki günler okuma dk | Sonra bitirdiği hikâye | Sonra aktif gün |
|---|---|---|---|---|---|---|
| 3 | Android | 1 | 0,1 | 0 | 0 | 0 |
| 13 | iOS | 10 | 7,6 | 54,4 | 6 | 6 |
| 23 | iOS | 1 | 0 | 19,1 | 8 | 7 |
| 24 | iOS | 7 | 2,9 | 0 | 0 | 0 |
| 33 | iOS | 7 | 4,0 | 0 | 0 | 0 |

- 5 kişiden 2'si kapattıktan sonra okumaya devam etti (6 ve 8 hikâye). Bu ikisi ücret alınmasın diye hemen kapatan ama okumayı bırakmayan okurlar; hiçbiri ödemeye dönmedi.
- Öteki 3 kişi o günden sonra hiç gelmedi.

### (e) Yenilemesi açıkken ödemeye dönmeyen
- **0.** Ödemeyen 20 kişinin hepsi yenilemeyi kendisi kapattı. "Ödeme alınamadı" diye biten deneme yok.

### (f) Deneme sonu ekranı (53)
- Gösterilen: **1** (21 Ara, 1.0.6+53; `TrialEndScreenShownAt` dolu 1 profil).
- O okur "ücretsiz devam et"e bastı. "Premium'la devam et" dokunuşu 0, satın alma 0.
- `trialEnd` ödeme ekranı olayı hiç yok.
- **Deneme bitince okuyan:** denemesi bitmiş ve ödememiş 20 kişinin 3'ü bitişten sonra okudu, 7'si uygulamayı açtı. 11 Ara tabanı 0/11'di.

### Ölçüm boşlukları
- Kartlar yalnız 53 sürümünde; 18 Ara öncesi kapatanlar için neden bilgisi yok.
- iOS denemesinde kapatma anı sunucunun bildirimi aldığı an; gün düzeyinde doğru.
