# Bildirim taban verisi (24 Ara 2026)

Kuyruk T000000000000000000000000, Adım 1. Salt okuma; canlı veritabanı (`de-prod-psql-ro`) ve Railway dağıtım listesi. Kod yazılmadı.
Kapsam: `AccountKind='customer'`, test hesabı hariç. Saatler TR (UTC+3). Pencere: 24 Kasım–23 Aralık (son 30 gün).

## Sonuç önce
1. `copy_v5` 22 Ara 23:34'te canlıya çıktı, ilk gönderim 23 Ara 00:05. E1 denemesi 19 Ara 17:23'te çıktı, ilk gönderim 19 Ara 19:05. **Doğrulandı.**
2. **E1 denemesi neredeyse hiç çalışmadı:** 19 Ara'dan beri 36 "ilk hikâye" gönderiminin yalnız 2'si deneme koluna girdi (A 1, B 1). Kanca 7 metinde var. Kol başına 300 gönderim bu hızla yetişmez; karar 3 hafta sınırıyla verilecek, sonuç "hipotez" kalır. Adım 2'de kanca kapsamı (şu an 301 etkin metnin 50'sinde `NextHook`) belirleyici. **Doğrulandı (veri noktası 2).**
3. **20 sn–2 dk okuyup bırakan 32 yeni okurun 14'üne ertesi gün "seri başlat" (E1) gitti, "kaldığın yer" değil; 16'sına hiç bildirim gitmedi.** Yeni kural (kural 2–3) tam bu grubu hedefliyor. **Doğrulandı.**
4. Dokunma ölçümü güvenilmez görünüyor: 30 günde 2.439 gönderime 89 dokunma (%3,6), ama 24 saatte okuma %10. Dokunma olayı kaybolabiliyor (kuyruk 48, analitik kaybı). Ana ölçü olarak 24 saatte okumayı kullanmak doğru. **Tahmin.**

## 1. Dağıtım
| Ne | Canlıya çıkış | İlk gönderim |
|---|---|---|
| E1 denemesi (PR #85, `f47493c4`) | 19 Ara 17:23 | 19 Ara 19:05 |
| `copy_v5` (`3a50095b`, `49e6483d`) | 22 Ara 23:34 | 23 Ara 00:05 |
Son `copy_v4` gönderimi 22 Ara 22:05.

## 2. 20 sn–2 dk okuyup hikâye bitirmeden çıkan yeni okur (son 30 gün)
Yeni müşteri hesabı 466; okuma oturumu olan 370. Toplam okuma süresi 20–119 sn ve hiç bitmiş hikâyesi olmayan: **32**.
İlk okuma gününün ertesi günü giden bildirim:

| Tür | Okur |
|---|---|
| Hiç gitmedi | 16 |
| StreakStart E1 (seri başlat) | 14 |
| StreakStart E1R (yarım kalan) | 1 |
| Activation E7 | 1 |

32'nin 13'ü sonraki bir günde uygulamaya döndü (herhangi bir olay).
Süre kaynağı `ReadingSessions.DurationSeconds` toplamı; bitirme `ReadingProgresses.IsCompleted`.

## 3. E1 denemesi (19 Ara'dan beri, müşteri)
| Anahtar | Gönderim | Dokunma | 24 saatte okuma |
|---|---|---|---|
| E1P1A (sade) | 1 | 1 | 1 |
| E1P1B (kanca) | 1 | 0 | 1 |
| E1N (yeni) | 11 | 1 | 3 |
| E1R (yarım) | 14 | 0 | 2 |
| E1G (hikâyesiz) | 1 | 0 | 0 |
| E1 (eski anahtar, 18–19 Ara) | 8 | 0 | 1 |
Kolu belirleyen: `E1StoryPilot.Select`; kanca yalnız 7 metin kimliği + ad eşleşince, yakın zamanda okumamış okura.

## 4. Son 30 gün tür başına
"7 günde ödeme" = okurun ilk gerçek ödemesi (Purchased/Renewed, Active; Production; ücretsiz hibe ve iptal edilmiş ödeme hariç) gönderimden sonraki 7 gün içinde. Bir okur birden çok gönderimde sayılabilir; nedensellik değil.

| Tür | Gönderim | Okur | Dokunma | 24 saatte okuma | % | 7 günde ödeme |
|---|---|---|---|---|---|---|
| WinBack | 915 | 372 | 16 | 33 | 3,6 | 7 |
| StreakStart | 360 | 228 | 17 | 62 | 17,2 | 11 |
| Activation | 343 | 152 | 3 | 13 | 3,8 | 4 |
| VocabReview | 241 | 96 | 11 | 32 | 13,3 | 2 |
| DailyQuiz | 201 | 89 | 13 | 39 | 19,4 | 4 |
| DailyReminder | 176 | 153 | 0 | 8 | 4,5 | 7 |
| Streak | 126 | 40 | 19 | 51 | 40,5 | 3 |
| WeeklySummary | 24 | 24 | 1 | 3 | 12,5 | 1 |
| StreakRepair | 24 | 24 | 1 | 3 | 12,5 | 1 |
| TrialEnding | 23 | 23 | 1 | 2 | 8,7 | 10 |
| NewContent | 6 | 5 | 0 | 2 | 33 | 1 |

Anahtar dökümünden öne çıkanlar:
- WinBack E14 (254 gönderim): 2 okuma, 0 ödeme. E13b (249): 8 okuma, 0 ödeme. Hacmin yarısı bu iki anahtarda.
- Activation E10 (88) ve E9 (90): birer-ikişer okuma.
- Streak E2 (112 gönderim, 36 okur): 49 okuma. En iyi dönüş zaten seri sahiplerinde.
- TrialEnding'in 10 ödemesi deneme sonu otomatik yenilemesi; bildirimin katkısı sayılmamalı.

## 5. Okuma saati seçmiş, seri saati seçmemiş, serisi 1+ (B5)
`ReminderLocalHours` dolu ve "9" değil, `StreakReminderLocalHour` boş, `CurrentStreak ≥ 1`: **20** okur. Serisi 1+ olan toplam müşteri 22; okuma saati seçmiş 767.
Adım 2'deki saat kuralı (seri saati yoksa okuma saati) bugün 20 okuru etkiler.

## 6. Günün quizi çözme süresi
`VocabularyQuizRounds` (`DailyQuizNumber` dolu, son 30 gün, 1 saatten kısa): 358 tur, ortanca **76 sn** (çeyrekler 57 / 110 sn).

## 7. Bildirim izni (müşteri, son görülen platform)
| Platform | Hesap | İzin açık | Bilinmiyor | Token + açık | Misafir | Misafir izin açık |
|---|---|---|---|---|---|---|
| iOS | 533 | 224 (%42) | 296 | 508 | 468 | 183 (%39) |
| Android | 327 | 43 (%13) | 94 | 249 | 288 | 35 (%12) |
| Web | 10 | 0 | 10 | 7 | 9 | 0 |
Misafir oranı: 765 / 870 (%88). Android'de 190 hesapta izin kapalı kayıtlı; iOS'ta yalnız 13. Bu fark Android 13+ izin isteğinin gösterilip gösterilmediğiyle ilgili olabilir; koddan doğrulanmadı. **Tahmin.**

## 8. Kanca kapsamı
Etkin metin 301; `NextHook` dolu 50.

## Ölçüm sınırları
- Dokunma `push_opened` olayından; olay kaybı var (kuyruk 48). Dokunma sayıları alt sınırdır.
- "24 saatte okuma" = gönderimden sonraki 24 saatte `reading_started` ya da `reading_active` olayı; bildirim olmadan da okuyacak olanları içerir. Kontrol grubu yok.
- Kısa okur tanımı `ReadingSessions` toplamına dayanır; oturumu yazılmamış okumalar kaçabilir.

## Adım 2 için ekibe sorular
1. Kanca kapsamı 50/301; denemeye girecek gönderim sayısı kanca yazılan metin sayısına bağlı. Adım 2'den önce en çok açılan ilk durak metinlerine kanca yazılsın mı?
2. Kısa okurların yarısına ertesi gün hiç bildirim gitmiyor (izin ya da uygunluk). Hangisi olduğu ayrıca sayılsın mı?
