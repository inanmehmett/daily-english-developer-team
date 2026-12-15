# 16 Ara 2026 · salt okuma, canlı veritabanı

Yalnız okuma sorgusu çalıştırıldı. Hiçbir şey yazılmadı. Saatler Türkiye saati (UTC+3). Sorgularda `+ interval '3 hours'` var.
Olaylar `UserEvents` tablosunda. Seri ve rozet olayları `EventType='user_action'` içinde, adı `PayloadJson.action` alanında.

---

## 1. N2: Mehmet'in hesabında seri kutlaması

**Hesaplar.** Tek bir "sahip" hesabı yok. `AccountKind='developer'` altında Mehmet'in iki gerçek hesabı var:
- `9f6c…` mehmetinan80@windowslive.com (sürüm 50 ve 52 karışık)
- `0c54…` mehmetinan.g@gmail.com (görünen ad "Misafir", sürüm 52)

Hangisinin "asıl" hesap olduğunu bilmiyorum. İkisini de verdim. Başka "Mehmet" adlı 50 kadar eski misafir hesabı var, son 14 günde hiçbiri olay üretmemiş.

**Önemli bulgu: olay gerçek kullanımda çıkıyor.** `streak_celebration_shown` tüm zamanlarda 56 kez yazılmış.

| Hesap türü | Sürüm | Platform | shown | closed | Farklı kişi (shown) | İlk | Son |
|---|---|---|---|---|---|---|---|
| customer | 1.0.5+52 | iOS | 15 | 14 | 13 | 13 Ara 20:52 | 16 Ara 01:15 |
| customer | 1.0.5+52 | Android | 11 | 7 | 11 | 13 Ara 00:59 | 15 Ara 22:22 |
| developer (Mehmet) | 1.0.4+50 | iOS | 3 | 3 | 1 | 16 Ara 01:43 | 16 Ara 01:44 |
| tester | 1.0.4+50 | iOS | 1 | 1 | 1 | 12 Ara 12:37 | 12 Ara 12:37 |

- Gerçek müşterilerde yalnız sürüm 52'de çıkıyor: 26 gösterim, 24 farklı müşteri. Sürüm 50'de müşteride hiç yok.
- Günlük gösterim (tüm hesaplar): 12 Ara 1, 13 Ara 8, 14 Ara 10, 15 Ara 5, 16 Ara 6.
- Mehmet'in 16 Ara 01:43–01:44 gösterimleri (gün 1, 4, 7) sürüm 50'de ve arka arkaya 1 dakikada. Bu test menüsünden olmalı. Gerçek okumadan gelmiyor.
- Sürüm 52'de, `0c54…` hesabında hiç `streak_celebration_shown` yok.

**`0c54…` (sürüm 52) son 14 gün, yan yana:**

| Gün (TR) | Okuma / XP | Seri olayı | Kutlama gösterildi | Kutlama kapandı | Rozet |
|---|---|---|---|---|---|
| 13 Ara | 10:57 oturum, 7 sn, 0 XP (sürüm 50) | yok | yok | yok | "Kelime Filizi" (`vocab-10`) 22:18 |
| 14 Ara | 02:46 oturum 239 sn, 39 XP. 16:37–16:49 beş metin, toplam 16+19+40+16 XP | yok | yok | yok | yok |
| 15 Ara | 01:59 yalnız 17 sn ses, 0 XP | yok | yok | yok | yok |
| 16 Ara | 00:47 oturum 120 sn, 20 XP. 00:49 `reading_completed` (metin 1278) | `streak_milestone` streak_count=3 00:49:15 | **yok** | **yok** | yok |

- 16 Ara 00:49'da seri 3'e çıkmış (profil: `CurrentStreak=3`, `LastActivityDate` 16 Ara 00:49), milestone olayı yazılmış, kutlama yok.
- 13 Ara'daki rozet için `badge_shared` ya da başka rozet olayı yok. Rozet kaydı yalnız `UserBadges` tablosunda.

**`9f6c…` (windowslive) son 14 gün:**

| Gün (TR) | Okuma / XP | Seri olayı | Kutlama |
|---|---|---|---|
| 13 Ara | 00:52 oturum 138 sn, 23 XP (sürüm 50). 20:04 sürüm 52'ye geçiş, oturumlar 0–1 sn, 0 XP | yok | yok |
| 16 Ara | 01:39 oturum 100 sn, 16 XP. 01:41 `reading_completed` (sürüm 50) | yok | 01:43 shown (gün 1, "milestone"), 01:43 closed (43 sn), 01:43 shown (gün 4, "regular"), 01:44 closed 16 sn, 01:44 shown (gün 7, "milestone"), 01:44 closed 9 sn |

- Bu hesapta rozet kaydı yok (son 14 gün). Profil serisi 2, en uzun 11.

**Yorum (tahmin):** Gerçek müşterilerde sürüm 52 kutlamayı gösteriyor. Mehmet'in sürüm 52 hesabında seri 3'e çıkmış ama göstermemiş. Fark, tetiklemede olabilir. Ama bu veriden kök sebebi söyleyemem. Seri geçmişini günlük tutan bir tablo yok (yalnız `CurrentStreak`, `LongestStreak`). Günlük seri değerleri olay ve oturum kayıtlarından çıkarıldı.

**Not:** `ReadingProgresses.HasUsedAudio` ve `CompletionPercentage` her satırda boş/0. Bu alanlar doldurulmuyor.

<details><summary>SQL</summary>

```sql
-- hesapları bul
select u."Id", u."Email", u."AccountKind", p."DisplayName", p."CurrentStreak", p."LastActivityDate"
from "Users" u join "UserProfiles" p on p."UserId"=u."Id"
where u."AccountKind" in ('developer','promo') and (u."Email" ilike '%mehmet%' or u."Email" ilike '%inan%' or p."DisplayName" ilike '%mehmet%');

-- kutlama olayı, tüm kullanıcılar, sürüme göre
select u."AccountKind", e."AppVersion", e."DevicePlatform", e."PayloadJson"::json->>'action' act,
  count(*), count(distinct e."UserId"), min(e."OccurredAt"+interval '3 hours'), max(e."OccurredAt"+interval '3 hours')
from "UserEvents" e join "Users" u on u."Id"=e."UserId"
where e."EventType"='user_action' and e."PayloadJson" like '%streak_celebration%' group by 1,2,3,4 order by 1,2,4;

-- Mehmet hesapları, son 14 gün
select to_char("OccurredAt"+interval '3 hours','MM-DD HH24:MI:SS'), left("UserId",4), "AppVersion", "EventType", left("PayloadJson",130)
from "UserEvents" where "UserId" in ('9f6c94bb-4f87-426f-a58d-e20232e63c97','0c54fc14-c675-4e37-8401-f6620a9e3c11')
 and "OccurredAt">now()-interval '14 days'
 and ("EventType" in ('milestone','reading_completed','quiz_completed','app_open')
   or "PayloadJson" ilike '%streak%' or "PayloadJson" ilike '%badge%' or "PayloadJson" ilike '%celebration%')
order by "OccurredAt";

select left(p."UserId",4), s."StartedAt"+interval '3 hours', s."DurationSeconds", s."XPEarned", s."AudioSeconds"
from "ReadingSessions" s join "UserProfiles" p on p."Id"=s."UserProfileId"
where p."UserId" in ('9f6c94bb-…','0c54fc14-…') and s."StartedAt">now()-interval '14 days' order by s."StartedAt";

select left(p."UserId",4), bd."CriteriaKey", bd."Name", b."EarnedAt"+interval '3 hours'
from "UserBadges" b join "Badges" bd on bd."Id"=b."BadgeId" join "UserProfiles" p on p."Id"=b."UserProfileId"
where p."UserId" in ('9f6c94bb-…','0c54fc14-…') and b."EarnedAt">now()-interval '14 days';
```
</details>

---

## 2. Etkin metinlerin `contentLength` dağılımı

`contentLength` sunucuda hesaplanıyor: `OriginalText.Length` (`ReadingTextsController.cs:1664`). Aynısını `length("OriginalText")` ile aldım.
Etkin metin 301. Bunların 265'inin düz metni var. 36'sında `OriginalText` boş: bunlar bölümlü kitaplar (Secret Garden, Oz, Little Women gibi). Bu 36 dağılıma girmedi.

| Ölçü | Karakter |
|---|---|
| Metin sayısı | 265 |
| En küçük | 527 |
| p10 | 1.229 |
| p25 | 1.917 |
| Ortanca | 2.655 |
| p75 | 3.764 |
| p90 | 5.509 |
| En büyük | 15.381 |

| Eşik | Metin | Pay |
|---|---|---|
| ≤ 2000 karakter | 72 | %27,2 |
| ≤ 4000 karakter | 206 | %77,7 |
| ≤ 6000 karakter | 248 | %93,6 |

**Formül** `(page+1) × 2000 / contentLength`:
- Sayfa indeksi 0'da zaten %100 ve üstü gösteren: contentLength ≤ 2000 → **72 / 265 = %27,2**.
- Sayfa indeksi 1'de %100 ve üstü: contentLength ≤ 4000 → **206 / 265 = %77,7**.
- Yani N1'deki "ilerleme çubuğu erken doluyor" yargısını gerçek uzunluk doğruluyor. Her dört etkin metinden biri ilk sayfada, dörtte üçünden fazlası ikinci sayfada tamam gösteriyor.
- Bu, formülü ben koddan okumadım. Formülü görevdeki hâliyle aldım. İstemci kodunda 2000 sabitini doğrulamadım.
- Bölümlü 36 kitap bu hesaba girmiyor. Onların ilerlemesi bölüm bazında olabilir, bilmiyorum.

| Metin | Id | Seviye | contentLength | Kelime | İlk sayfada %100? | 2. sayfada %100? |
|---|---|---|---|---|---|---|
| Two Cups | 916 | 1 | 1.094 | 217 | evet (%183) | evet |
| Baba Yaga | 1045 | 2 | 2.338 | 446 | hayır (%86) | evet (%171) |
| Who Ate My Biscuits? | 1278 | 1 | 1.007 | 190 | evet | evet |
| The Cat Knows the Time | 1070 | 2 | 1.527 | 291 | evet | evet |
| Why Italians Love Talking | 148 | 3 | 2.282 | 388 | hayır (%88) | evet |

<details><summary>SQL</summary>

```sql
select count(*) n, min(l) mn,
  percentile_cont(0.1) within group (order by l) p10, percentile_cont(0.25) within group (order by l) p25,
  percentile_cont(0.5) within group (order by l) med, percentile_cont(0.75) within group (order by l) p75,
  percentile_cont(0.9) within group (order by l) p90, max(l) mx,
  count(*) filter (where l<=2000) le2000, count(*) filter (where l<=4000) le4000, count(*) filter (where l<=6000) le6000
from (select length("OriginalText") l from "ReadingTexts" where "IsActive" and "OriginalText" is not null) t;

select "Id","Title","TextLevel",length("OriginalText") len,"WordCount","IsActive"
from "ReadingTexts" where "Title" ilike '%two cups%' or "Title" ilike '%baba yaga%' or "Id" in (1045,929,148,1070,1278);

select count(*) total, count(*) filter (where "IsActive") active, count(*) filter (where "IsActive" and "OriginalText" is null) active_null from "ReadingTexts";
```
</details>

---

## 3. Denemesi 20 Ara – 10 Oca arasında bitecek okur

Deneme kaydı: `Subscriptions.Status='Trial'`, bitiş `EndDate`. Gerçek müşteri, bedava hibe (`IsFreeGrant`) hariç.

**Şu an veride olan: 5 okur.** (Aralıkta bitişleri 20 Ara 20:46 – 22 Ara 15:50, TR.)

| Platform | Okur | Hâlâ otomatik yenilemede (AutoRenew=true) |
|---|---|---|
| iOS | 3 | 3 |
| Android | 2 | 2 |
| Toplam | 5 | 5 |

| Hafta (pazartesi başlangıçlı) | Okur | Bitiş zamanları (TR) |
|---|---|---|
| 14 Ara haftası (20 Ara dahil) | 2 | 20 Ara 20:46 ve 23:06 (ikisi Android) |
| 21 Ara haftası | 3 | 21 Ara 08:07, 21 Ara 22:19 ve 22 Ara 15:50 (hepsi iOS) |
| 28 Ara haftası | 0 | |
| 4 Oca haftası (10 Oca'ya kadar) | 0 | |

- Aralık dışında kalan iki deneme: 17 Ara 16:23 (iOS) ve 19 Ara 16:21 (iOS).
- İki `promo` hibe denemesi (bitişleri 2027 Şubat ve Ekim) sayıma girmedi.
- "İptal edilmemiş" bilgisi: beşinde de `AutoRenew=true`, `SubscriptionHistories` içinde bu beş abonelik için `AutoRenewDisabled` kaydı yok. Ama bu alan mağaza bildirimi gelince güncelleniyor. Mağazada iptal edip bildirimi henüz gelmemiş biri de olabilir.
- Not: 7 günlük deneme olduğu için bu beşi hepsi 13–15 Ara'da başlamış.

**Tahmin (kesin değil):** 16 Ara – 3 Oca arasında başlayacak yeni denemeler de aralığa düşecek. Son 14 günde 20 deneme başladı (son 7 günde 8), yani günde yaklaşık 1,1–1,4. Aynı hızda gidilirse aralıkta bitecek toplam okur yaklaşık 25–30 olur (5 var + 20–25 beklenen). Bu bir tahmin. Kampanya ya da sürüm yayını hızı değiştirir.

<details><summary>SQL</summary>

```sql
select s."Id", u."AccountKind", s."Platform", s."PlanType", s."AutoRenew", s."IsFreeGrant", s."Environment",
  s."StartDate"+interval '3 hours', s."EndDate"+interval '3 hours', date_trunc('week', s."EndDate"+interval '3 hours')::date
from "Subscriptions" s join "Users" u on u."Id"=s."UserId" where s."Status"='Trial' order by s."EndDate";

select "SubscriptionId","Action","Status","CreatedAt"+interval '3 hours'
from "SubscriptionHistories" where "SubscriptionId" in (59,61,62,63,64,66,67) order by 1,"CreatedAt";

select count(*) total14, count(*) filter (where h."CreatedAt">now()-interval '7 days') son7
from "SubscriptionHistories" h join "Subscriptions" s on s."Id"=h."SubscriptionId" join "Users" u on u."Id"=s."UserId"
where h."Action"='TrialStarted' and u."AccountKind"='customer' and s."IsFreeGrant"=false
  and coalesce(s."Environment",'Production')='Production' and h."CreatedAt">now()-interval '14 days';
```
</details>

---

## 4. T00000000000 / B listesi

### K1a: yarım kalan metinler, yolculuk dışı payı (son 30 gün)

Tanım: gerçek müşteri, son 30 günde etkinliği olan, `IsCompleted=false` ilerleme satırı. "Yolculuk" = `JourneyStops` içinde yer alan 44 metin.

| Kesit | Yarım satır | Yolculuk dışı | Yolculuk dışı payı | Farklı okur | Dışında yarım bırakan okur |
|---|---|---|---|---|---|
| Hepsi | 255 | 158 | **%62,0** | 187 | 123 |
| Yalnız ilk sayfada bırakan (sayfa ≤1) | 187 | 115 | %61,5 | 143 | 88 |
| 2. sayfa ve ötesi | 68 | 43 | %63,2 | 61 | 39 |

- **Sonuç: %62, eşik %25'in çok üstünde. "%25'in altındaysa kartı yapma" koşulu oluşmadı. C4 kartı yapılır.**
- Her kesitte pay aynı (%61–63), yani sonuç tanım seçimine bağlı değil.
- Sınırlama: ilerleme yüzdesi alanı (`CompletionPercentage`) boş, sayfa bazlı tanım kullandım. Bölümlü kitaplar (metni boş olanlar) 9 satır, sayıma dahil.

### K1b: ödeme yapanların ödemeden önceki son 3 olayı

Ödeme yapan = gerçek müşteri, `Purchased` ya da `Renewed` kaydı olan, hibe olmayan, mağazada canlı (Production) abonelik. **18 kişi.** Ödeme anı = ilk `Purchased`/`Renewed` kaydının zamanı (mağaza bildirimi geç gelmiş olabilir, birkaç dakika kayabilir).
Gürültü olayları (kelime tıklaması, cümle dinleme, ipucu, `app_open`, vb.) çıkarıldı. Her satırda son 3 olay, en yenisi solda.

| Kişi | Ödeme (TR) | Son 3 olay (yeni → eski) | Sınıf |
|---|---|---|---|
| 3718 | 03 Kas 14:41 | shelf_item_opened < reading_started < next_reading_shown | kitaplık |
| c8c0 | 09 Kas 14:05 | chapter_advanced < finish_cta_tapped < finish_scene_shown (3 gün önce) | bitiş sahnesi |
| ac9f | 13 Kas 13:42 | conversion < shelf_item_opened < onboarding_completed | onboarding |
| 5027 | 23 Kas 16:02 | reading_started < reading_started < free_text_unlocked | kilitli kitap (bedava açma) |
| 2b8f | 27 Kas 17:14 | store_review_requested < next_reading_shown < day_7_return (3 gün önce) | belirsiz |
| a342 | 29 Kas 11:12 | reading_started < shelf_item_opened < shelf_item_opened (4 gün önce) | kitaplık |
| 7861 | 01 Ara 12:26 | journey_stop_completed < finish_scene_shown < reading_started (3 gün önce) | yolculuk |
| 0dc6 | 06 Ara 00:13 | journey_card_shown < offer_shown < journey_assigned | onboarding |
| 736f | 06 Ara 01:06 | limit_reached < reading_started < shelf_item_opened | sınır |
| 24b2 | 06 Ara 19:50 | offer_shown < journey_card_shown < journey_assigned | onboarding |
| c30f | 06 Ara 23:01 | reading_completed < reading_started < journey_stop_started (6 gün önce) | yolculuk |
| 8f8f | 07 Ara 15:24 | journey_card_shown < offer_shown < onboarding_completed | onboarding |
| cb92 | 08 Ara 18:51 | limit_reached < conversion < shelf_item_opened | sınır |
| 0288 | 10 Ara 02:58 | day_3_return < day_1_return < purchase_downsell_shown (7 Ara'dan) | belirsiz |
| 45be | 10 Ara 03:26 | reading_started < shelf_item_opened < reading_completed (4 gün önce) | kitaplık |
| 6926 | 11 Ara 00:29 | limit_reached < reading_started < next_reading_tapped | sınır |
| 9fbe | 16 Ara 00:37 | journey_card_shown < offer_shown < journey_assigned | onboarding |
| b042 | 16 Ara 00:54 | journey_card_shown < offer_shown < journey_assigned | onboarding |

Özet (benim sınıflamam, el ile):

| Sınıf | Kişi |
|---|---|
| Onboarding hemen ardından (yolculuk kartı + teklif) | 6 |
| Sınır (`limit_reached`) | 3 |
| Kitaplık / kilitli kitap yolu | 5 |
| Yolculuk durağı bitişi | 2 |
| Bitiş sahnesi | 1 |
| Belirsiz | 2 |
| Seri | **0** |

- Seri ile ilgili olay ödemeden önce hiçbirinde yok. (Seri kutlaması zaten yeni.)
- Önce yazılan olaylar `shelf_item_opened`'ı "kilitli kitap" ile ayırt etmiyor. Kilitli mi açık mı, olay yükünde yok. Bu yüzden kitaplık sınıfını "kilitli" diye sayamadım.
- Örnek küçük (18). Son iki haftada 5 ödeme onboarding ekranında oldu.

### K4 (plan listesinde yok ama B'de duruyordu): `avatar_item_earned`

Görev listesinde K4 yoktu ama kuyrukta B'de var. Kısa bakış:
- `avatar_item_earned`: tüm zamanlarda 4 olay (son 45 günde 4).
- 3. durağa geçiş oranı için 52 öncesi taban hesaplamadım (görev kapsamında değildi).

### K5: `abandon_reason_shown` / `abandon_reason_answered`

Uygulama sürümü 51 hiç görünmüyor. Olaylar 50 ve 52'de var. İlk olay 11 Ara 13:04.

| Sürüm | shown | answered | Cevap dağılımı |
|---|---|---|---|
| 1.0.4+50 (iOS) | 3 | 1 | dismissed 1 |
| 1.0.5+52 (iOS+Android) | 12 | 3 | dismissed 2, bored 1 |
| Toplam | 15 | 4 | dismissed 3 (%75), bored 1 (%25) |

- Cevaplama oranı: 4 / 15 = %27. Çoğu cevap "kapattı". Gerçek sebep (bored vb.) tek bir kişi.
- Gösterilen metinler: 960 (3), 962 (2), 1070 (2), 1275 (2), 1023, 124, 1032, 1046, 916 (birer).
- **Örnek çok küçük: sebep dağılımı hakkında karar vermeye yetmez.** 52 yayını 13 Ara'da olduğundan 4 günlük veri.

### K6: Mehmet'in hesabı

Bu madde görev listesinde (K1a, K1b, K5, K7, K8) yoktu. Cevabı bölüm 1'de.

### K7: son 14 günde ses açılan okuma oturumu oranı

Gerçek müşteri, `ReadingSessions`, `AudioSeconds>0` = ses açılmış.

| Tanım | Oturum | Sesli | Oran | Okur | Sesli okur |
|---|---|---|---|---|---|
| Tüm oturumlar | 1.908 | 587 | **%30,8** | 295 | 211 (%71,5) |
| En az 10 sn süren oturumlar | 1.050 | 573 | **%54,6** | 232 | 209 (%90,1) |

- İki oran farklı çünkü 858 oturum 10 sn'den kısa (çoğu 0–1 sn, uygulama açılışında oluşan boş oturumlar). Gerçek okumaya yakın olan %54,6.
- Olay tabanlı kontrol: son 14 günde `reading_started` olan 260 okurdan 185'i (%71) `sentence_listened` ya da `audio_listened` olayı üretmiş.
- `ReadingProgresses.HasUsedAudio` hepsinde false, doldurulmuyor, kullanılamadı.

### K8: metin başına başlatan, bitiren, bitirme oranı, süre

Tanım: gerçek müşteri, `ReadingProgresses`. Başlatan = o dönemde ilerleme satırı açılan kişi. Bitiren = `IsCompleted`. Süre = `ReadingActivityDaily` toplamı, yalnız bitirenlerin ortancası. Bırakma sayfası = bitirmeyenlerin `CurrentPage` değeri. Seviye içinde kelime sayısına göre üç dilim (`ntile(3)`). Seviye 4–6'da metin yok/az olduğu için dilimlenmedi.

**30 gün:** dilim başına ≥30 başlatan koşulu 6 dilimde sağlanıyor (Seviye 1: 3 dilim, Seviye 2: 2 dilim, Seviye 3: 1 dilim). Kalan 3 dilimde sağlanmadığı için 60 güne genişletildi:

| Seviye | Dilim | Metin | Kelime aralığı | Başlatan | Bitiren | Bitirme | Ortanca süre (bitirenler) | Bırakma s.1 | s.2 | s.3+ |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | kısa | 7 | 89–192 | 259 | 229 | %88,4 | 245 sn | 26 | 3 | 1 |
| 1 | orta | 7 | 217–240 | 236 | 192 | %81,4 | 333 sn | 29 | 10 | 5 |
| 1 | uzun | 7 | 254–432 | 162 | 117 | %72,2 | 428 sn | 29 | 11 | 5 |
| 2 | kısa | 9 | 121–279 | 275 | 221 | %80,4 | 288 sn | 40 | 11 | 3 |
| 2 | orta | 9 | 280–446 | 132 | 100 | %75,8 | 428 sn | 28 | 3 | 1 |
| 2 | uzun | 9 | 446–1.589 | 29 | 17 | %58,6 | 593 sn | 9 | 1 | 2 |
| 3 | kısa | 9 | 177–366 | 256 | 173 | %67,6 | 361 sn | 58 | 17 | 8 |
| 3 | orta | 8 | 388–445 | 30 | 22 | %73,3 | 409 sn | 6 | 2 | 0 |
| 3 | uzun | 8 | 454–11.702 | 20 | 11 | %55,0 | 407 sn | 3 | 3 | 3 |

(60 gün. Seviye 2 uzun 29 ve Seviye 3 uzun 20 başlatanla 30'un altında kaldı. 60 günde de koşul sağlanmadı: bu iki dilim için sonuç güvenilir değil.)

Okumak için:
- Kelime sayısı arttıkça bitirme oranı düşüyor: Seviye 1'de %88 → %72, Seviye 2'de %80 → %76 → %59.
- Bırakanların çoğu 1. sayfada bırakıyor (ör. S1 kısa 26 / 30). Yani sorun ilk sayfa.
- Seviye 3 kısa dilimde 256 başlatanın 103'ü tek metinde (Why Penguins Can't Fly), dilim ortalaması o metinden etkileniyor.
- Seviye 4, 5, 6: toplam 8 başlatan, yorumlanamaz.

**Metin başına (60 gün, en az 15 başlatan, 18 metin):**

| Id | Başlık | Sev. | Kelime | Başlatan | Bitiren | Oran | Ort. süre | Bırakma s.1 / s.2 / s.3+ |
|---|---|---|---|---|---|---|---|---|
| 118 | Sunday Lunch with Grandma | 1 | 89 | 21 | 19 | %90 | 148 sn | 2 / 0 / 0 |
| 116 | Breakfast in New York | 1 | 104 | 37 | 32 | %86 | 193 sn | 5 / 0 / 0 |
| 124 | First Ramadan in London | 1 | 137 | 121 | 109 | %90 | 284 sn | 12 / 0 / 0 |
| 1276 | One More Story | 1 | 175 | 25 | 22 | %88 | 247 sn | 2 / 1 / 0 |
| 1275 | Show Me Your Dinner | 1 | 176 | 39 | 31 | %79 | 280 sn | 5 / 2 / 1 |
| 916 | Two Cups | 1 | 217 | 210 | 169 | %80 | 324 sn | 27 / 10 / 4 |
| 1083 | Thirty-One Mornings | 1 | 254 | 122 | 88 | %72 | 395 sn | 21 / 10 / 3 |
| 1085 | The Bench | 1 | 290 | 26 | 19 | %73 | 473 sn | 6 / 1 / 0 |
| 127 | Ali's First Snow | 2 | 121 | 37 | 36 | %97 | 163 sn | 1 / 0 / 0 |
| 1037 | The Tower Paris Wanted Gone | 2 | 156 | 78 | 63 | %81 | 258 sn | 12 / 3 / 0 |
| 1023 | Rabbit Island | 2 | 278 | 143 | 108 | %76 | 420 sn | 24 / 8 / 3 |
| 1070 | The Cat Knows the Time | 2 | 291 | 72 | 51 | %71 | 331 sn | 19 / 2 / 0 |
| 1045 | Baba Yaga | 2 | 446 | 39 | 33 | %85 | 521 sn | 4 / 1 / 1 |
| 1032 | Say No to the Tea in Egypt | 3 | 177 | 44 | 33 | %75 | 221 sn | 7 / 4 / 0 |
| 1024 | The Village That Whistles | 3 | 278 | 54 | 39 | %72 | 389 sn | 11 / 1 / 3 |
| 120 | Why Penguins Can't Fly | 3 | 307 | 103 | 70 | %68 | 420 sn | 22 / 7 / 4 |
| 960 | The Good Plates | 3 | 364 | 25 | 12 | %48 | 492 sn | 9 / 3 / 1 |
| 1019 | The Note That Opened Berlin | 3 | 422 | 16 | 13 | %81 | 572 sn | 2 / 1 / 0 |

- Diğer metinler 15 başlatanın altında, tablo dışı. Tüm 265 metin için satır satır liste istenirse aynı sorgu `having` olmadan çalışır.
- Süre "ortanca bitirenin toplam okuma süresi". `ReadingActivityDaily` gün başına süreyi tutuyor, aynı metni birden çok gün okuyanın süresi toplanıyor.
- Dikkat: `WordCount` alanı çoğu metinde dolu ama bazılarında yok. Boş olanlar dilimlere girmedi. (Bunların sayısını ayrıca çıkarmadım.)

**Bulunamayan veriler:**
- K4 için 52 öncesi taban (2. durağı bitirip 3. durağa geçenler) hesaplanmadı: görev listesinde yoktu.
- K1b için "kilitli kitap" ile "açık kitap" ayrımı olay yükünde yok.
- Seri geçmişi günlük bir tabloda tutulmuyor.

<details><summary>SQL</summary>

```sql
-- K1a
with j as (select distinct "ReadingTextId" id from "JourneyStops"),
r as (select rp.*, (j.id is not null) in_journey from "ReadingProgresses" rp
  join "Users" u on u."Id"=rp."UserId" and u."AccountKind"='customer'
  left join j on j.id=rp."ReadingTextId"
  where coalesce(rp."LastActivityAt", rp."UpdatedAt", rp."StartedAt")>now()-interval '30 days' and not rp."IsCompleted")
select count(*) n, count(*) filter (where not in_journey) disi,
  round(100.0*count(*) filter (where not in_journey)/count(*),1) pct,
  count(distinct "UserId") users, count(distinct "UserId") filter (where not in_journey) users_disi from r;
-- sayfa kesiti: case when "CurrentPage"<=1 then 'sayfa1' else 'sayfa2+' end ile group by

-- K1b (ödeme anı)
with pay as (select s."UserId", min(h."CreatedAt") t
  from "SubscriptionHistories" h join "Subscriptions" s on s."Id"=h."SubscriptionId"
  join "Users" u on u."Id"=s."UserId"
  where u."AccountKind"='customer' and h."Action" in ('Purchased','Renewed') and s."IsFreeGrant"=false
    and coalesce(s."Environment",'Production')='Production' and s."PaymentVoidedAt" is null group by 1)
-- sonra UserEvents'ten, gürültü olayları dışarıda, ödemeden önceki son 3 satır:
-- row_number() over (partition by UserId order by OccurredAt desc) <= 3

-- K5
select "EventType","AppVersion","DevicePlatform", left("PayloadJson",160), count(*)
from "UserEvents" where "EventType" in ('abandon_reason_shown','abandon_reason_answered') group by 1,2,3,4;

-- K7
select count(*) n, count(*) filter (where s."AudioSeconds">0) ses, count(distinct p."UserId") u,
  count(distinct p."UserId") filter (where s."AudioSeconds">0) u_ses
from "ReadingSessions" s join "UserProfiles" p on p."Id"=s."UserProfileId"
join "Users" us on us."Id"=p."UserId" and us."AccountKind"='customer'
where s."StartedAt">now()-interval '14 days' [and s."DurationSeconds">=10];

-- K8 (60 gün)
with dur as (select "UserId","ReadingTextId", sum("DurationMs")/1000.0 sec from "ReadingActivityDaily" group by 1,2),
w as (select rp.*, d.sec from "ReadingProgresses" rp
  join "Users" u on u."Id"=rp."UserId" and u."AccountKind"='customer'
  left join dur d on d."UserId"=rp."UserId" and d."ReadingTextId"=rp."ReadingTextId"
  where rp."StartedAt">now()-interval '60 days'),
t as (select rt."Id", rt."TextLevel" lvl, rt."WordCount" wc from "ReadingTexts" rt
  where rt."IsActive" and rt."WordCount" is not null and exists (select 1 from w where w."ReadingTextId"=rt."Id")),
b as (select *, ntile(3) over (partition by lvl order by wc) tercile from t)
select b.lvl, b.tercile, count(distinct b."Id") texts, min(b.wc), max(b.wc), count(*) starters,
  count(*) filter (where w."IsCompleted") finishers,
  percentile_cont(0.5) within group (order by w.sec) filter (where w."IsCompleted" and w.sec>0) med_sec,
  count(*) filter (where not w."IsCompleted" and w."CurrentPage"<=1) ab_p1,
  count(*) filter (where not w."IsCompleted" and w."CurrentPage"=2) ab_p2,
  count(*) filter (where not w."IsCompleted" and w."CurrentPage">=3) ab_p3p
from b join w on w."ReadingTextId"=b."Id" where b.lvl<=3 group by 1,2 order by 1,2;
```
</details>
