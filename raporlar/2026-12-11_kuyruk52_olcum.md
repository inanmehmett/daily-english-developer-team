# Kuyruk 52: Deneme iptal edenler, başlangıç değeri (11 Ara 2026)

Salt okuma, canlı veritabanı, 11 Ara 00:55 TR. Müşteri = `Users.AccountKind='customer'`. Kaynaklar: `Subscriptions`, `SubscriptionHistories`, `UserEvents` (aktif gün, TR günü), `ReadingActivityDaily` (okuma dakikası). Arka plan: `raporlar/2026-12-10_deneme_iptal_edenler.md`.

## Özet
- 26 müşteri denemesi (7 Kas'tan beri). **7'si ödemeye döndü**, **16'sı yenilemeyi kapattı**, 3'ü yenilemesi açık sürüyor.
- 16 iptalin 11'inin denemesi bitti, 5'inin denemesi sürüyor (13–14 Ara'ya kadar açık).
- **İptal erken geliyor:** 16'nın 8'i denemenin ilk gününde kapattı, 4'ü ilk 11 dakikada. Ortanca: denemenin 1,25. günü.
- **Deneme bitince okuma sıfır:** denemesi biten 11 kişinin hiçbiri bitişten sonra okumadı (0 dk). Uygulamayı açan 1 kişi (2 gün, 0 dk okuma).
- **İptal ile bitiş arasında okuyan var:** 16 kişinin 5'i iptal gününden sonra okudu, toplam 101 dk. Bunun 85 dk'sı iki kişiden.

Başlangıç değeri (52.1): **iptal edenlerin bitişten sonra ücretsiz katmanda okuma payı 0/11.** 14 günlük pencereyi dolduran yalnız 2 kişi var, 7 günü dolduran 5 kişi; hepsi 0.

## Tanımlar
- **İptal anı:** aboneliğin ilk `AutoRenewDisabled` (iOS, `DID_CHANGE_RENEWAL_STATUS`) ya da `Cancelled` (Android, `SUBSCRIPTION_CANCELED`) satırının `CreatedAt`'i. Bu, sunucunun mağaza bildirimini işlediği an; mağazanın kendi imza zamanı saklanmıyor. Bildirimler saniyeler içinde geliyor, gün düzeyinde fark yok.
- **Deneme:** geçmişinde `TrialStarted` olan, hediye olmayan abonelik. Ödeme = `Renewed` ya da `Purchased`.
- **Aktif gün:** `UserEvents`, TR günü, tekil. **Okuma dakikası:** `ReadingActivityDaily.DurationMs`.
- "İptalden sonra" = iptal gününden sonraki günler (iptal günü ayrı sütunda).

## 1. Kohort (26 deneme)
| Durum | Kişi |
|---|---|
| Ödemeye döndü (hepsi iOS) | 7 |
| Yenilemeyi kapattı, deneme bitti | 11 (iOS 8, Android 3) |
| Yenilemeyi kapattı, deneme sürüyor | 5 (iOS 4, Android 1) |
| Yenilemesi açık, deneme sürüyor | 3 |

## 2. İptal edenler, kişi başı (16)
Sıra deneme başlangıcına göre; kimlik yok.

| # | Platform | Durum | İptal günü (TR) | Denemenin kaçıncı günü | Aktif gün (iptal öncesi) | Aktif gün (iptal günü sonrası) | Okuma dk (öncesi) | dk (iptal günü) | dk (sonrası) | Bitişten sonra aktif gün | Bitişten sonra dk |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | iOS | bitti | 14 Kas | 6,7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | Android | bitti | 19 Kas | 0,0 (1 dk) | 0 | 0 | 0 | 0,1 | 0 | 0 | 0 |
| 3 | iOS | bitti | 24 Kas | 0,2 | 1 | 2 | 0 | 42,6 | 30,7 | 0 | 0 |
| 4 | iOS | bitti | 27 Kas | 1,6 | 3 | 0 | 5,7 | 0,3 | 0 | 0 | 0 |
| 5 | Android | bitti | 3 Ara | 7,4 | 3 | 0 | 27,4 | 0 | 0 | 0 | 0 |
| 6 | iOS | bitti | 30 Kas | 2,8 | 2 | 2 | 1,5 | 0 | 0 | 2 | 0 |
| 7 | iOS | bitti | 1 Ara | 0,9 | 2 | 1 | 1,0 | 1,1 | 5,1 | 0 | 0 |
| 8 | iOS | bitti | 30 Kas | 0,0 (10 dk) | 1 | 5 | 0 | 7,6 | 54,4 | 0 | 0 |
| 9 | iOS | bitti | 2 Ara | 0,2 | 1 | 1 | 0 | 9,8 | 0 | 0 | 0 |
| 10 | iOS | bitti | 4 Ara | 1,6 | 2 | 0 | 20,6 | 0,6 | 0 | 0 | 0 |
| 11 | Android | bitti | 6 Ara | 2,1 | 2 | 0 | 4,8 | 0 | 0 | 0 | 0 |
| 12 | Android | sürüyor | 10 Ara | 6,1 | 1 | 0 | 23,2 | 0 | 0 | – | – |
| 13 | iOS | sürüyor | 10 Ara | 4,5 | 1 | 0 | 9,1 | 0 | 0 | – | – |
| 14 | iOS | sürüyor | 6 Ara | 0,0 (1 dk) | 17 | 3 | 67,5 | 0 | 10,1 | – | – |
| 15 | iOS | sürüyor | 7 Ara | 0,0 (7 dk) | 1 | 0 | 0 | 2,9 | 0 | – | – |
| 16 | iOS | sürüyor | 8 Ara | 0,2 | 2 | 1 | 38,8 | 43,0 | 0,8 | – | – |

Veri notları:
- **#1:** hesapta hiç `UserEvents` yok; olaylar başka bir hesaba (misafir birleştirme öncesi) yazılmış olabilir. Sıfırlar "gelmedi" değil "ölçülemedi" de olabilir.
- **#5:** Android `Cancelled` bildirimi deneme bitişinden 9,6 saat sonra geldi. Bu kullanıcı iptali değil, Play'in bitişte yolladığı kayıt olabilir. Okuma sütunlarını etkilemiyor.
- **#2:** iptalden sonra aynı abonelikte ikinci bir `TrialStarted` satırı var (Play'in tekrar bildirimi); durum `Expired`.
- **#14:** 10 Ara raporundaki "kayıt 54" (denemeden önce de okuyordu: 17 aktif gün).

## 3. Toplamlar
| Ölçü | Değer | Veri noktası |
|---|---|---|
| İlk gün içinde iptal | 8 | 16 |
| İlk 11 dakikada iptal | 4 | 16 |
| İptal gününden sonra en az 1 aktif gün | 7 | 16 |
| İptal gününden sonra okuyan | 5 (101,1 dk) | 16 |
| İptal günü okuyan (> 0 dk) | 9 (108,0 dk) | 16 |
| Bitişten sonra uygulamayı açan | 1 | 11 |
| Bitişten sonra okuyan | **0** | 11 |
| Bitişten sonra 7 gün içinde okuyan | 0 | 5 (7 günü dolanlar) |
| Bitişten sonra 14 gün içinde okuyan | 0 | 2 (14 günü dolanlar) |

## 4. Ne söylüyor
- İptal ödeme anından değil denemenin başından geliyor: 4 kişi denemeyi başlatıp 11 dakika içinde kapattı. Bu "deneyip unutmamak için hemen kapatma" davranışı. "Sadece bakmak istedim" ve "Pahalı" seçenekleri burada ayrışacak.
- Okur iptal ettikten sonra da bir süre okuyor (5/16), ama deneme bitince kimse dönmüyor (0/11). Kuyruk 52'nin "Denemen … kadar açık" ve "Denemen bitti, her gün bir hikâye ücretsiz devam" kartları tam bu kırılmayı hedefliyor.
- Veri az: 16 iptal, 11 bitiş. Sonuç ölçüsü (bitişten sonra 14 günde okuma payı) 52'nin kartları yayına girdikten sonra en erken 4–6 haftada okunur hâle gelir.

## 5. Geri bildirim (madde 6)
- **6a, profildeki giriş:** `lib/features/user/presentation/pages/profile_page.dart:1858` ("Geri bildirim gönder", `_settingsTile`). Sayfanın en altında: başlık, istatistik şeridi, okuma listesi rafı, rütbe çubuğu ve rozet ızgarasından sonra, durum satırlarının **sonuncusu** (Premium, seviyeyi yeniden ölç, belgeli değerlendirme, profil bilgileri, paylaş, değerlendir, sonra geri bildirim), altında yalnız Ayarlar ve sürüm satırı. Diğer satırlarla aynı görünüm, vurgu yok. Uygulamada başka giriş yok (`showFeedbackSheet` yalnız burada çağrılıyor). Ekran görüntüsü alınamadı (bu ortamda cihaz yok); yer kod üzerinden.
- **6b, 7 Ara "diziyi açamıyorum":** `17b0d4a0` (Flutter, 9 Ara, "fix(journey): open series episodes that are not in the flat catalog") kök sebebi gideriyor. Dizi bölümleri katalog listesinde yok; yolculuk durağı, hikâye bildirimi ve okuma listesi kitabı yalnız orada arıyordu, dokunuş sessizce boşa gidiyordu. Düzeltme `BookListViewModel.findBook` ile önce katalog, sonra sunucu, çevrimdışıysa cihazdaki kopya; bulunamazsa "açılamadı" mesajı. Flutter PR #9 ile `main`'e girdi (010b6f2). **Henüz kullanıcıda değil:** `main`'deki sürüm 1.0.4+50, düzeltme sürüm 51 ile çıkacak.
- Geri bildirim tablosu: hâlâ 5 kayıt (2 hata, 2 fikir, 1 diğer).

## Uygulama ve sunucu (madde 2–4)
- Uygulama: Flutter PR #15 (`feat/trial-cancel-cards-build-51`, #13'e bağlı). Sunucu: backend PR #61 (`feat/trial-cancel-reason`, #60'a bağlı). İkisi de birleştirilmedi.
