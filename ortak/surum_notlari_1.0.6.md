# Sürüm notları: 1.0.6 (derleme 53), iki mağazanın "Yenilikler" metni

**Hazırlayan:** editör, 18 Ara 2026 gece. Taslak: ekip turundan geçer, sonra Mehmet'e gider. Mağazaya gönderme Mehmet'in ayrı "yap"ıyla.

**Neden 1.0.6+53:** iki mağazada 1.0.5 (52) yayında. `main` 53 ve 54 için planlanan işleri birlikte taşıyor; tek sürüm çıkar. Dal: Flutter `chore/release-1.0.6-53` (yalnız `pubspec` numarası).

**Dil:** `ortak/uygulamanin_sesi.md`. Yalnız aşağıdaki kapsam listesindeki maddelerden yazıldı.

## Türkçe (App Store ve Google Play)
```
Haftan artık tek sayfada, okuduğun her kelimeyle.

• Yeni haftalık sayfa: bu hafta kaç İngilizce kelime okudun, hangi hikâyeleri bitirdin, sıradaki durağın. Gelecek haftanın hedefini de sen koy.
• Yolculuk kartındaki zil: yeni hikâyen açılınca hatırlatalım, saatini sen seç.
• Kazandığın eşyalar bir hediye kutusundan çıkıyor; gözlüğü, atkıyı ve içeceğini ayrı ayrı tak.
• Okurken ekran, son dokunuştan 10 dakika sonrasına kadar açık kalır.
• Yarıda bıraktığın hikâye, kaldığın sayfadan devam eder.
• Okuyucuda, defterde ve bildirimlerde birçok düzeltme.

İyi okumalar!
```

## İngilizce
```
Your week on one page, with every word you read.

• A new weekly page: how many English words you read this week, the stories you finished and your next stop. Set next week's goal yourself.
• A bell on your journey card: we'll remind you when your next story opens, at the time you choose.
• Earned items now come in a gift box; wear your glasses, scarf and drink separately.
• While you read, the screen stays on until 10 minutes after your last touch.
• A story you leave halfway picks up on the page where you stopped.
• Many fixes in the reader, the notebook and notifications.

Happy reading!
```

**Arka planda dinleme (#48) bu sürüme girerse** ilk maddenin altına eklenir: "• Ekranı kilitlesen de hikâyeyi dinlemeye devam et; kilit ekranından duraklat." / "• Keep listening with your screen locked, and pause from the lock screen." Girmesi Mehmet'in iPhone denemesine ve Android derlemesine bağlı.

**Bilerek yazılmayanlar:** kahve (ekip kararı 22:45: resim yok, söz verilmez), deneme sonu ekranı ve pazarlama izni (satış ve izin ekranı, yenilik olarak sunulmaz), onboarding'deki okunan kelime sayısı (yeni okur zaten görür), admin notları (sunucu).

## Kapsam listesi: 1.0.5 (52) → `main` (ce8f6e40)

52, `main`'den #23'ten sonra (06fd9bb8) ayrıldı; arada yalnız numara commit'i var. Aşağıdakilerin hepsi 52'de yok.

| PR | Ne | Cihazda denendi mi |
|---|---|---|
| #24 | Satın alma makbuzu tek doğrulamada (çift istek yok) | Hayır (birim test) |
| #25 | Kutlama dinleyicisi sızıntısı kapatıldı | Hayır (birim test) |
| #26 | Okuma ilerlemesi okuyucunun kendi sayfa sayısından | Hayır (birim test) |
| #27 | Quiz ve kelime serisi artışı da kutlanır | Mehmet'in telefonu, GEÇTİ |
| #28 | Quiz sonrası seviye çubuğu anında; kurulan hatırlatma hatırlanır | Mehmet'in telefonu, GEÇTİ |
| #29 | Paragraf ortası sayfa başlangıçları gövdede | Mehmet'in telefonu, GEÇTİ |
| #30 | Ücretsiz sınırı aşan kelime yalnız telefona kaydedilmez | Hayır (birim test) |
| #31 | "Neden bıraktın" şeridi kaldırıldı | Hayır |
| #32 | Yalnız telefonda kalan kelimeler bir kez yüklenir | Hayır (birim test) |
| #33 | Eşyalar hediye kutusundan, her biri seçimle takılır | Telefona kuruldu (63bb32ec), kutu sürprizi hatası #38 ile düzeltildi |
| #35 | Ekran son dokunuştan/sesten 10 dk açık | Android emülatör GEÇTİ (18 Ara) |
| #39 | İlk kayıttan önce çıkınca yer kaydedilir | Android emülatör GEÇTİ |
| #40 | İlk rütbeye ilerleme %0 görünmüyor | Telefona kuruldu, ayrı deneme kaydı yok |
| #41 | Gece bitirene ilk hatırlatma 21:00 | Hayır (birim test) |
| #42 | Yeni haftalık sayfa + haftalık hedef | Telefona kuruldu; Mehmet tasarımı gördü |
| #43 | Onboarding: ayda ~7.200 kelime okursun | Telefona kuruldu (bu gece), henüz denenmedi |
| #44 | Yolculuk zili, saat değiştirme | Telefona kuruldu (bu gece), henüz denenmedi; ayar ekranını açan yerel kod ilk kez bu derlemede |
| #45 | İki kutu art arda; kahve ve içecek seçimi | Telefona kuruldu (bu gece), henüz denenmedi; kahve resmi ekipten bekleniyor |
| #46 | Deneme sonu ekranı, pazarlama izni | Telefona kuruldu (bu gece), henüz denenmedi; aydınlatma metni ekipten bekleniyor |
| #47 | Haftalık: ana sayfada hedef şeridi, Pazar 19:00 bildirimi, Premium cümlesi, "okudu ama bitirmedi" şablonu, kapak düzeltmesi | Telefona kuruldu (bu gece), henüz denenmedi |

**Sunucu (canlıda, 18 Ara 22:26):** DailyEnglish #79 (arka plan dinleme tavanı), #80 (admin Notlar), #81 (kahve, içecek), #82 (deneme sonu, izin), #83 (haftalık kalanlar). Railway SUCCESS, 5 migration uygulandı.

**Testler:** uygulama tam takım 1670 geçti (bütün PR'lar birleşik), sunucu tam takım 2304 geçti. GitHub Actions çalışmıyor; ikisi de yerelde.

## Yayından önce açık kalanlar
- Kahve resmi (`assets/avatars/kahve.webp`): gelmezse kahve hiçbir şey çizmez, çökme yok.
- Pazarlama izni aydınlatma metni: sunucuda `wwwroot/legal/marketing-consent.html`. Gelmezse deneme sonu ekranındaki bağlantı hata verir.
- Mağaza görselleri (ekip kararı C: sürüm beklemez).
- Yayın günü: `VocabularyRestore__RejectionsBeforeUtc` (Railway), Mehmet'in "yap"ıyla.

## Gönderim (18 Ara gece, Mehmet: "teste gerek yok direkt birleştir, sürüm çıkalım")
- #49 (izin kutusu gizli) ve #50 (seviye belgesi yalnız hesapla) `main`'e birleşti; Mehmet'in sözüyle ayrıca tam test çalıştırılmadı (yalnız hedefli testler).
- Sürüm dalı `chore/release-1.0.6-53` = `main` + numara (405aa0e1).
- **iOS:** 1.0.6 (53) yüklendi, Türkçe "Yenilikler" yukarıdaki metin, **incelemeye gönderildi** (WAITING_FOR_REVIEW). Onaylanınca otomatik yayın (1.0.5 gibi).
- **#48 arka planda dinleme bu sürümde YOK:** iPhone denemesi geçti (Mehmet), Android derlemesi sürüm anına kadar bitmedi; ekip kararı 4 gereği sürüm onsuz çıktı. Nottaki satır eklenmedi. Sonraki sürüm.
- **Android:** AAB derleniyor; Play'e yükleme Mehmet'in sürüklemesiyle. Play metni (500 sınırı, 482 karakter):
```
Haftan artık tek sayfada, okuduğun her kelimeyle.

• Yeni haftalık sayfa: bu hafta kaç İngilizce kelime okudun, hangi hikâyeleri bitirdin, sıradaki durağın ve gelecek haftanın hedefi.
• Yolculuk kartında zil: yeni hikâyen açılınca hatırlatalım.
• Eşyalar hediye kutusundan çıkıyor; gözlüğü, atkıyı ve içeceğini ayrı tak.
• Okurken ekran, son dokunuştan 10 dakika sonrasına kadar açık kalır.
• Yarıda bıraktığın hikâye, kaldığın sayfadan devam eder.
• Birçok düzeltme.

İyi okumalar!
```

- **Android:** 1.0.6 (53) AAB Play üretimine yüklendi ve **incelemeye gönderildi** (Mehmet, 18 Ara gece). Yönetilen yayınlama açık: onaydan sonra "Yayınla" gerekir.
- Sonraki sürüm: #48 arka planda dinleme (Android derlemesi + Play ön plan servisi beyanı), hesap silinince izin kayıtlarını saklama (sunucu, migration).
