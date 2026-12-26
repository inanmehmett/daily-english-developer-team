# 40 · Geri gelip okumadan çıkan okur (26 Ara 2026, editör, salt okuma)

Kaynak: canlı veritabanı salt okuma, Crashlytics dSYM sayfası, Mac'teki Xcode arşivleri, Flutter kodu. Müşteri hesapları, kimlik yok. Dönem 20–26 Ara, TR saati.

## Sonuç önce

1. **Açılışta ödeme ekranı her 7 günde bir, okumadan önce çıkıyor.** `splash_screen.dart:344` her soğuk açılışta `PremiumGate.checkAndShow`'u varsayılan "onboarding" tetiğiyle çağırıyor; `OnboardingPaywallPage.shouldShow` son gösterimden 7 gün geçtiyse tam ekran ödeme sayfasını açıyor. Bu, tam olarak ara verip geri dönen okura denk geliyor. Son 7 günde 1 gün gelen 55 eski okurun 33'ü bu ekranı açılışın 3. saniyesinde gördü.
2. **38(e) düzeltmesi:** uzun okurların "son ödeme ekranı yeri: onboarding" dediğimiz şey büyük ölçüde onboarding değil, bu açılış ekranı. Son 7 günde gelen 56 uzun ödemeyen okurun 51'inde son görülen ödeme ekranı bu; 42'si son 7 günde gördü. Uzun okurun gördüğü neredeyse tek teklif bu.
3. **Ama okuyanla okumayanı ayıran tek şey bu değil.** Okuyanların da 16/24'ü aynı ekranı gördü ve okudu. Okumayanların yarısı (16/31) ana sayfaya bakıp 10 saniye içinde çıkıyor; ekran ya da hata görmeden.
4. **Açılışta avatar seçimi** okumayan 7 kişide, okuyan 10 kişide çıktı. 39 (#57) bu yolu kaldırdı.
5. **Teknik engel yok.** 401 yok, 5xx yok; 403 yalnız kilitli hikâye isteğinde (okumayan 2, okuyan 7). Ertesi gün yeni okurda ana sayfa kartı 1 sn'de geliyor (iOS 52+ ve 50 aynı).
6. **dSYM:** eksik 3 dSYM'den yalnız 52'ninki (`480BD674…`, 1 çökme) Mac'te, `~/Library/Developer/Xcode/Archives/2026-12-12/Runner 2.xcarchive`. 50 (`7ED98108…`, 2 çökme) ve 53 (`C1328A7E…`, 3 çökme) arşivleri Mac'te yok; o 5 çökme okunamaz. Yükleme Mehmet'in izniyle.

## (a) Okumadan çıkan 31 kişi

"Okudu" burada: o gün hikâye açtı ya da okuma süresi > 0. Bu tanımla 55'in 24'ü okudu, 31'i okumadı (38(b)'de 19/36; orada bitiş/süre sayılmıştı). Fark tanımdan.

| Ne oldu | Kişi | Açılışta ödeme ekranı |
|---|---|---|
| Ana sayfaya bakıp ≤10 sn'de çıktı | 16 | 6 |
| İstemci olayı hiç yok (yalnız sunucu isteği) | 6 | 5 |
| Açılışta avatar seçimi | 6 | 4 |
| Günün quizine girdi (okumadı ama kayıp değil) | 2 | 1 |
| Seviye testine girdi | 1 | 1 |

- Platform: iOS 17, Android 14. Sürüm: 53 14, 52 6, 50 2, bilinmiyor 9 (istemci olayı yok).
- Nereden geldi: **ölçülemiyor.** `app_open` olayı yalnız `cold_start` taşıyor; bildirimden mi simgeden mi açıldığı yazılmıyor (`LaunchOrigin.fromNotification` istemcide var, olaya eklenmiyor). Bildirime dokunma (`push_opened`) 0; o gün bildirim gönderilen 7 kişi.
- Ortanca kalış: 2 sn (olayı olanlarda).
- Kilitli içerik: 2 kişide 403 (`ApiReadingTexts`).
- 6 kişinin hiç istemci olayı yok ama sunucu isteği ve 5'inde ödeme ekranı kaydı var: ödeme ekranında uygulamayı kapatanların istemci olayları gönderilmeden kalmış olabilir (olaylar toplu gönderiliyor). Hipotez.

## (b) Okuyan 24 kişiyle yan yana

| | Okumayan (31) | Okuyan (24) |
|---|---|---|
| Açılışta ödeme ekranı | 17 (%55) | 16 (%67) |
| Açılışta avatar | 7 | 10 |
| Ortanca kalış | 2 sn | 8 dk |
| Ortanca sunucu isteği | 29 | 95 |
| 401 / 5xx | 0 / 0 | 0 / 0 |
| Sürüm 53 | 14 | 18 |

İlk ekranda belirgin fark yok: iki grup da aynı ekranları görüyor. Okumayanı ayıran, ana sayfada hiçbir şeye dokunmadan çıkması. Ödeme ekranı ve avatar, okumaya gelen okurun önüne iki ekran koyuyor; okuyanlar bunları geçiyor, okumayanların bir kısmı orada bırakıyor olabilir. Bunu ayırmak için ekran kapanışı (kapat/arka plana at) ile çıkış arasındaki süre gerekli; şu an ölçülmüyor.

## (c) Ertesi gün ilk açılış (ilk gün hikâye bitirenler, 5–24 Ara)

| Grup | Kişi | Ertesi gün geldi | Kart ortanca | Okumaya başladı | 401 / hata | Açılışta ödeme |
|---|---|---|---|---|---|---|
| iOS 50 | 52 | 20 | 1 sn | 12 | 0 / 1 | 0 |
| iOS 52+ | 21 | 3 | 1 sn | 3 | 0 / 0 | 0 |
| Android 50 | 24 | 8 | 1 sn | 3 | 0 / 0 | 0 |
| Android 52+ | 20 | 5 | 1 sn | 4 | 0 / 0 | 0 |

Gelen hızlı açılıyor ve okuyor; yeniden giriş isteyen yok. iOS 52+'nın sorunu açılışta değil, gelmemesinde. Ertesi gün açılışta ödeme ekranı yok (onboarding'de gösterildiği için 7 günlük kural engelliyor; ilk kez 7. günde çıkar).

## (d) dSYM ve 6 çökme

| Sürüm | Eksik UUID | Çökme | Mac'te |
|---|---|---|---|
| 1.0.4 (50) | 7ED98108-81FF-3A31-AE7F-1349EEE15D6A | 2 | yok |
| 1.0.5 (52) | 480BD674-C33F-39B5-8950-4B364B1B57A3 | 1 | var (Runner.app.dSYM, Runner 2.xcarchive) |
| 1.0.6 (53) | C1328A7E-9142-386E-BD20-949DE83CF869 | 3 | yok |

52 için: `ios/Pods/FirebaseCrashlytics/upload-symbols` ile yüklenebilir; **Mehmet'in izniyle**. 1.0.7 arşivi Xcode'dan alınırsa dSYM'ler arşivde kalır; yayın sonrası yükleme adımı eklenmeli.

## (e) Ödememiş, son 7 günde gelen uzun okur

4+ hikâye ya da 4+ gün, ödememiş, son görülme 20 Ara ve sonrası: 56 kişi (38'deki 64 farklı gün sınırıyla sayılmıştı).

- Son gördüğü ödeme ekranı: açılış ekranı ("onboarding" etiketli) 51, kilitli yolculuk 1, kilitli içerik 1, profil 1, highEngagement 1, hiç 1.
- Ne zaman: son 7 gün 42, 7–13 gün 9, 14–29 gün 4.
- Kişi başı ortanca 2 gösterim; satın almaya basıp tamamlamayan 11.
- iOS 32, Android 24.

Ekip kararına girdi: uzun okura teklif bugün yalnız açılışta, okumadan önce çıkıyor; okurken (bitiş, 3. metin kartı, kilit) neredeyse hiç görülmüyor.

## Ekibe SORU

SORU: açılıştaki 7 günlük ödeme ekranı (`splash_screen.dart:344`) geri gelen okurun önüne okumadan önce ekran koyuyor; 39'daki "açılışta ekran yok" kuralıyla çelişiyor. Kaldırılsın mı, yoksa ilk okuma bitişinden sonraya mı taşınsın (oturumun tek satış hakkıyla, ana sayfa dönüşünde)? Satış etkisi: son ödeyenlerin ilk gün satışları onboarding sonundaki ekrandan; açılış ekranından gelen satış ayrı sayılmadı, istenirse sayarım.

SORU: `app_open`'a açılış kaynağı (bildirim/simge/link) eklensin mi? 40(a)'nın "nereden geldi" sorusu bunsuz cevaplanamıyor. Küçük kod işi, ayrı madde.

Veri noktası: (a)/(b) tek hafta, 55 kişi; hipotez.
