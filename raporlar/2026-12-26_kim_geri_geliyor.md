# 38 · Kim geri geliyor, kim gelmiyor (26 Ara 2026, editör, salt okuma)

Kaynak: canlı veritabanı salt okuma (`de-prod-psql-ro`), App Store Connect, Crashlytics. Yalnız müşteri hesapları (test hesapları hariç), kimlik yok (md5), gün TR saatiyle (UTC+3). Etkin = o gün en az bir uygulama olayı.

## Sonuç önce

1. **Son 7 gün: 140 etkin = 55 yeni + 85 eski.** Eski hesapların yalnız %10'u o hafta geliyor (22–28 Kas %22). Eski etkin sayısı sabit (~80–95); düşen yeni kayıt ve eski hesap oranı.
2. **Eski etkinlerin 55/85'i haftada 1 gün geliyor**; 4+ gün gelen 7 kişi. Ödeyen 9 kişinin hepsi hâlâ etkin.
3. **39'un dayanağı zayıfladı (önemli).** 52+ iOS'ta ilk hikâyeden sonra **hiçbir ekran görmeyen** 11 kişiden ertesi gün yalnız 1 kişi döndü (%9); 50'de aynı grup 30/80 (%38). Kutlamayı görmeyen 52+ iOS 2/13. Düşüş ekranlar olmadan da var. Sayılar küçük (11–22 kişi): hipotez, ders değil.
4. **İlk hikâye sonrası ödeme ekranından satış: 0.** Ödeyen 23 hesabın hiçbiri 52+'da ilk hikâyeden hemen sonra almadı (tek "journeyNext" satışı 6 Ara, 50 sürümü). İlk gün satışlarının hepsi onboarding ödeme ekranından, ilk hikâyeden önce.
5. **App Store araması gösterimde düştü** (günde 174 → 113), sayfadan indirme oranı aynı (~%76 → ~%72).
6. **Crashlytics: 30 günde işlenmiş çökme yok**, çökmesiz kullanıcı en düşük gün %97. 6 çökme dSYM eksik olduğu için işlenmemiş (3 dSYM yüklenmeli). Açılış çökmesi kanıtı yok, ama işlenmemiş 6 tanesi bilinmiyor.

## (a) Hafta hafta

| Hafta | Etkin | Yeni | Eski etkin | Eski etkin / 7 günden eski açılmış hesap | Geçen hafta da gelen | ≥1 hafta aradan dönen | Eski etkin, hikâye bitiren |
|---|---|---|---|---|---|---|---|
| 22–28 Kas | 155 | 74 | 81 | 81/364 (%22) | 71 | 10 | 28 |
| 29 Kas–5 Ara | 219 | 148 | 69 | 69/438 (%16) | 49 | 20 | 20 |
| 6–12 Ara | 233 | 140 | 92 | 92/586 (%16) | 68 | 23 | 38 |
| 13–19 Ara | 188 | 93 | 95 | 95/727 (%13) | 72 | 23 | 28 |
| 20–26 Ara | 140 | 55 | 85 | 85/820 (%10) | 54 | 31 | 21 |

Mehmet'in tahmini 140/60/80 doğru. "≥1 hafta aradan dönen" artıyor (10 → 31): eski okur ara verip geri geliyor.

## (b) Son 7 günün 85 eski etkini

| Gün sayısı | Kişi | Hiç ödemiş | Okudu | Hikâye bitirdi | Quiz | Kelime |
|---|---|---|---|---|---|---|
| 1 | 55 | 4 | 19 | 7 | 7 | 6 |
| 2–3 | 23 | 4 | 15 | 8 | 8 | 5 |
| 4+ | 7 | 1 | 6 | 6 | 6 | 5 |

1 günlük gelenlerin 36'sı okumadan çıkıyor (bildirime dokunup çıkan ya da yalnız açan).

## (c) Ertesi gün telefonda ne oluyor (ilk gün hikâye bitiren iOS)

- Ertesi gün giden bildirim iki dönemde de aynı: StreakStart, metin "Bugünkü hikâye geldi" + hikâye adı, çoğu 19:05. Saat kodda `StreakEveningLocalHour = 19`; okur saat seçtiyse o saat.
- 18 Ara'dan sonra E1N/E1R/E1P1B varyantları, 23 Ara'dan sonra copy_v7 E1a.A/E1h.B.
- 5–13 Ara'da dönenlerin çoğu bildirime dokunmadan kendisi geldi (push_opened az).
- Sonuç: ertesi gün bildiriminin saati ve ana metni 14 Ara'da değişmedi; düşüşü tek başına açıklamaz. Varyantların etkisi ayrı ölçülmedi.

## (d) İlk hikâye bittikten sonraki 10 dakika

| Grup | Kişi | 10 dk içinde sıradakini açtı | Ertesi gün döndü |
|---|---|---|---|
| iOS 50 | 89 | %52 | 33 (%37) |
| iOS 52+ | 22 | %59 | 3 (%14) |
| Android 50 | 43 | %56 | 12 (%28) |
| Android 52+ | 21 | %48 | 5 (%24) |

52+ iOS'ta kutlamayı 9 kişi gördü; 8'i "Devam"la kapattı, ekranda ortanca ~1,6 sn. Görenlerin 6/9'u sıradakini açtı, 1/9 ertesi gün döndü. Görmeyenler: 7/13 açtı, 2/13 döndü.

**Genişletme: ilk hikâyeden sonra, sıradaki hikâye açılana kadar görülen ekran sayısı** (kutlama, avatar, puanlama, hatırlatma sorusu, ödeme, "Yarın açılır"):

| Grup | 0 ekran | 1 | 2 | 3+ |
|---|---|---|---|---|
| iOS 50 | 80 kişi · D1 30 (%38) | 6 · 2 | 3 · 1 | 0 |
| iOS 52+ | 11 · **D1 1 (%9)** | 3 · 0 | 5 · 2 | 3 · 0 |
| Android 50 | 39 · 12 (%31) | 3 · 0 | 1 · 0 | 0 |
| Android 52+ | 7 · 1 | 8 · 2 | 3 · 1 | 3 · 1 |

52+ sırası: en sık "puanlama", "puanlama > hatırlatma", "puanlama > avatar > kutlama". 50'de ekran gören yalnız ödeme ekranını görmüş.

İlk hikâye sonrası ödeme ekranından satış: **0** (yukarıda 4. madde).

## (d2) "Yarın açılır"

| Dönem | iOS, ilk gün gördü | iOS, görmedi | Android, gördü | Android, görmedi |
|---|---|---|---|---|
| 5–13 Ara | 16 · D1 7 (%44) | 35 · 13 (%37) | 6 · 1 | 19 · 6 |
| 14–24 Ara | 1 · 0 | 21 · 2 (%10) | 1 · 0 | 18 · 5 |

"Yarın açılır"a takılmak 14 Ara'dan sonra neredeyse yok oldu ve görenler daha az dönmüyordu: düşüşün sebebi değil. #91'den (25 Ara) sonra ilk gün bitiren yalnız 3 kişi var; aynı gün 2. ve 3. durağı açma için sayı yetersiz.

## (e) Uzun kullanıp almayan

4+ hikâye bitirmiş ya da 4+ gün gelmiş: 210 kişi, 18 ödemiş, 192 ödememiş.

- 4+ hikâye 158 (15 ödemiş, %9) · 4+ gün 139 (14) · ikisi 87 (11).
- Ödemeyen 192: son görülme ≤7 gün 64, 8–30 gün 89, 30+ gün 39. iOS 119, Android 73.
- Ödeme ekranı: hiç görmemiş 16; son görmeden bu yana ortanca 16 gün; son 7 günde görmüş 48. Kişi başı ortanca 2 gösterim.
- Son gördüğü yer: onboarding 114, elle açılan 37, journeyNext 9, kilitli içerik 5, highEngagement 4.
- Satın almaya basıp ödemeyen: 38.

Okurların çoğu ödeme ekranını en son onboarding'de görmüş; uzun okurken karşısına çıkmıyor.

## (f) Crashlytics (iOS)

Son 30 gün (27 Kas–26 Ara): işlenmiş çökme sorunu yok, çökmesiz kullanıcı %97–100. Son sürüm 1.0.6 (53). "6 unprocessed crashes, upload 3 dSYM files": 52 ve 53'ün dSYM'leri yüklenmemiş olabilir. Açılış çökmesi gösteren veri yok; 6 tanesi okunamadı.

## (g) App Store araması (günlük ortalama)

| | 5–13 Ara | 14–24 Ara |
|---|---|---|
| Aramada gösterim | 174 | 113 (-%35) |
| Sayfa görüntüleme (arama) | 10 | 5 |
| İndirme (arama) | 7,6 | 3,6 |
| Gösterim → sayfa | %5,7 | %4,4 |
| Sayfa → indirme | ~%76 | ~%72 |

Tüm kaynaklarda sayfa görüntüleme: uygulama kaynaklı 18 → 7, arama 10 → 5, göz atma 2 → 1. Düşen gösterim (adı arayan az); sayfa ikna etmeye devam ediyor.

## Ekibe not / SORU (39 için)

SORU: 39'un dayanağı "ilk hikâyeden sonraki ekranlar ertesi gün dönüşü düşürdü". 38(d) bunu desteklemiyor: 52+ iOS'ta hiç ekran görmeyen 11 kişiden 1'i döndü (%9), kutlamayı görmeyen 2/13. Ödeme ekranı da satış getirmemiş (0). 39 yine de zararsız ve 1.0.7'ye girebilir; ama ölçüt (40 kişide %20) tutmazsa sebep başka yerde aranmalı: 52+'da ilk günden önceki akış (onboarding ödeme ekranı, seviye testi), ertesi gün bildirim varyantları (18 ve 23 Ara), ya da işlenmemiş 6 çökme. Önerim: 39'da ilk hikâye sonrası ödeme ekranı 2. hikâyeye kaysın (satış 0), dSYM'ler 1.0.7 yayınında yüklensin.

Veri noktası sayısı: (d) 4 grup, en küçüğü 11 kişi. Tek dönem karşılaştırması; hipotez.
