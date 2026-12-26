# 42 · Kurtarma raporu ölçümleri (26 Ara 2026, editör, salt okuma)

Kaynak: canlı veritabanı salt okuma. Müşteri hesapları, kimlik yok, TR saati. Ekip bu sonuçları `2026-12-26_kurtarma_raporu.md`'ye işler.

## Sonuç önce

1. **(a) Uzunluk A1 ve B1'de etkili, A2'de belirsiz.** B1'de 351+ kelime %61, ≤180 %71. En zayıf: 961 The Frame (%50), 960 The Good Plates (%58), 1070 The Cat Knows the Time (%61). En iyi: 1278 Who Ate My Biscuits? (%95, 190 kelime).
2. **(b) Yolculukta en büyük kayıp 1. duraktan sonra:** A1'de 1. durağı bitiren 93 kişinin 32'si 2. durağı hiç açmadı. 2. duraktan sonra açmayanların önünde çoğunlukla "yarın açılır" vardı (A1 27/32, A2 24/28). Premium engeli neredeyse hiç yok (1 kişi). #91'den sonraki veri tek gün, 5 kişi: henüz okunamaz.
3. **(c) 1.0.2 ile 1.0.4 aynı günlerde karşılaştırılamaz:** yeni kurulum hep mağazadaki son sürümü alıyor; 24 Kas – 5 Ara'da 1.0.2 ile kaydolan 1 kişi var. Önceki iki haftayla yan yana: iOS ertesi gün %23 → %30, Android %29 → %17. Android'deki düşüş yolculuk sürümüyle çakışıyor (hipotez; günler farklı).
4. **(d) Yeni bildirim metinleri 2,5 günlük:** 85 gönderim, 3 dokunma (%4), 24 saatte okuma %11; önceki 30 günde %3 ve %10. Fark yok sayılır. "Geri dön" (WinBack) 30 günde 352 kişiye gitti, 158'ine 3+ kez; dokunan 10.
5. **(e) Günün quizi küçük ama sadık:** günde 7–18 kişi, neredeyse hepsi bitiriyor. İlk gün hikâye bitirip quiz de çözenlerin ertesi gün dönüşü %44 (16/36), çözmeyenlerin %27 (38/140). İstekli okur her ikisini de yapıyor olabilir: neden-sonuç değil.

## (a) Bütün hikâyeler (10+ başlatan, 24 Kas – 26 Ara)

"Son 14 gün" = 13 Ara ve sonrası. "1. sayfayı geçen": bitirdi, ya da 2. sayfa ve sonrasında bıraktı, ya da sunucudaki ilerleme 2. sayfa ve sonrasında.

| Metin | Seviye | Kelime | Başlatan | 1. sayfayı geçen | Bitiren | Oran | Son 14 gün: başlatan / bitiren |
|---|---|---|---|---|---|---|---|
| 118 Sunday Lunch with Grandma | A1 | 89 | 13 | 11 | 11 | %85 | 2 / 2 |
| 116 Breakfast in New York | A1 | 104 | 13 | 11 | 11 | %85 | 4 / 4 |
| 124 First Ramadan in London | A1 | 137 | 92 | 76 | 76 | %83 | 1 / 1 |
| 1276 One More Story | A1 | 175 | 50 | 40 | 37 | %74 | 46 / 34 |
| 1275 Show Me Your Dinner | A1 | 176 | 82 | 60 | 57 | %70 | 66 / 43 |
| 1278 Who Ate My Biscuits? | A1 | 190 | 19 | 18 | 18 | %95 | 17 / 16 |
| 1277 Lights Out | A1 | 192 | 18 | 15 | 15 | %83 | 16 / 13 |
| 916 Two Cups | A1 | 217 | 68 | 59 | 55 | %81 | 10 / 4 |
| 1083 Thirty-One Mornings | A1 | 254 | 65 | 48 | 47 | %72 | 5 / 2 |
| 1085 The Bench | A1 | 290 | 16 | 12 | 11 | %69 | 0 / 0 |
| 127 Ali's First Snow | A2 | 121 | 26 | 20 | 20 | %77 | 2 / 2 |
| 1037 The Tower Paris Wanted Gone | A2 | 156 | 93 | 68 | 68 | %73 | 2 / 1 |
| 1077 Three Stops Too Far | A2 | 242 | 32 | 22 | 21 | %66 | 23 / 15 |
| 1023 Rabbit Island | A2 | 278 | 42 | 37 | 35 | %83 | 9 / 7 |
| 1070 The Cat Knows the Time | A2 | 291 | 109 | 69 | 66 | %61 | 54 / 31 |
| 1045 Baba Yaga | A2 | 446 | 50 | 38 | 35 | %70 | 13 / 8 |
| 817 The Empty Chair | A2 | 603 | 14 | 9 | 9 | %64 | 6 / 4 |
| 1032 Say No to the Tea in Egypt | B1 | 177 | 45 | 35 | 32 | %71 | 3 / 2 |
| 1024 The Village That Whistles | B1 | 278 | 19 | 15 | 13 | %68 | 1 / 1 |
| 120 Why Penguins Can't Fly | B1 | 307 | 32 | 23 | 22 | %69 | 1 / 1 |
| 960 The Good Plates | B1 | 364 | 45 | 29 | 26 | %58 | 34 / 18 |
| 962 The Tin Teapot | B1 | 366 | 15 | 12 | 11 | %73 | 14 / 10 |
| 961 The Frame | B1 | 390 | 14 | 9 | 7 | %50 | 14 / 7 |
| 1019 The Note That Opened Berlin | B1 | 422 | 11 | 9 | 8 | %73 | 0 / 0 |

**Seviye içinde uzunluk dilimi (bitiren / başlatan):**

| Seviye | ≤180 | 181–250 | 251–350 | 351+ |
|---|---|---|---|---|
| A1 | 192/250 (%77) | 88/105 (%84) | 58/81 (%72) | - |
| A2 | 88/119 (%74) | 21/32 (%66) | 101/151 (%67) | 44/64 (%69) |
| B1 | 32/45 (%71) | - | 35/51 (%69) | 52/85 (%61) |
| B2 | - | - | - | - |
| C1 | - | - | - | - |

- A1'de 181–250 kelime ≤180'den iyi (%84 / %77): kısa olmak tek başına yetmiyor; 1275 (176) %70, 1278 (190) %95.
- A2'de dilimler arasında belirgin fark yok (%66–74).
- B1'de 351+ kelime en düşük (%61).
- B2 ve C1'de 10+ başlatanı olan metin yok.

## (b) Yolculuk

Durak başına (başlatan `journey_stop_started`, bitiren `journey_stop_completed`). Bitiren, başlatandan fazla olabilir: eski sürümlerde başlatma olayı yoktu. "Önünde" sütunu, sonrakini aynı gün açmayanların o gün bitişten sonra ne gördüğü: "yarın açılır" ekranı, yolculuk ödeme ekranı (`journeyLocked`/`journeyNext`), ya da hiçbiri.

| Yolculuk | Durak | Başlatan | Bitiren | Sonrakini aynı gün | 7 gün içinde | Hiç | Aynı gün açmayanın önünde: yarın açılır / Premium / yok |
|---|---|---|---|---|---|---|---|
| **#91 önce** | | | | | | | |
| new-in-town | 1 | 5 | 5 | 2 | 1 | 2 | 1 / 0 / 2 |
| starter-a1 | 1 | 135 | 93 | 47 | 14 | 32 | 9 / 0 / 37 |
| starter-a1 | 2 | 65 | 43 | 11 | 8 | 24 | 27 / 0 / 5 |
| starter-a1 | 3 | 21 | 25 | 8 | 8 | 9 | 9 / 0 / 8 |
| starter-a1 | 4 | 18 | 16 | son durak |  |  |  |
| starter-a2 | 1 | 131 | 81 | 30 | 20 | 31 | 19 / 0 / 32 |
| starter-a2 | 2 | 57 | 35 | 7 | 16 | 12 | 24 / 0 / 4 |
| starter-a2 | 3 | 23 | 23 | 5 | 6 | 12 | 4 / 0 / 14 |
| starter-a2 | 4 | 13 | 14 | son durak |  |  |  |
| starter-b1 | 1 | 76 | 43 | 19 | 6 | 18 | 7 / 1 / 16 |
| starter-b1 | 2 | 32 | 20 | 2 | 7 | 11 | 12 / 0 / 6 |
| starter-b1 | 3 | 12 | 10 | 2 | 4 | 4 | 3 / 0 / 5 |
| starter-b1 | 4 | 8 | 6 | son durak |  |  |  |
| world-cities-b1 | 1 | 5 | 3 | 1 | 1 | 1 | 2 / 0 / 0 |
| **#91 sonra** | | | | | | | |
| starter-a2 | 1 | 5 | 1 | 1 | 0 | 0 | 0 / 0 / 0 |

- 1. duraktan sonra aynı gün devam edenler yarı yarıya (A1 47/93, A2 30/81, B1 19/43). Açmayanların çoğunun önünde ekran yok (A1 37, A2 32): kendileri çıkmış.
- 2. duraktan sonra tablo değişiyor: aynı gün devam düşük (A1 11/43, A2 7/35, B1 2/20) ve açmayanların çoğu "yarın açılır"a takılmış. #91 (25 Ara) bunu kaldırdı; etkisi için en az bir hafta gerekli.
- Premium engeli ilk yolculukta yok denecek kadar az (1).

**İlk yolculuğu bitiren (4. durak):** 36 kişi (6'sının 7 günü dolmadı). 7 gün içinde 30'u en az bir hikâye daha bitirdi (aynı gün dahil), ortanca 2. Ertesi 7 günde hiç gelmeyen 9; gelenlerin ortanca etkin günü 1. Bu 7 günde gördükleri ödeme ekranları: açılış ekranı ("onboarding") 9, `journeyNext` 6, diğerleri 1'er.

## (c) Yolculuk dönüşe zarar verdi mi

| Grup | Kişi (açan) | Ertesi gün | 7. gün |
|---|---|---|---|
| 10–23 Kas kayıt (çoğu 1.0.2), iOS | 143 | 33 (%23) | 11 (%8) |
| 24 Kas – 5 Ara kayıt, 1.0.4, iOS | 105 | 32 (%30) | 11 (%10) |
| 10–23 Kas kayıt (çoğu 1.0.2), Android | 83 | 24 (%29) | 10 (%12) |
| 24 Kas – 5 Ara kayıt, 1.0.4, Android | 63 | 11 (%17) | 3 (%5) |

- Aynı günlerde 1.0.2 ile kaydolan yok (1 kişi); istenen yan yana karşılaştırma yapılamıyor.
- iOS'ta yolculuk sürümüyle dönüş düşmedi. Android'de düştü; ama Android'de 3–7 Ara Instagram dalgasının kitlesi de bu pencerede. Hipotez.
- 24 Kas – 5 Ara'da 20 hesabın ilk olayında sürüm yok ve hiçbiri ertesi gün dönmemiş; sayıma alınmadı (sürüm bilgisi göndermeyen eski derleme olabilir).

## (d) Bildirim

Yenileme: `copy_v7` ilk gönderim 24 Ara 06:05. "Ulaştı" (`ReceivedAt`) yalnız yeni derlemelerde ve uygulama açıkken yazılıyor; güvenilir değil. Dokunma `push_opened` ile bildirim kimliğinden eşlendi.

**yeni (24 Ara 06:05 sonrası)**
| Tür | Metin | Gönderim | Ulaştı | Dokunma | 24 saatte okuma |
|---|---|---|---|---|---|
| StreakStart | E1a | 15 | 2 | 0 (%0) | 2 (%13) |
| WinBack | E14 | 9 | 0 | 0 (%0) | 0 (%0) |
| VocabReview | E5b | 9 | 2 | 1 (%11) | 1 (%11) |
| WinBack | E12r | 7 | 2 | 0 (%0) | 1 (%14) |
| Streak | E2a | 6 | 1 | 1 (%17) | 3 (%50) |
| DailyQuiz | E4a | 5 | 0 | 0 (%0) | 0 (%0) |
| VocabReview | E5a | 4 | 1 | 0 (%0) | 0 (%0) |
| Activation | E7h | 3 | 0 | 0 (%0) | 0 (%0) |
| DailyReminder | E11a | 3 | 0 | 0 (%0) | 0 (%0) |
| Activation | E8b | 3 | 0 | 0 (%0) | 0 (%0) |
| Activation | E7 | 2 | 0 | 0 (%0) | 0 (%0) |
| Streak | E2m7 | 2 | 0 | 0 (%0) | 0 (%0) |
| Streak | E2aq | 2 | 2 | 1 (%50) | 1 (%50) |
| DailyQuiz | E4b | 2 | 0 | 0 (%0) | 1 (%50) |
| StreakStart | E2aq | 2 | 1 | 0 (%0) | 0 (%0) |
| WinBack | E14n | 2 | 0 | 0 (%0) | 0 (%0) |
| StreakStart | E1h | 1 | 0 | 0 (%0) | 0 (%0) |
| Activation | E10 | 1 | 0 | 0 (%0) | 0 (%0) |
| WinBack | E12n | 1 | 0 | 0 (%0) | 0 (%0) |
| ContinueSeries | E15 | 1 | 0 | 0 (%0) | 0 (%0) |
| Streak | E2m3 | 1 | 0 | 0 (%0) | 0 (%0) |
| TrialEnding | D1 | 1 | 0 | 0 (%0) | 0 (%0) |
| WinBack | E12h | 1 | 0 | 0 (%0) | 0 (%0) |
| Activation | E9 | 1 | 0 | 0 (%0) | 0 (%0) |
| StreakStart | E2a | 1 | 0 | 0 (%0) | 0 (%0) |
| **Toplam** | | 85 | 11 | 3 (%4) | 9 (%11) |
**önceki 30 gün**
| Tür | Metin | Gönderim | Ulaştı | Dokunma | 24 saatte okuma |
|---|---|---|---|---|---|
| WinBack | - | 911 | 95 | 16 (%2) | 35 (%4) |
| StreakStart | - | 358 | 42 | 17 (%5) | 63 (%18) |
| Activation | - | 343 | 20 | 3 (%1) | 13 (%4) |
| VocabReview | - | 241 | 31 | 11 (%5) | 31 (%13) |
| DailyQuiz | - | 200 | 36 | 13 (%6) | 39 (%20) |
| DailyReminder | - | 176 | 9 | 0 (%0) | 8 (%5) |
| Streak | - | 124 | 27 | 20 (%16) | 52 (%42) |
| WeeklySummary | - | 24 | 2 | 1 (%4) | 3 (%12) |
| TrialEnding | - | 23 | 0 | 1 (%4) | 2 (%9) |
| StreakRepair | - | 23 | 2 | 1 (%4) | 3 (%13) |
| NewContent | - | 6 | 0 | 0 (%0) | 2 (%33) |
| **Toplam** | | 2429 | 264 | 83 (%3) | 251 (%10) |

- Yeni metinlerde en çok giden StreakStart E1a (15) hiç dokunulmadı; 24 saatte okuma 2.
- "Geri dön" 30 günde: tek 91 kişi, 2 kez 103, 3 kez 128, 4 kez 20, 5+ 10. Dokunan 10 kişi. Sonrasında bildirim jetonu silinen 5 (uygulamayı silmiş olabilir), izni kapalı görünen 6. Hipotez: sayılar küçük, nedenselliği gösterilemez.
- Önceki 30 günde en iyi tür hâlâ Streak (dokunma %16, okuma %42); en kötü Activation ve DailyReminder.

## (e) Günün quizi

Sunucuda tur yalnız bitince yazılıyor gibi görünüyor (açık kalan tur günde 0–2); yarıda bırakmayı istemci olayından ayırmak gerekiyor. **Soru başına doğru oranı ölçülemiyor:** sunucu yalnız turun doğru sayısını tutuyor, istemci soru başına olay göndermiyor.

| Gün | Quiz no | Başlayan kişi | Bitiren kişi | Birden çok tur | Yarıda bırakan (hiç bitirmeyen) | Ortanca doğru |
|---|---|---|---|---|---|---|
| 13 Dec | 74 | 18 | 18 | 0 | 0 | 7.0 |
| 14 Dec | 75 | 14 | 13 | 0 | 1 | 8 |
| 15 Dec | 76 | 7 | 7 | 1 | 0 | 8 |
| 16 Dec | 77 | 11 | 10 | 0 | 1 | 8.0 |
| 17 Dec | 78 | 11 | 10 | 0 | 1 | 8.0 |
| 18 Dec | 79 | 7 | 6 | 0 | 1 | 8.5 |
| 19 Dec | 80 | 11 | 11 | 0 | 0 | 8 |
| 20 Dec | 81 | 11 | 11 | 0 | 0 | 8 |
| 21 Dec | 82 | 13 | 13 | 0 | 0 | 8 |
| 22 Dec | 83 | 10 | 8 | 0 | 2 | 8.0 |
| 23 Dec | 84 | 11 | 11 | 0 | 0 | 7 |
| 24 Dec | 85 | 7 | 7 | 0 | 0 | 7 |
| 25 Dec | 86 | 7 | 7 | 0 | 0 | 7 |
| 26 Dec | 87 | 3 | 3 | 0 | 0 | 10 |


Girişler (istemci olayı, kişi):

| Gün | Günün quizine giren | Alıştırma | Bildirimden giren | Paylaşan |
|---|---|---|---|---|
| 12-13 | 15 | 6 | 1 | 0 |
| 12-14 | 12 | 4 | 2 | 0 |
| 12-15 | 7 | 2 | 0 | 0 |
| 12-16 | 10 | 3 | 2 | 0 |
| 12-17 | 10 | 1 | 0 | 0 |
| 12-18 | 7 | 2 | 0 | 0 |
| 12-19 | 10 | 4 | 1 | 0 |
| 12-20 | 11 | 9 | 0 | 0 |
| 12-21 | 13 | 3 | 0 | 0 |
| 12-22 | 9 | 3 | 0 | 0 |
| 12-23 | 10 | 5 | 0 | 0 |
| 12-24 | 6 | 2 | 0 | 0 |
| 12-25 | 7 | 5 | 1 | 0 |
| 12-26 | 2 | 1 | 0 | 0 |

- Ortanca doğru 7–8/10. 26 Ara (#87) ilk turu bitiren 3 kişi: 10, 10, 7.
- Bildirimden giren günde 0–2: girişin çoğu uygulama içinden. Kaynak ekranı (ana sayfa, quiz sekmesi) olayda yazmıyor.
- Paylaşım 13 Ara'dan beri 0.

**İlk gün hikâye bitirenlerde ertesi gün dönüş (24 Kas – 24 Ara):**

| Grup | Kişi | Ertesi gün |
|---|---|---|
| İlk gün quiz çözdü, iOS | 23 | 9 (%39) |
| Çözmedi, iOS | 90 | 28 (%31) |
| İlk gün quiz çözdü, Android | 13 | 7 (%54) |
| Çözmedi, Android | 50 | 10 (%20) |
| **Toplam: çözdü** | 36 | 16 (%44) |
| **Toplam: çözmedi** | 140 | 38 (%27) |

Çözen daha çok dönüyor, ama ikisini de yapan okur zaten istekli. Okuma akışına quiz daveti eklemek bu sayıya dayanmamalı (Mehmet'in kuralı: okuma akışında Günün Quizi daveti yok).

## Ölçülemeyenler

- Soru başına doğru oranı (sunucuda yok).
- Günün quizine hangi ekrandan girildiği.
- 1.0.2 ile 1.0.4'ün aynı günlerde karşılaştırması (aynı günde 1.0.2 kaydı yok).
- Bildirimin cihaza ulaşması (`ReceivedAt` eksik yazılıyor).
