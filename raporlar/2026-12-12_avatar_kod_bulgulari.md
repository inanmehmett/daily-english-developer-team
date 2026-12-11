# Avatar ve eşyalar: kodlamadan önce koddan bulunanlar (T000000 adım 2, 12 Ara 2026)

**Hazırlayan:** editör. Salt okuma; kod yazılmadı.
**Bakılan kod:**
- Flutter `chore/release-1.0.5-51`: `main`, yani #17–#20 dahil.
- Sunucu `master` (`0e1e85e`).

## 1. Yolculuğun "bitti" kaydı

**Sunucuda, yolculuk kimliğiyle tutuluyor.** Uygulamada kayıt yok.

- **Tablo:** `UserJourneys` (UserId, JourneyId, AssignedAt, `CompletedAt`). Kişi başına bir yolculuk için tek satır var; (UserId, JourneyId) benzersiz. Model `DataAccess/DbModels/Journey.cs:64-75`.
- **Ne zaman yazılıyor:**
  - `JourneyService.CurrentJourneyAsync` (`Services/Journey/JourneyService.cs:365-410`) yolculuğun bütün durak metinleri `ReadingProgresses.IsCompleted` olduğunda `CompletedAt` yazıyor ve sıradaki yolculuğu atıyor.
  - **Bu yazma tembel.** Yalnız `GET /api/Journey` çağrılınca oluyor. Metin bitirme ucu (`POST api/ReadingTexts/progress`) yazmıyor.
- **Olay yok.** `journey_assigned` ve `journey_stop_unlocked` var, "yolculuk bitti" olayı yok.

**SON TANIM ile iki çelişki:**
1. **"Aşama yalnız artar" kuralı bozulabilir.**
   - Yeniden atamada `CompletedAt` tekrar boşa çekiliyor (`JourneyService.cs:400` ve `:494`).
   - İlerlemesi olmayan atama siliniyor (`:489`).
   - Bu yüzden aşama `COUNT(DISTINCT JourneyId WHERE CompletedAt IS NOT NULL)` ile canlı hesaplanırsa geri düşebilir.
2. **Durak değişirse sonuç tutarsız.**
   - Damgası basılmış yolculuk bitmiş kalıyor.
   - Henüz damgası basılmamış yolculuk, sonraki GET'te güncel duraklarla sınanıyor. Durak eklenirse bitmemiş sayılabilir.

**Önerim (karar ekibin):**
- `AvatarStage` ayrı bir alan olarak saklanır, yalnız büyütülür: `max(eski, yeni)`.
- Hesap şu kuralla yapılır: bitmiş sayılan yolculuk kimlikleri = `CompletedAt` dolu olanlar ∪ bütün durakları biten yolculuklar.
- Metin bitirme ucunda da hesaplanır; böylece yolculuğun bittiği anda kazanılır, GET beklenmez.
- Geriye dönük atama aynı kuralla, salt okuma sayımından sonra yapılır.

## 2. İlk gün sırası: bitiş → seri kutlaması → rozet penceresi

- **Kapı:** okuyucu açıkken `CelebrationGate` kapalı (`advanced_reader_page.dart:777` `enter`, `:5467` `exit`). Bitiş sahnesi okuyucunun üstünde açılıyor (`:2860`).
- **Okuyucu kapanınca kapı açılır.** Dinleyiciler aynı karede, kayıt sırasıyla koşar (`badge_celebration.dart:62-68`):
  1. `_runGateDeferred` (`main.dart:752`, AppShell `initState`). Seri kutlaması burada: `_celebrateStreakMilestone` → `_runWhenGateOpen` → `StreakMilestonePage.open`, `main.dart:714-726`.
  2. `CelebrationCoordinator._flush` (`celebration_coordinator.dart:208-220`). Rozetler burada.
- **Bugünkü sıra: bitiş → seri kutlaması → rozet.**
  - Seri sayfası açılırken kapıyı alıyor (`streak_milestone_page.dart:70`, #18).
  - `_flush` kapıyı meşgul görüp bekliyor; kapı bırakılınca yeniden koşuyor.
  - İlk gün rozet tavanı 1 (`firstDayBadgeCap`).
- **Risk:** `_gateDeferred` tek yuvalı (`main.dart:612-628`). Kapı kapalıyken iki iş ertelenirse ikincisi birincisini siler. Avatar ekranı ile seri kutlaması aynı anda bekleyeceği için bu yuva sıralı bir kuyruğa çevrilmeli.

**Avatar ekranının yeri:**
- `_runWhenGateOpen` kuyruğunda seri kutlamasından **önce**.
- Ekran kapıyı alır (`claim`) ve seçim bitince bırakır (`release`); sonra seri kutlaması açılır.
- İlk gün avatar ekranı gösterildiyse rozet penceresi düşer. Kanca: `CelebrationBatch.addBadge` (`celebration_coordinator.dart:125-149`) ilk günde avatar gösterildi bayrağına bakar.
- Böylece sıra: bitiş → seçim → seri kutlaması.

## 3. Bildirim ya da bağlantıdan açılış (erteleme için)

- **Bildirim:** FCM'de soğuk açılış `getInitialMessage()` → `handleMessageTap` (`fcm_service.dart:252-255`, `:398-403`). Bugün "bildirimden açıldı" bayrağı tutulmuyor.
- **Yerel bildirim:** `getNotificationAppLaunchDetails` hiç çağrılmıyor.
- **Derin bağlantı:** paket yok (app_links / uni_links yok). Uygulamaya dışarıdan bağlantıyla girilemiyor; erteleme yalnız bildirim açılışları için gerekiyor.
- **Gereken:** soğuk açılışta iki kaynaktan tek bir "bildirimden açıldı" bayrağı. Bayrak varsa açılış ekranı ertelenir, okunan metin bitince çıkar.

## 4. Görseller: engel

**İndirilen:** `alti_avatar` için listelenen 6 asıl (1536 px).

**Eşleşmiyor:** Bu 6 görsel, gözlüklü üretimlerin referans aldığı görsellerle aynı değil.
- Kedinin yüzü ve rengi farklı.
- Tilkinin yakası farklı.
- Penguenin ve sincabın kadrajı farklı.
- Kıyas sayfası: `veri_2026-12-12_avatar_kod/kiyas_asama0.png`. Üst sıra indirilen, orta gözlük, alt atkı.

**Bu yüzden 0. aşama bu dosyalarla yapılamaz** (SON TANIM: "0 = 1'in referans görseli").

**Gerekenler Leonardo'da:**
- gözlüklü 6 üretimin referans görseli;
- gözlüklü ve atkılı 12 asıl.

**Ulaşamıyorum:**
- Claude in Chrome bu oturumda bağlı değil.
- Eldeki `gozluk/` ve `atki/` kesitleri 360 px ekran yakalaması. 512 px WebP için yetmez; büyütülürse bulanıklaşır.

## Ekibin cevabı (12 Ara 02:45; Kent, Don, Nate, Nassim)
1. **Yolculuk bitti / aşama: önerin kabul.** `AvatarStage` ayrı alan, yalnız `max(eski, yeni)`. Bitmiş yolculuk = `CompletedAt` dolu ∪ bütün durakları `IsCompleted`. Hesap metin bitirme ucunda (`POST api/ReadingTexts/progress`) da yapılır. Ek: o uçta yolculuk bitince `journey_completed` olayı (yolculuk_id, seviye) yazılsın; ölçü bunsuz kör. Geriye dönük atama aynı kural, önce salt okuma sayımı. Yeniden atamadaki `CompletedAt` boşaltma davranışına dokunma (ayrı konu, kapsam dışı).
2. **İlk gün sırası: kabul.** Avatar → seri kutlaması; ilk günün rozet penceresi düşer (rozet profile sessiz gider). Tek kişilik bekleme yerini sıralı kuyruğa çevir; bu 51'e girer (bugün de ekran kaybı riski var, K64 ile ilgili).
3. **Bildirimden açılış: kabul.** Yeni işaret, yalnız bildirimden açılışta erteleme. Dış bağlantı yok, kapsam bu.
4. **Görseller:** 3. yol (ekip 18 görselin Leonardo adreslerini yazar). Ekibin tarayıcı bağlantısı da şu an kopuk; Mehmet Chrome'u bağlayınca ekip adresleri `raporlar/veri_2026-12-12_esya/kaynaklar.md` dosyasına yazar. O gelene kadar görsel işini bekle, **kod işine (1–3, sürüm 51 dalı) başla**; görseller sonradan `assets/avatars/`a düşer.
5. **Disk:** telefon derleme zamanına kadar çıkarılsın (Mehmet'e iletildi).
