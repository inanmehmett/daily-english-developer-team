# Seri kutlaması teşhisi

16 Ara 2026. Salt okuma, kod okuyarak; cihazda doğrulanmadı.
Depo: `Flutter`, dal: `main` (son kayıt c8863ba5). Kod değiştirilmedi.

## Özet

Ekibin hipotezi büyük ölçüde doğrulandı, ama bir parçası yanlış ve yanlış parça düzeltmeyi etkiliyor.

- **Doğru:** `lastActivityAt`'i yalnız iki yer yazıyor; üç etkinlik (günün quizi, metin quizi, kelime çalışması) onu hiç yazmıyor. Kutlama bu yüzden `claim`'de düşüyor.
- **Yanlış:** "Seri sonradan genel yenilemeyle gelir" doğru değil. Quiz yolları seriyi sunucu cevabından hemen yazıyor (`applyXpEvent`), kutlama kararı da o anda veriliyor.
- **Sonuç:** Düzeltme sırası kritik. `syncAfterActivity`'yi `applyXpEvent`'ten SONRA çağırmak işe yaramaz (bkz. 2). `noteActivity` seriyi yazan çağrıdan ÖNCE yapılmalı.

## 1. `lastActivityAt` yazarları

- Alan ve tek yazıcı: `xp_state_service.dart:371` (alan), `:377` `noteActivity()`.
- `noteActivity()` çağıranlar (tamamı):
  - `xp_state_service.dart:366` `syncAfterActivity()` içinde. Tek çağıranı `reading_session_service.dart:159` (`_creditCompletion`).
  - `main.dart:1151` SignalR `streakUpdated`, `updateStreak`'ten hemen önce.
- Okuyan tek yer: `main.dart:750` (`_celebrateStreakMilestone`).
- Başka hiçbir yerde yok. (`reading_session_tracker.dart:150` ve `advanced_reader_page.dart:1991` aynı adlı ama ilgisiz bir metot: okuma süresi sayacı.)
- Hipotez bu kısmıyla doğrulandı.

## 2. Dört akış: sunucu cevabından sonra ne oluyor

Kutlama zinciri: seri değişince `XPStateService.updateStreak` snapshot yayar (`xp_state_service.dart:247–253`, `_emitSnapshot` `:276`) → `main.dart:812–817` dinleyici `previous = _lastSeenStreak` ile `_celebrateStreakMilestone` çağırır → `StreakMilestone.claim` (`streak_milestone_page.dart:39–56`) → kapı açılınca `StreakMilestonePage.open` (`main.dart:753–758`).

`claim` kararı yayın anında senkron veriliyor: `lastActivityAt` argümanı `main.dart:750`'de çağrı anında okunuyor.

`claim` şartları (`streak_milestone_page.dart:43–56`): `current >= 1`, `previous == current - 1`, `lastActivityAt` bugün, o gün daha önce kutlanmamış (`streak_celebrated_on` kaydı).

**a) Okuma bitişi** (`reading_session_service.dart:134–161`)
- Cevap seriyi taşımıyor. `_creditCompletion` (`:155`) `applyXpEvent(dailyXpDelta)` sonra `syncAfterActivity()` çağırıyor (`:158–159`).
- `syncAfterActivity`: önce `noteActivity()` (`xp_state_service.dart:366`), sonra önbelleksiz `/level` + `/streak` (`:367–368`, `:413+`), `afterActivity: true` olduğu için seri 60 sn korumasına takılmadan yazılır (`:495–498`).
- Sıra doğru: `lastActivityAt` seri yayınından önce yazılıyor. Kutlama yoluna ulaşıyor.
- Tek ön şart: `xpEarned > 0` (`reading_session_service.dart:156`). Aksi halde ne `noteActivity` ne senkron.

**b) Günün Quizi** (`vocabulary_quiz_cubit.dart:488–506`, `daily` bayrağı `_isDaily`)
- Cevaptan `applyXpEvent(newTotalXP, dailyXpDelta, streak: result.streak.currentStreak, longestStreak)` (`:496–501`). `streak > 0` ise `updateStreak` (`xp_state_service.dart:342–344`).
- `noteActivity` yok, `syncAfterActivity` yok. Yayın anında `lastActivityAt` null (gün içinde başka etkinlik olmadıysa) → `claim` `streak_milestone_page.dart:47`'de `false`.
- Seri sayısı yine de hemen güncelleniyor (kutlama dışındaki yüzeyler için iyi haber).

**c) Metin quizi** (`reading_quiz_cubit.dart:139–153`)
- Günün quizi ile aynı örüntü: `applyXpEvent(... streak: data.streak.currentStreak ...)` (`:143–148`), `noteActivity` yok. → `claim` düşer.

**d) Kelime çalışması** (`vocabulary_repository_impl.dart:896–912`)
- `applyXpEvent` çağrılıyor, `streak` yalnız cevapta `data['streak']` varsa geçiyor (`:902–908`). Sunucu bu uçta (`/api/ApiUserVocabulary/session/{id}/complete`) seri döndürüyor mu, kodda belli değil (backend'e bakılmalı).
- Döndürüyorsa (b) ile aynı: yayın var, `lastActivityAt` yok → kutlama yok. Döndürmüyorsa seri hiç güncellenmez (yalnız SignalR veya sonraki `refreshIfStale`) ve kutlama SignalR'a kalır.

**Kritik sıra bulgusu.** Ekibin önerisi ("sunucu cevabından sonra okuma yolundaki gibi `syncAfterActivity`") quiz yollarında tek başına yetmez. `applyXpEvent` içinde `updateStreak` yayını zaten `noteActivity`'den ÖNCE çıkıyor; `claim` o anda düşüyor ve günlük hak harcanmıyor ama fırsat geçiyor. Sonradan `syncAfterActivity`'nin çekimi seriyi değişmemiş bulur (`streak != _streak` yanlış, `xp_state_service.dart:497`), yeni bir artış yayını olmaz, `previous == current` kalır. Doğru yapı: `noteActivity()` çağrısı `applyXpEvent`'ten önce (veya `applyXpEvent` içinde `streak` verilmişse `updateStreak`'ten önce).

SignalR yarışı: `streakUpdated` (`main.dart:1149–1152`) `noteActivity` + `updateStreak` yapıyor. Sunucu push'unu REST cevabından ÖNCE ulaştırırsa quiz yollarında kutlama çıkabilir; REST önce gelirse çıkmaz (SignalR'ın `updateStreak`'i değişmemiş seri yazar, `previous == current`). Bu yarış kodda belirlenemiyor.

## 3. Okuma yolunda "tam +1" neden tutmayabilir

`previous` yerel `_lastSeenStreak` (son yayındaki seri, `main.dart:813–815`), sunucunun önceki serisi değil. Olası kopmalar (hepsi kod okumasından çıkarım, kanıtlanmadı):

1. **Aynı gün önce quiz.** Gün içinde ilk etkinlik quiz/kelime ise seri `previous → current` o anda yayınlanır ve kutlama kaçar. Sonra okuma yapılınca `previous == current`, kutlama yok. Mehmet günün quizini okumadan önce çözüyorsa gerçek akışta hiç görmemesinin en olası açıklaması bu (okuma yolunda kutlama çıkabilirken).
2. **Genel yenileme yarışı.** `syncAfterActivity`'den önce başka bir `fetchFromAPI` / `refreshIfStale` (örn. okuyucu çıkışında `advanced_reader_page.dart:5519`, ana sayfa `home_page.dart:543`) yeni seriyi `lastActivityAt` hâlâ null iken yazarsa kutlama kaçar. Sunucu cevabı ile `noteActivity` arasındaki pencere kısa (`applyXpEvent` içindeki önbellek yazımları, `reading_session_service.dart:158`) ama sıfır değil.
3. **Yerel seri bayat.** `/streak` 5 dk önbellekli ve okuma/quiz yazmaları onu düşürmüyor (`cache_interceptor.dart:37–61`); genel çekim eski seriyi 60 sn sonra geri yazabilir (`xp_state_service.dart:495–498`). Yerel `previous` sunucudakinden küçük/büyük olursa `previous != current - 1`.
4. **Sunucu düşüşü.** Kırılmış seri dün sıfırlanmadıysa sunucu cevabı `current = 1` iken yerel `previous` eski büyük sayı olabilir; "tam +1" tutmaz. Sunucunun `/streak` gün başında düşürüp düşürmediği kodda görünmüyor.
5. **Kapı.** Kutlama `_runWhenGateOpen` kuyruğuna girer (`main.dart:631–640`); okuma/quiz ekranı açıkken bekler. Kuyruk boşalmazsa görünmez. Test menüsü kapıyı ve `claim`'i atlıyor (`home_page.dart:921` doğrudan `StreakMilestonePage.open`), bu yüzden "testte çalışıyor".
6. `claim` günlük hakkı yayında hemen harcıyor (`streak_milestone_page.dart:52–53`). Kapı kuyruğundaki iş sonra iptal olursa (`main.dart:757`: `currentStreak != current`) o günün hakkı yanmış olur.

## 4. Tetikleyici: kim çağırıyor, hangi akıştan ulaşılıyor

- Tek tetikleyici: `main.dart:812–817`, `XPStateService.snapshotStream` dinleyicisi. `claim`: `main.dart:746–751`. Sayfa: `StreakMilestonePage.open` `main.dart:758`.
- Kabuk durdukça dinleyici canlı; okuyucu ve quiz üstüne itilmiş sayfalar olduğu için dinleyici onlar açıkken de çalışır, kutlama kapı açılınca gelir.
- Ulaşılabilirlik: dört akış da snapshot yayını üretiyor, yani yola ulaşılıyor. Kutlamayı engelleyen tek şey `claim` içindeki `lastActivityAt` şartı (`streak_milestone_page.dart:47`) ve (3)'teki sıra koşulları.
- Üretimde `main.dart:1186` yorumu: ayrı toast kaldırıldı, seri artışı yalnız bu sayfada kutlanıyor. Yani kutlama çıkmayınca kullanıcı hiçbir geri bildirim görmüyor.

## 5. Akış başına sonuç

| Akış | Sonuç | Neden |
|---|---|---|
| Okuma bitişi | **belirsiz (çıkabilir)** | `noteActivity` doğru sırada (`xp_state_service.dart:366`). Çıkması için bugünün İLK seri artışı olması ve `xpEarned > 0` gerekir; 3.1–3.4 koşulları tutmazsa çıkmaz. |
| Günün Quizi | **çıkmaz** (SignalR REST'ten önce gelirse çıkabilir) | `lastActivityAt` yazılmıyor, `claim` `streak_milestone_page.dart:47`'de düşüyor. |
| Metin quizi | **çıkmaz** (aynı istisna) | `reading_quiz_cubit.dart:143` yolunda `noteActivity` yok. |
| Kelime çalışması | **çıkmaz** (seri cevapta gelmiyorsa ayrıca seri de bayat) | `vocabulary_repository_impl.dart:904`: `noteActivity` yok; sunucu `streak` veriyor mu belirsiz. |

## 6. Halka boyutu (değiştirilmedi)

`streak_milestone_page.dart:480–481`, sınıf `_StreakRingsPainter`:
- `_innerRadius = 135` (ilk halka yarıçapı)
- `_ringStep = 62` (halkalar arası adım)
- Çizim: `:493–495`, `_innerRadius + i * _ringStep`.
%15 küçültme için ikisi de 0,85 ile çarpılır (yaklaşık 115 ve 53); alev, başlık ve şerit konumları ayrı (`_stageCenter`, `:300` dolayı) ve etkilenmez. Rozet ekranının halkaları `core/widgets/badge_celebration.dart` içinde, ayrı.

## 7. En küçük düzeltme noktaları

1. `reading_quiz_cubit.dart:143`, `vocabulary_quiz_cubit.dart:496`, `vocabulary_repository_impl.dart:904`: `applyXpEvent`'ten ÖNCE `getIt<XPStateService>().noteActivity()` (yalnız cevapta `streak > 0` ise). Alternatif, tek nokta: `xp_state_service.dart:342` `applyXpEvent` içinde `streak` verilmişse `updateStreak`'ten önce `noteActivity()`.
2. `vocabulary_repository_impl.dart:902–908`: sunucu `streak` vermiyorsa cevaptan sonra `syncAfterActivity()` (burada sıra sorunu yok, çünkü yayın yok).
3. `reading_session_service.dart:156`: `xpEarned <= 0` erken dönüşü; XP vermeyen ama seriyi artıran bitişte `noteActivity` yine de yazılsın.
4. Kararı yerel önbelleğe değil sunucu önceki/yeni serisine bağlamak (ekibin 3. önerisi) şu an kodda yok. En küçük sürüm: `claim`'in `previous` değerini `main.dart:814`'te `_lastSeenStreak` yerine sunucudan gelen önceki seriyle beslemek. Bu sunucu cevabında "önceki seri" alanı gerektirir, kodda yok; backend değişikliği.
5. `streak_milestone_page.dart:480–481`: halka %15 (ayrı, görsel iş).

## Kanıt için gerekenler (YAPILMADI)

Bu rapordaki hiçbir sonuç cihazda doğrulanmadı. Gerekenler:

1. Simülatörde, test menüsü kullanmadan, yeni hesapla dört akışı ayrı günlerde dene: (a) ilk hikâyeyi bitir, (b) ertesi gün yalnız Günün Quizi, (c) yalnız kelime çalışması, (d) metin quizi. Her biri için kutlama çıktı mı, `streak_celebration_shown` düştü mü.
2. Geçici log (kalıcı değil): `main.dart:812–817` içinde `previous`, `current`, `lastActivityAt`; `claim` içinde hangi şartta düştüğü; `applyXpEvent`'e gelen `streak` ve `noteActivity` anı.
3. Kelime çalışması cevabında `streak` alanı var mı (ağ yanıtı veya backend kodu).
4. SignalR `streakUpdated`'ın REST cevabına göre sırası (quiz akışlarında).
5. Mehmet'in hesabında son 14 günün seri artışları ile `streak_celebration_shown` olayları yan yana (okuma yolu hiç çıkmıyorsa 3.1 yerine 3.2–3.5'e bakılmalı).
6. Önbellekli `/streak`'in 60 sn–5 dk penceresinde seriyi geri yazdığı (3.3) ve sunucunun gün başı düşüşü (3.4) ayrıca gözlenmeli.

## Ek (16 Ara, editör, canlı veri + sunucu kodu): Mehmet'in 16 Ara 00:49 serisi neden kutlanmadı

**Düzeltme:** Bu ekin ilk hâli (`5c44029`) yanlıştı. Orada "okuma ucu dondurmalı seriyi 0 gösteriyor" deniyor ve sunucu düzeltmesi öneriliyordu. Yazma yolu dondurma harcarken `LastFreezeUsedAt`'i de yazıyor; alanın Ağustos'ta kalması 16 Ara'da dondurma harcanmadığını gösteriyor. O öneri geri çekildi, sunucu PR'ı açılmadı.

**Doğru zincir (hesap `0c54…`, sürüm 52; `LearningActivities` ve `UserProfiles`):**
- Seri günleri 13 ve 14 Ara, seri 2. 15 Ara'da XP'li etkinlik yok. 02:00'deki 18 saniyelik okuma 0 XP getirdi.
- Dondurma yok (`FreezeCount` 0). Saatlik bakım işi 16 Ara gece yarısından sonra seriyi kırdı: `CurrentStreak` 0, `BrokenStreakValue` 2.
- 00:47 açılış: `/streak` 0 döndü. Bu doğru, seri gerçekten kırıktı.
- 00:49:13 hikâye bitti. Yazma yolu seriyi 1'den başlattı. Bitiş, telafi penceresinde olduğu için `TryRepairAsync` seriyi 2 + 1 = 3'e onardı (`ReadingTextsController.cs:1470`, `LastRepairAt` 00:49:15). SignalR `streakUpdated` {currentStreak 3, streakRepaired true} gitti (`streak_milestone` olayı 00:49:15).

**Uygulama neden hiçbir şey göstermedi:**
1. **Alevli kutlama** bilerek çıkmadı. Önceki değer 0, yeni değer 3; telafi "+1" değil. Kural `streak_milestone_page.dart:44`'te, gerekçesi `main.dart:745` civarındaki İ6 notunda.
2. **Telafi mesajı** ("Serin kurtarıldı", `streakRepairedToast`) da çıkmadı. `main.dart:1170` civarında mesaj yalnız `CelebrationGate.isOpen` iken gösteriliyor. 00:49:15'te okur bitiş ekranındaydı, kapı kapalıydı, mesaj sessizce düştü. Kuyruğa da alınmıyor.

**Sorun mu:** Evet. Kırılan serisini hikâye bitirerek kurtaran okur, en güçlü motivasyon anında hiçbir şey görmüyor. Seri sessizce 0'dan 3'e geçiyor.

**Önerilen düzeltme (uygulama, 53, "seri kutlaması" maddesine eklenir):**
- Telafi mesajı kapı kapalıyken düşmesin; kapı açılınca gösterilsin (`_runWhenGateOpen` ile, alev kutlamasıyla aynı yol).
- **Mehmet kararı (16 Ara):** "Telafi için mesaj yeter." Telafiye ayrı alevli kutlama yapılmaz; yalnız bekletilip gösterilen mesaj eklenir.
