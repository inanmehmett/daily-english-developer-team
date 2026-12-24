# Instagram hikâye denemesi için veri (kuyruk 70)

24 Ara 2026. Salt okuma: kod (sunucu `master` = `origin/master`, `9e831252`; uygulama `origin/main`) ve canlı veritabanı (salt okuma sorgusu). Canlıya yazma yok.

## 1. Ücretsiz okuma kuralı bugün (koddan)

**Özet (3 satır):**
1. Her zaman açık 5 metin (`IsStarterPack`) hak harcamadan, seviye fark etmeden okunur.
2. Bunun dışında günlük hak var: hesabın ilk yerel gününde 2, sonra günde 1. Hak birikmez. Havuzdaki (`IsDailyUnlock`, 21 metin) herhangi bir metne ya da yolculuktaki sıradaki ücretsiz durağa harcanır. Açılan metin kalıcı olarak açık kalır.
3. Yolculuğun 1. durağı 13 Ara kararından beri günlük haktan düşmeden kendiliğinden açılıyor. 2. ve sonraki ücretsiz duraklar hâlâ günlük hakla açılıyor.

**`okuma_yolu_sinirlari.md`'deki "günde bir ücretsiz durak + başlangıç yolculuğu 4 durak + her yolculuğun ilk 2 durağı" kuralı hâlâ geçerli mi?** Durak sayıları geçerli, ama bu duraklar ek hak değil:
- Canlıda `FreeStopCount` starter-a1/a2/b1 için 4, new-in-town / coffee-shop-stories / world-cities-b1 için 2. Yani sınır yazıldığı gibi.
- Fakat ücretsiz durak, günlük haktan ayrı bir şey değil. 1. durak hariç her durak aynı günlük hakkı harcıyor. "Günde bir durak **ve** ilk 2 durak" diye iki ayrı hak yok; **tek hak var**, ilk gün 2, sonra günde 1.
- Ücretsiz durak yalnız sırası gelince açılır: sıra okurun o anki yolculuğundaki ilk bitmemiş durak. Sonraki yolculuğa (new-in-town vb.) başlangıç yolculuğu bitince geçilir.

**"1. durak ücretsiz" değişikliği (karar 13 Ara 01:07, sunucu H1):** Okur yolculuğu ilk gördüğünde 1. durak `CountsTowardDailyAllowance = false` kaydıyla açılıyor. Durum her zaman `Open` oluyor, günün hakkı başka metne kalıyor. Canlıda üç başlangıç yolculuğunun 1. durağı (1275, 1070, 960) zaten her zaman açık metin olduğu için yeni okura ek bir metin kazandırmıyor; farkı yalnız sonraki yolculuğun 1. durağında (829, 817, 991) gösteriyor.

Kod kaynakları:
- Kuralın tek kaynağı ve hak sayıları: `DailyEnglish/Services/FreeUnlock/FreeUnlockService.cs:26-44` (`FirstDayAllowance = 2`, `DailyAllowance = 1`)
- Okuma izni = her zaman açık metin **ya da** açılmış metin: `FreeUnlockService.cs:70-71` (`HasFreeAccess`). Okuma ucu bunu kullanıyor: `Controllers/Api/ReadingTextsController.cs:209-212`, `:443-445`. Seviye kontrolü yok.
- Havuzdan açma (okur metni kendisi seçer, dönen bir "günün metni" yok): `FreeUnlockService.cs:87-99`
- Günlük hak sayımı (yalnız `CountsTowardDailyAllowance` olan açmalar, yerel gün başından beri): `FreeUnlockService.cs:123-134`, `:162-174`
- Durak açma hak harcar, her zaman açık metin durak olarak açılsa bile: `FreeUnlockService.cs:101-109`, `Services/Journey/JourneyService.cs:296-333`
- 1. durak haktan düşmez: `FreeUnlockService.cs:111-121`, `JourneyService.cs:138` (ücretsiz okurda `OpenFirstStopAsync`), `:334-363`
- Durak durumu (Open / Available / Tomorrow / Premium): `JourneyService.cs:652-674`
- Bildirimdeki erişim aynı kural: `Services/PushNotificationService/StoryAccess.cs:43-53`, `:65-69`

Bekleyen olası değişiklik: kuyruk T000000000000000000000000 madde 15(b), başlangıç yolculuğunun 1–4. duraklarını haktan düşmeden açmak. Yalnız ücretsiz alanı genişletir; aşağıdaki "kesin" listeyi daraltmaz.

## Hesapsız (misafir) okur okuyabilir mi?

Evet, okuyabilir. Giriş ekranında "Misafir olarak devam et" düğmesi var (`Flutter lib/features/auth/presentation/pages/login_page.dart:999`, `origin/main`). Seviye ölçümünden sonra da misafir hesabı açılıyor (`lib/features/level_progression/presentation/level_measure_view.dart:339`). Sunucu bu okura gerçek bir kullanıcı kimliği veriyor (`IsAnonymous = true`; `Controllers/Api/AuthorizationController.cs:1299-1340`). Ücretsiz kuralı kayıtlı okurla aynı. Okuyucuda misafire özel bir kısıt bulunmadı. Misafir yalnız satın alamıyor (önce kayıt istiyor), okumayı bu etkilemiyor. Silip yeniden kurarsa aynı telefonda aynı misafir hesabı geri geliyor, ilk gün hakkı yenilenmiyor.

## 28 Ara – 3 Oca: kesin ücretsiz liste

Canlı veri, 24 Ara akşamı. Yalnız `IsActive` metinler. Ses ölçütü: metnin atanmış sesiyle her cümlenin klibi var, süre ve kelime zamanlaması dolu.

### A) Koşulsuz kesin: 5 metin (her zaman açık, hak harcamaz, her seviyeye açık)

| # | Kimlik | İngilizce ad | Türkçe ad | Seviye | Sesli |
|---|---|---|---|---|---|
| 1 | 1275 | Show Me Your Dinner | Akşam Ne Yedin? | A1 | Evet (36/36) |
| 2 | 1276 | One More Story | Bir Masal Daha | A1 | Evet (43/43) |
| 3 | 916 | Two Cups | İki Bardak Çay | A1 | Evet (42/42) |
| 4 | 1070 | The Cat Knows the Time | Saati Bilen Kedi | A2 | Evet (30/30) |
| 5 | 960 | The Good Plates | Misafir Tabakları | B1 | Evet (35/35) |

1275, 1070 ve 960 aynı zamanda A1, A2 ve B1 başlangıç yolculuklarının 1. durağı. Yeni okur seviyesine göre ilk metin olarak bunlardan birini görüyor.

Not: Sunucu seviye kontrolü yapmıyor, bu 5 metin her okura açık. Ancak A1 okurun ana sayfası 960'ı öne çıkarmaz; okur onu kütüphanede B1 sekmesinde bulmalı. "Açık" kesin, "kolay bulunur" kesin değil.

### B) Kesin ama koşullu: günlük hakla (2 metin)

7'ye tamamlamak için koşulsuz açık başka metin yok. Hafta boyunca yeni okurun en az 8 hakkı oluyor (ilk gün 2 + 6 gün × 1). Bu hak havuzdaki 21 metinden istediğine harcanabilir. Okur o gün hakkını kullanmışsa metin ertesi gün açılır.

| # | Kimlik | İngilizce ad | Türkçe ad | Seviye | Sesli | Durum |
|---|---|---|---|---|---|---|
| 6 | 1278 | Who Ate My Biscuits? | Bisküvileri Kim Yedi? | A1 | Evet (35/35) | Havuzda, A1 başlangıç yolculuğunun 3. durağı. Günlük hakla açılır. |
| 7 | 1277 | Lights Out | Işıklar Söndü | A1 | Evet (40/40) | Havuzda, A1 başlangıç yolculuğunun 4. durağı. Günlük hakla açılır. |

Bu iki metin herhangi bir seviyeden okurun hakkıyla açılabilir. Ancak hak tek: okur onu yolculuktaki başka bir durağa ya da başka bir havuz metnine harcarsa bu ikisi o gün açılmaz. Instagram'da bunları "ücretsiz" diye adlandırmak yerine "her gün 1 hikâye daha ücretsiz (ilk gün 2)" demek doğru olur.

A2 ve B1 için B'nin eşdeğeri (aynı koşulla): A2 1077 Three Stops Too Far / Dokuz Yıl Sonra (sesli 25/25), 1045 Baba Yaga / Baba Yaga'nın Kulübesi (sesli 49/49). B1 962 The Tin Teapot / Çöp mü, Kutu mu? (sesli 30/30), 961 The Frame / Kırk Yıllık Çerçeve (sesli 40/40).

### Kesin değil

- **Havuzun geri kalanı (21 metin):** her biri açılabilir, ama okur haftada ancak 8 tanesini seçebilir. Hangisinin seçileceği okura kalmış.
- **Havuzda sesi eksik ya da atanmış sesle olmayanlar:** 984, 1024, 1088'de metne ses atanmamış (klipler başka sesle duruyor). 120, 1023, 1037'de birer cümle atanmış sesin dışında. "Sesli" diye yazılmasın.
- **Sonraki yolculuğun 1. durağı:** 829 Box Number Twelve, 817 The Empty Chair, 991 Rome Under Rome. Haktan düşmeden açılıyor, ama yalnız başlangıç yolculuğunun 4 durağı bittikten sonra. Bu en az 3 hak demek, en erken 2. gün. Haftada mümkün, kesin değil.
- **Liste veriyle değişebilir:** `IsStarterPack`, `IsDailyUnlock` ve durak sırası veritabanı bayrakları. 11 ve 13 Ara'da değiştiler; bu metinlerin çoğunun `UpdatedAt` değeri 23 Ara 23:04. 31 Ara akşamı aynı sorgu yeniden çalıştırılmalı: `/private/tmp/claude-501/s/303410686282/scratchpad/ig/free.sql`, `audio.sql`. Kuyruk T000000000000000000000000 madde 13(d)'de 960'ın son cümlesi iki kez kayıtlı olabilir diye not var; sesi etkiliyorsa paylaşımdan önce dinlenmeli.

## 2. Yılbaşı gecesi verisi

1 Oca 14:00'a kadar çekilecek; gece henüz olmadı.
