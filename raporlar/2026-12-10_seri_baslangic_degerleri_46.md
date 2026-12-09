# Kuyruk 46.1 ve 46.2: seri kod doğrulaması ve başlangıç değerleri

**Ölçüm tarihi:** 9 Ara 2026 (veri 11 Kas 00:00 TR – 9 Ara). **Kapsam:** müşteri hesapları (`AccountKind` boş ya da `customer`; geliştirici, tester, promo hariç). Gün sınırı UTC+3 (`LocalDay.DefaultTzOffsetMinutes`, panel ile aynı).
**Uyarı:** `UserEvents` sunucuya ulaşmadan ~%20–25 olay kaybediyordu (kuyruk 48, düzeltme yayında değil). Olaya dayanan **mutlak sayılar düşüktür**, oranlar kullanılabilir. `LearningActivities` ve `UserProfiles` sunucuda yazıldığı için bu kayıptan etkilenmez.
n < 5 olanlar **hipotez** diye işaretli.

## Sonuç

1. **Quiz seriyi ilerletiyor.** Doğru cevap varsa (XP > 0) iki quiz ucu da seriyi işliyor (`QuizController.cs:473-475`, `ReadingQuizController.cs:465`). Satır 464 kaymış, güncel satırlar bunlar.
2. **Dondurma hakkı bedava değil, etkinlikle kazanılıyor** (3 yol, hepsi kodda): seri ilk kez 3'e çıkınca 1 hediye; haftalık XP 7 × günlük hedef XP'yi geçince 1; sürpriz sandıktan (%50 dondurma). **Tavan 2, Premium'da 5.**
3. **Kullanıcı hakkı neredeyse hiç görmüyor.** Kalıcı görünüm yalnız `WeeklySummaryPage`'de (🧊 ×N); ana sayfada ve profilde yok. Diğer görünüm: 3 kısa toast (hediye, harcandı, sandık). `/weekly-summary` 11 Kas'tan beri **1 müşteri**, 1 istek (n=1, hipotez).
4. **Seri başlangıçta:** 11 Kas'tan beri açılan 543 müşteri hesabının **%20,4'ü (111) en az 2 günlük seri yaptı**, %9,8'i (53) 3+ gün. En uzun seri 21. 14+ gün yalnız 2 kişi (hipotez).
5. **Quiz çözen 268 kişi** (kelime quizi 160, metin sonu quizi 217, ikisi 109). Ertesi gün dönüş **%34,0 (90/265)**; quiz çözmeyen ilk-aktif-gün grubunda **%12,7 (40/314)**. Gruplar rastgele değil (quiz çözen zaten ilgili), nedensellik denemez.

## 46.1 Kod doğrulaması

### Quiz seriyi ilerletiyor mu: evet
- `Controllers/Api/QuizController.cs:473-475`: `xpEarned > 0` ise `UpdateStreakWithActivityAsync`. Satır 456'da "hiç doğru yoksa XP de seri de yazılmaz" notu var.
- `Controllers/Api/ReadingQuizController.cs:465`: metin sonu quizi aynı çağrı.
- `Services/StreakGateway/StreakGateway.cs:75-83`: seri yalnız o gün XP > 0 öğrenme etkinliği varsa işler (`GamificationConstants.LearningActivityTypes`: quiz, kitap quizi, okuma, kelime).
- Uygulama tarafı: `lib/features/quiz/data/services/vocabulary_quiz_service.dart:147` (`/api/quiz/complete`), `quiz_service.dart:88` (`/api/reading-quiz/complete`).

### Dondurma hakkı nasıl kazanılır
| Yol | Kod | Kural |
|---|---|---|
| Gün 3 hediyesi | `StreakGateway.cs:133-141` | Seri **ilk kez** 3'e ulaşınca +1 (`LongestStreak < 3` tekrarı engeller). |
| Haftalık XP eşiği | `XPGateway.cs:195-210`, `GamificationConstants.cs:27` (`FreezeEarnGoalDays = 7`) | `WeeklyXP`, 7 × (günlük hedef dakika × 10 XP) eşiğini **geçtiği anda** +1. Pazartesi sıfırlanır. |
| Sürpriz sandık | `XPGateway.cs:254-300`, `GamificationConstants.cs:50-51` | Öğrenme etkinliğinde %8 zar, 7 gün bekleme. Stokta yer varsa %50 dondurma, yoksa XP. Günlük XP tavanı doluysa zar atılmaz. |

Harcanma: kullanıcı 1 gün boşluk bırakıp dönerse (`StreakGateway.cs:109-118`) ya da **gece bakım işi** gap = 2 günde kullanıcı dönmeden (`StreakGateway.cs:378-391`, 00:10 TR). Yani hak, kullanıcı geri gelmese de harcanıyor.

### Kaç tane birikir (tavan)
- Normal 2 (`GamificationConstants.cs:25`, `UserProfile.cs:51`), Premium 5 (`:26`, `:29-30`).
- Tavan yalnız eklemeyi keser; Premium bitince elde kalan geri alınmaz (`StreakGateway.cs:136-138` yorumu).
- Prod (müşteri, n=692): 0 hak 681, 1 hak 7, 2 hak 3, 3 hak 1 (Premium stoku). Yani **11 kişi (%1,6) şu an bir hakka sahip.**

### Kullanıcı nerede görüyor
- **Kalıcı:** yalnız haftalık özet ekranı, 🧊 ×N satırı (`lib/features/game/pages/weekly_summary_page.dart:212-216`). Sunucu `freezeCount` döner (`GamificationController.cs:369`). Ekrana tek giriş: 7. gün toast'ındaki "özeti gör" (`main.dart:1124-1135`) ve `app_navigator.dart:200` derin bağı.
- **Toast:** hediye (`main.dart:1108-1109`, "Hediye: seri dondurması…"), harcandı (`:1110-1111`), sandık (`:1149-1151`). Odak ekranı açıkken sessiz geçilir (`CelebrationGate`).
- **Dolaylı:** `home_page.dart:1606` `freezeCount == 0` ise "bu gece biten seri" paywall mantığı. Kullanıcıya hak gösterilmiyor.
- Profil ve ana sayfada sayaç yok. Ödeme ekranı metni "5 dondurma biriktir" (premium vaadi).
- Not: haftalık eşikten kazanılan hak **sessiz**: `FreezeEarned` yalnız `GamificationDTOs.cs:26` ve `XPGateway.cs:208`'de var, uygulamada hiçbir yerde okunmuyor; toast yok.

### Veriden gözlem (n büyük)
11 Kas sonrası açılan 543 müşteriden **91'inde** (%16,8) `LastFreezeUsedAt` dolu, yani hak en az bir kez harcanmış; tüm müşteriler 118/692. `LongestStreak = 1` olan 31 kişi var: bu kişiler hakkı sandıktan almış olmalı (172 müşteri sandık almış, `LastChestAt`) ve gece işi harcamış. Seri 3'e ulaşan 53 yeni müşteriden **9'unda** (%17) hâlâ hak duruyor. Kazanım/harcama günlüğü yok; kaynak ayrımı (sandık/hediye/eşik) tabloda ölçülemedi.

## 46.2 Başlangıç değerleri

### A. `LongestStreak` dağılımı
Evren: 11 Kas'tan beri açılan müşteri hesapları, n = 543 (iOS 342, Android 201). Platform = `LastSeenPlatform`, yoksa `SignupPlatform`.

| Kova | Hepsi | % | iOS | Android |
|---|---|---|---|---|
| 0 | 186 | 34,3 | 107 | 79 |
| 1 | 246 | 45,3 | 163 | 83 |
| 2 | 58 | 10,7 | 38 | 20 |
| 3–6 | 43 | 7,9 | 26 | 17 |
| 7–13 | 8 | 1,5 | 6 | 2 (hipotez) |
| 14+ | 2 (hipotez) | 0,4 | 2 (hipotez) | 0 |

- Hiç olay üretmemiş 39 hesap (misafir dokunuşu) 0 kovasında. Bunlar hariç (n=504): 156 / 238 / 58 / 42 / 8 / 2.
- Tüm müşteri hesapları (n=692, eski hesaplar dahil): 231 / 319 / 76 / 53 / 11 / 2.
- Bu, **en uzun** seri; 9 Ara raporundaki anlık seri (684'ün 648'i 0) ile aynı şey değil.

### B. 2+ gün seri yapan yeni kullanıcı payı (haftalık kayıt kohortu, pazartesi başlangıçlı, TR)
| Kayıt haftası | Yeni hesap | 2+ seri | Pay | 3+ seri | Not |
|---|---|---|---|---|---|
| 9 Kas (11 Kas'tan) | 42 | 10 | %23,8 | 4 (hipotez) | kısmi hafta |
| 16 Kas | 203 | 49 | %24,1 | 27 | |
| 23 Kas | 71 | 17 | %23,9 | 7 | |
| 30 Kas | 177 | 28 | %15,8 | 13 | son günler olgunlaşmadı |
| 7 Ara | 50 | 7 | %14,0 | 2 (hipotez) | olgunlaşmadı |
| **Toplam** | **543** | **111** | **%20,4** | 53 | |

- Platform: iOS 72/342 = %21,1; Android 39/201 = %19,4.
- Son iki hafta düşük görünmesi kısmen yapay: kişilere 2. günü görmek için zaman tanınmadı. Karşılaştırma için **ilk 3 kohort** (7 gün geçmiş) kullan: 76/316 = %24,1.
- Bu ölçü `LongestStreak ≥ 2`. 9 Ara raporundaki "~%5" anlık seri `CurrentStreak` kaynaklı ve zamanla düşüyor; kıyaslarken karıştırma.

### C. `/weekly-summary` görüntüleyen kişi sayısı
- **Kayıt yolu:** `RequestMetrics` tablosu (istek günlüğü: `Path`, `UserId`, `Timestamp`). `UserEvents`'te bu ekran için olay **yok** (`screen_view` yalnız `career_journey`). Ekran her açılışta ucu çağırıyor (`weekly_summary_page.dart:72-73`), yani istek = görüntüleme.
- **Örnekleme:** `RequestMetricsMiddleware` hata ve yavaş istekleri her zaman, diğerlerini günlük 50.000 satır bütçesine göre örnekliyor (`appsettings.json:156`). Günlük satır ~6–10 bin, yani oran fiilen ~%100; sayı eksik değil, ama kesin garanti de değil.
- **Sonuç (11 Kas – bugün, müşteri):** **1 kişi, 1 istek** (23 Kas, 200). **n=1, hipotez.** (Tüm dönemde ayrıca 11 istek, 2 geliştirici hesabı: 9 Eki'den beri.) Bu ekrana giden tek ürün yolu 7. gün toast'ı; 7+ seri yapan yeni müşteri 10 kişi ve toast yalnız bir kez gösteriliyor.

### D. Quiz çözenler ve ertesi gün dönüş
**Kaynak:** `LearningActivities`, tür 2 (`QuizCompletion`: `/api/quiz/complete`, kelime/günün quizi) ve tür 3 (`BookQuizCompleted`: metin sonu quizi, `/api/reading-quiz/complete`); sunucuda yazıldığı için olay kaybından etkilenmez. **Günün quizi ile alıştırma ayrılamadı**: ikisi de aynı uca ve aynı türe düşüyor, tabloda ayıran alan yok. Çapraz kontrol: `UserEvents.quiz_completed` yalnız metin sonu quizi, 181 kişi (kayıp nedeniyle düşük, 217 ile uyumlu).

**Dönüş tanımı (panel, `AdminAnalyticsController` retention uçları → `RetentionCalculator.cs`):** gün N'de **herhangi bir olay** (`UserEvents` + `PaywallAnalyticsEvents` + `ReadingActivityDaily`), TR günü (UTC+3). Paydada yalnız N gün geçmiş kişiler (`RateFor`: bugün − gün ≥ N). Panel kayıt gününden sayar; burada **ilk quiz gününden** sayıldı (D+1).

| Grup | Kişi (n) | Uygun | Ertesi gün dönen | Oran |
|---|---|---|---|---|
| Quiz çözen (herhangi) | 268 | 265 | 90 | **%34,0** |
| – kelime quizi (tür 2) | 160 | 158 | 64 | %40,5 |
| – metin sonu quizi (tür 3) | 217 | 215 | 80 | %37,2 |
| Quiz çözmeyen, ilk aktif gün 11 Kas sonrası | 319 | 314 | 40 | %12,7 |

- Daha katı payda (D+1 bugünden önce): quiz çözen 87/255 = %34,1.
- Gruplar üst üste biner (109 kişi ikisini de çözdü). Çözen/çözmeyen karşılaştırması **seçilimli**: çözen zaten daha çok etkileşen kişi.

## Ölçülemeyenler
- Günün quizi ile serbest alıştırma ayrımı (aynı uç, aynı tür).
- Dondurma kazanım kaynağı (hediye / eşik / sandık) ve her harcamanın günlüğü: kayıt yok, yalnız `FreezeCount` ve son harcama zamanı var.
- Haftalık özet görüntüleme: 1 kişi, bu yüzden oran ve eğilim hesaplanamaz.

<details>
<summary>Ek: ana SQL (salt okuma)</summary>

```sql
-- Müşteri hesapları
with c as (
  select u."Id" uid, p."CreatedAt" created, p."LongestStreak" ls, p."FreezeCount" fc,
         coalesce(u."LastSeenPlatform", u."SignupPlatform", 'bilinmiyor') plat,
         exists(select 1 from "UserEvents" e where e."UserId"=u."Id") has_ev
  from "Users" u join "UserProfiles" p on p."UserId"=u."Id"
  where u."AccountKind" is null or u."AccountKind"='customer')

-- A. LongestStreak dağılımı (+ platform için plat'a göre grupla)
select case when ls=0 then '0' when ls=1 then '1' when ls=2 then '2' when ls<=6 then '3-6'
            when ls<=13 then '7-13' else '14+' end b, count(*)
from c where created >= '2026-11-11' group by 1;

-- B. Haftalık kayıt kohortu, 2+ seri
select date_trunc('week', created + interval '3 hours')::date wk, count(*) n,
       count(*) filter (where ls>=2) n2, count(*) filter (where ls>=3) n3
from c where created >= '2026-11-11' group by 1 order by 1;

-- C. /weekly-summary
select m."Path", m."StatusCode", count(*) req, count(distinct m."UserId") ppl
from "RequestMetrics" m left join "Users" u on u."Id"=m."UserId"
where m."Path" ilike '%weekly-summary%' and m."Timestamp" >= '2026-11-10 21:00+00'
  and (u."AccountKind" is null or u."AccountKind"='customer')
group by 1,2;

-- D. Quiz çözenler ve ertesi gün dönüş (RetentionCalculator tanımı)
with cust as (select u."Id" uid from "Users" u where u."AccountKind" is null or u."AccountKind"='customer'),
act_days as (
  select "UserId" uid, (("OccurredAt" at time zone 'UTC') + interval '180 minutes')::date d from "UserEvents"
  union select "UserId", (("CreatedAt" at time zone 'UTC') + interval '180 minutes')::date
        from "PaywallAnalyticsEvents" where "UserId" is not null
  union select "UserId", "LocalDate" from "ReadingActivityDaily"),
q as (
  select p."UserId" uid, la."Type" t, ((la."CompletedAt" at time zone 'UTC') + interval '180 minutes')::date d
  from "LearningActivities" la join "UserProfiles" p on p."Id"=la."UserProfileId"
  where la."Type" in (2,3) and la."CompletedAt" >= '2026-11-10 21:00:00+00'),
qc as (select q.* from q join cust using(uid)),
today as (select (now() at time zone 'UTC' + interval '180 minutes')::date td),
grp as (select uid, 'quiz_any' g, min(d) d0 from qc group by uid
        union all select uid,'quiz_vocab', min(d) from qc where t=2 group by uid
        union all select uid,'quiz_reading', min(d) from qc where t=3 group by uid
        union all select a.uid,'quiz_yok', min(a.d) from act_days a join cust c using(uid)
                  where a.d >= '2026-11-11' and a.uid not in (select uid from qc) group by a.uid)
select g, count(*) n_all,
  count(*) filter (where td-d0>=1) n_elig,
  count(*) filter (where td-d0>=1 and exists(select 1 from act_days a where a.uid=grp.uid and a.d=grp.d0+1)) ret
from grp, today group by g;

-- Dondurma stoku (müşteri)
select p."FreezeCount", count(*), count(*) filter (where p."LastFreezeUsedAt" is not null) used_ever,
       count(*) filter (where p."LastChestAt" is not null) chest_ever
from "UserProfiles" p join "Users" u on u."Id"=p."UserId"
where u."AccountKind" is null or u."AccountKind"='customer' group by 1 order by 1;
```
</details>
