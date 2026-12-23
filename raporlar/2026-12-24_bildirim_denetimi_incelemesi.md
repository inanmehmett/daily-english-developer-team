# Bildirim denetimi incelemesi (24 Ara 2026 gece)

**İsteyen:** Mehmet, 23 Ara 23:46. **Kadro:** Kent (kod), BJ (davranış), Paul/Tomris (metin), Nassim (itiraz).
**Kaynak:** `DE_Bildirim_Tam_Denetim_20261222_210914.zip` (ham dosya dökümü, kendi yorumu yok) + Mehmet'in Mac'indeki depolar (salt okuma): sunucu `origin/master` 49e6483d, uygulama `chore/release-1.0.6-53`.
**Okunamayan:** panel (oturum kapalı), Railway. "Canlıda" yerine "ana dalda" denir; dağıtım doğrulanmadı.

## Rapor eskimiş
- Sunucu dökümü a2a0f399 (19 Ara). Sonrasında ana dala #85 (E1 hikâye denemesi, 19 Ara) ve "Notification V2 phase 1" (22 Ara 23:33, `copy_v5`) girdi. İkisi de bu depoda kayıtlı değil.
- Uygulama dökümü `test/build54-device` (18 Ara 00:36), yayındaki 1.0.6'nın gerisinde.

## Bulgular
| # | Bulgu | Kanıt | Kesinlik |
|---|---|---|---|
| B1 | 11 Ara'da kararlaşan sistem (`copy_v6`, #58/#65: dönen metinler, 3./7. gün, iki bilgi) birleşmedi. Yerine ayrı bir `copy_v5` girdi. İki iş çakışıyor: 8 dosya (3 kaynak, 5 test). | `git merge` denemesi | Doğrulandı |
| B2 | Reddedilen ifadeler ana dalda: E10 "canın isteyince aç", E14 "seni dürtmeyeceğiz… canın isteyince". "Müsait olunca uğra", "Hemen oku", "İyi haber" de duruyor. | `PushText.cs` 72, 94, 122, 150, 164, 170 | Doğrulandı |
| B3 | Yeni E4 "Bugünün 10 soruluk quizinde kaç doğru yapabilirsin?" 11 Ara kural 6'daki "reklam sorusu" yasağına giriyor. | `PushText.cs` DailyQuiz | Doğrulandı |
| B4 | E1 denemesi 7 hikâyede merak kancası kullanıyor ("Haritada sadece deniz / Bu adayı neden haritadan sildiler?"). Kural 6: yarım bırakılan merak cümlesi yok. Yan etki: diğer bütün hikâyelerde hikâye adı kalktı, herkese "Bugün ne okuyalım? Sıradaki hikâyene göz at." gidiyor. | `E1StoryPilot.cs` | Doğrulandı |
| B5 | Dün okuyan okurda seçtiği okuma saati işlemiyor. Aday seçimi saatten önce; seri adayı kazanıyor, seri saati ayrıca seçilmediyse 19–21 arası gidiyor. "Sabah 8" diyen okura 8'de bir şey gitmiyor. Mevcut test bunu görmüyor: test okurunun serisi 0. | `DispatchAsync`, `IsWithinSendWindow`, `DailyReminder_AtChosenHour_AfterYesterdaysReading` | Koddan doğrulandı; kaç okur, bilinmiyor |
| B6 | Ayarlarda dakika seçiliyor, sunucuya yalnız saat gidiyor; tur her saat :05'te. 20:30 seçene 20:05'te gelir. | `syncReminderHoursToServer`, `Program.cs` 274–278 | Doğrulandı |
| B7 | "Günde en çok 1" yalnız sunucu bildirimlerinde. Telefonun kurdukları sayılmıyor: yolculuk zili, ilk bitiş, misafir 2. ve 5. gün 19:00, iptalden 9 gün sonra. Aynı akşam iki bildirim olabilir. | `journey_reminder.dart`, `account_protection.dart`, `notification_service.dart` | Doğrulandı; sıklık bilinmiyor |
| B8 | İptalden 9 gün sonra "Premium kütüphanen olduğu gibi duruyor" 1.0.6'da hâlâ kuruluyor. İndirim kampanyaları 10 Ara'da duraklatılmıştı; bugün doğrulanmadı. | `subscription_management_card.dart` 269 | Doğrulandı |

## Sağlam olanlar
Sunucuda günde 1 tavanı, sessiz saat, 3 cevapsızdan sonra susma, "son hatırlatma"dan sonra susma, izin kapalıysa göndermeme, bozuk adresi silme, deneme uyarısının önceliği ve izinsiz okura e-posta yedeği.

## Ekip önerisi (tek iş)
1. #58/#65 güncel ana dala taşınır; ana daldan korunacaklar: 16 Ara seçilen saat kuralı, haftalık özet W1–W3, tanıtım izni ayrımı. `copy_v5` metinleri düşer.
2. ~~E1 denemesi kapanır.~~ GERİ ALINDI (Mehmet, 23 Ara 23:57): deneme sürer ve genişler, kuyruğun ilk işi.
3. Seri saati: ayrıca seçildiyse o; seçilmediyse okurun seçtiği okuma saati; o da yoksa 20:00. Seçilmemiş varsayılan 09:00 "seçim" sayılmaz.
4. Yeni test: serisi 1 ve 5 olan, saati 8 seçili okur 8'de alır.
5. Yayından önce 14 günlük taban okunur. Yayın Mehmet'in "yap"ıyla.
Sonraya: B6, B7, B8 (uygulama sürümü ister).

## İtirazlar
- Nassim: B5'te sabah gönderilen seri bildirimi, gün içinde zaten okuyacak kişiye erken gidebilir. Kabul, ama saati okur seçti (Mehmet, 16 Ara); ölçü: seri devam oranı.
- Nassim: E1 denemesi veri üretiyor, kapatmadan sonucu okuyalım. Kabul, madde 2.
