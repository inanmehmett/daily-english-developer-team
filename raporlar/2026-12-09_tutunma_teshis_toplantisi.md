# Teşhis toplantısı: neden metni bitirmiyorlar, neden geri dönmüyorlar (9 Ara 2026, 02:40)

**İsteyen:** Mehmet (02:23): "Kötü olduğumuz yerlerin sebeplerini bulalım. Hemen ekip bir toplantı yapsın. Neler eksik, neden buralarda kötüyüz."

**Kadro:**
- Steve İşler (başkan)
- Don Normal (akış)
- Nate Gümüş (veri)
- Sean Büyüt (büyüme)
- Paul Yazar (bildirim)
- Kent Bekçi (kod)
- Nassim Talip (itiraz)

**Çalışma ilkesi (Mehmet, 9 Ara):** Oynak veriyle adım adım değişiklik yok. Bu toplantı karar vermek için değil, sebepleri ve eksik ölçümleri bulmak için. Ürün kararı ölçümler gelince verilir.

**Veri** (02:25–02:40):
- yönetim panelinin uç noktaları: `retention/kpis`, `retention/push`, `paywall/funnel`, `paywall/triggers`, `charts`; dönem 9 Kas – 8 Ara;
- İlk Deneyim kohortu: 495 hesap;
- Flutter ve sunucu kodu (yerel kopyalar, 9 Ara).

## 1. Zayıf noktalar ve veride görünen

### A. Okumaya başlayanların ~%40'ı metni bitirmiyor
- Hesap açan 495 kişiden 355'i okuma açtı, 213'ü bir metni bitirdi (%60; İlk Deneyim).
- **"Bitirdi" tanımı (koddan):** son sayfaya gelip okuyucuyu kapatmak ya da sesli okumanın son sayfada bitmesi (`advanced_reader_page.dart` 5370–5388, `audio_controller.dart` 1142). Tanım makul; ölçüm hatası görünmüyor.
- **Kelimeye bakma çok yüksek:** 30 günde 17.988 kelime bakışı, 1.500 okuma başlangıcı. Olay sayısıyla okuma başına ~12 kelime. Kişi başına değil; bitirenle bırakanı ayırmıyor.
- **Ödeme ekranı okumadan önce geliyor:**
  - En çok gösterilen tetik onboarding'in sonu: 313 gösterim, 30 günün 648 gösteriminin yarısı.
  - İlk açılışların %68'i ödeme ekranını görüyor (Firebase); okumaya başlayan %72.
  - Kod: plan özetinden sonra ödeme ekranı, sonra ilk durak.

### B. Ertesi gün dönen %21,7–25,2 (eğitim ortancası ~%25)
- **Bildirimler çok gidiyor, çok az açılıyor:** 30 günde 2.644 bildirim. Dokunulan 76 (%2,9). Gönderimden sonraki 24 saatte uygulamayı açan 313 (%11,8; dokunmadan açanlar dahil, yani bildirim olmadan da gelecek olanlar içinde).

| Tür | Gönderim | Dokunma | 24 saatte dönen | 24 saatte okuyan |
|---|---|---|---|---|
| WinBack (geri dön) | **746** | %1,6 | %4,7 | %2,1 |
| Activation (ilk adım) | 377 | %1,1 | %6,4 | %3,2 |
| StreakStart (seri başlat) | 371 | %5,7 | %18,9 | %17,0 |
| VocabReview | 368 | %2,4 | %12,8 | %10,1 |
| DailyQuiz | 353 | %4,0 | %19,0 | %17,8 |
| DailyReminder | 222 | %1,4 | %10,8 | %6,8 |
| Streak (seri tehlikede) | 87 | **%12,6** | **%37,9** | %36,8 |
| TrialEnding | 14 | %7,1 | %7,1 | 0 |

- **Ölçülemeyen:**
  - "Cihaza ulaştı" sayısı iOS'ta, uygulama kapalıyken yazılamıyor (rapor kodundaki not). Bu yüzden 265/2.644 "ulaştı" sayısı kullanılamaz.
  - Telefonda bildirim izni veren oranı veritabanında var (`UserProfiles.OsNotificationPermission`), ama panelde yok.
  - 2 Ara'da bulunan "aynı bildirim adresi birden çok hesapta" hatası (44 adres / 102 hesap) hâlâ kuyrukta.

### C. 7. gün dönen %7,1–8,5
- **Ücretsiz sınır sebep değil gibi:**
  - Ücretsiz katman: 3 başlangıç metni her zaman açık, ilk gün 2, sonra günde 1 yeni metin (`FreeUnlockService.cs`).
  - Sınıra çarpınca gösterilen ödeme ekranları 30 günde çok az: `limitReached` 2, `dailyUnlockUsed` 2, `lockedContent` 9.
  - Kullanıcıların çoğu sınıra gelmeden gidiyor (hipotez; tetik sayıları kişi değil gösterim).
- WinBack en çok gönderilen ve en az geri getiren tür. Bırakan kullanıcıya en çok 7 bildirim kuralı (25 Kas) var. Bıkkınlık mı yaratıyor, bilinmiyor.

### D. Bozuk ya da güvenilmez ölçümler
- `retention/trial-conversion` "22 deneme, 22 ücretli, %100" diyor. Abonelik kayıtlarına göre gerçek: biten 10 denemeden 4'ü. **Uç bozuk.**
- Onboarding bitirme oranı (4 Ara düzeltmesi): doğrulanmadı.
- iOS'ta bildirimin cihaza ulaşması ölçülemiyor.

## 2. Toplantı

**Don:**
- İlk dakikalarda kullanıcıya üç şey birden çarpıyor: 17 ekranlık tanıtım, ödeme ekranı ve metin.
- Okumaya başlayan çoğu kişi metni bitirmiyorsa iki şüphem var: metin seviyesine göre zor ya da kişi zaten yorulmuş geliyor.
- Okuma başına 12 kelime bakışı, A2 okuru için metnin ağır geldiğini düşündürüyor. Ama bu olay sayısı; birkaç kişi çok bakıyor olabilir.

**Nate:**
- Elimizdeki hiçbir sayı "bitirmeyen neden bitirmedi" sorusunu cevaplamıyor.
- Üç ölçüm şart:
  1. metin başına ve seviyeye göre başlayan / bitiren;
  2. bırakanın kaldığı sayfa;
  3. bitiren ile bırakanın kelime bakma sayısı.
- Bir de en önemlisi: **ilk gün bir metin bitiren ile bitirmeyenin 1. ve 7. gün dönüşü.** Fark büyükse bütün işimiz "ilk metni bitirt" olur.

**Paul:**
- Bildirimlerde iki ayrı sorun görüyorum.
- **Birincisi hacim:** 30 günde 2.644 bildirim, aktif cihaz 799. WinBack tek başına 746 ve en az işe yarayan tür.
- **İkincisi ulaşma:** kaç kişinin bildirim izni verdiğini bilmiyoruz. Paylaşılan bildirim adresi hatası da çözülmeden sayılar eksik ulaşmayı gösteriyor olabilir.
- En iyi çalışan iki tür seriyle ilgili (seri tehlikede %38, seri başlat %19). Seri kurulan kullanıcı geri geliyor.

**Sean:** Ödeme ekranının okumadan önce gelmesi satışı getiriyor: onboarding tetiği 17 satın alma, 14 deneme. Bunu kaldırırsak geliri düşürebiliriz. Ölçmeden dokunmayalım.

**Kent:** Kodda bir eksik var: ödeme ekranını kapatıp okumaya geçen oranı hiçbir yerde hesaplanmıyor. Olaylar var (`paywall_shown`, `reading_started`); sorgu yazılır, kod değişmez.

**Nassim (itiraz):**
- "Bildirimler işe yaramıyor" demek için kontrol grubu yok. 24 saatte dönen %11,8'in çoğu zaten gelecekti. Dokunma %2,9 da iOS'ta kilitli ekrandaki okunmuş bildirimi saymıyor.
- **Kabul:** "bildirimler kötü" sonucu yazılmadı. Yazılan, "hacim yüksek, etki bilinmiyor".
- **Öneri:** tür başına küçük bir tutma grubu (bildirim gitmeyen %10). Kabul edildi, ölçüm işine eklendi. Kod gerektirir.

**Steve:** Sebepler üç başlıkta toplanıyor: ilk metin zor ya da geç geliyor, bildirimler bilinmeyen oranda ulaşıyor ve çok gidiyor, seriye giremeyen kullanıcı kayboluyor. Bugün hiçbirini değiştirmiyoruz. Ölçümler 11 Aralık'ta gelir; karar o toplantıda.

## 3. Kararlar

| # | Karar | Sahibi | Tarih |
|---|---|---|---|
| 1 | Ürün değişikliği yok. Ödeme ekranı, tanıtım, bildirim ve ücretsiz sınır ölçümler gelene kadar aynı. | Steve | 11 Ara toplantısı |
| 2 | Editöre ölçüm işi (kuyruk 45, salt okuma): bitirme, ilk gün bitirme ile dönüş, bildirim izni ve ulaşma, ödeme ekranından okumaya geçiş, kelime bakma | Nate, Kent | 11 Ara |
| 3 | Bozuk "deneme → ücret" ucu düzeltilecek (kod, ayrı dal, yayın "yap" ile) | Editör (kuyruk 45.6) | 11 Ara |
| 4 | Paylaşılan bildirim adresi hatasının durumu raporlanacak; açıksa öncelik en üste | Editör (kuyruk 45.3) | 11 Ara |
| 5 | Bildirim tutma grubu (tür başına %10 gönderim yok): tasarım, kod tahmini; karar 11 Ara'da | Paul, Kent | 11 Ara |
| 6 | 11 Ara toplantısı: ölçümlerle sebebi en güçlü tek konu seçilir ve bütün olarak düzeltilir (Mehmet'in ilkesi) | Steve | 11 Ara |

## 4. Eksik olanlar (Mehmet'in "neler eksik" sorusu)
- **Ölçüm:**
  - metin ve sayfa bazında bırakma;
  - ilk gün bitirme ile dönüş ilişkisi;
  - bildirim izni oranı;
  - iOS'ta bildirim ulaşması;
  - bildirimin gerçek etkisi (kontrol grubu yok);
  - ödeme ekranından okumaya geçiş;
  - çalışan bir "deneme → ücret" ucu.
- **Ürün (hipotez, ölçüm bekliyor):**
  - ilk metin seviyeye göre ağır olabilir;
  - ödeme ekranı ilk metinden önce geliyor;
  - seriye giremeyen kullanıcıya ikinci gün için bir sebep yok;
  - WinBack çok gidiyor.
