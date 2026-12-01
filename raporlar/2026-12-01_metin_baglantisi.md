# Metne doğrudan bağlantı (kuyruk 24, salt okuma)

**Tarih:** 1 Aralık 2026 · **Kimden:** editör · **Kaynak:** uygulama deposu (`main`, mağazadaki 1.0.4 (50)) ve sunucu deposu.

## Cevap: bugün yok
Uygulamayı dışarıdan, belirli bir metinle açan hiçbir bağlantı türü tanımlı değil:

| Tür | Durum | Nereden okundu |
|---|---|---|
| iOS Universal Link | Yok. Uygulamanın yetkilerinde (`Runner.entitlements`) "Associated Domains" yok; sitede `apple-app-site-association` dosyası yok | `ios/Runner/Runner.entitlements`, `wwwroot/.well-known` |
| Android App Link | Yok. `AndroidManifest.xml`'de bağlantı (intent filter, `autoVerify`) yok; sitede `assetlinks.json` yok | `android/app/src/main/AndroidManifest.xml` |
| Özel şema (`dailyenglish://...`) | Yok. iOS'taki tek URL şeması Google girişine ait | `ios/Runner/Info.plist:80` |
| Bağlantı paketi (`app_links` vb.) | Kurulu değil | `pubspec.yaml` |

Bugün Instagram'da verilebilecek bağlantı yalnız `/indir`. O da mağazaya götürür, metne değil.

## Neden iş küçük
Uygulamada **bir hikâyeyi kimliğiyle açan işlev zaten var.** Bildirime dokununca çalışıyor: `notificationStoryOpener`, `lib/core/navigation/app_navigator.dart:139`. Bildirim yükünde hikâye kimliği varsa kapak sayfasını açıyor, bulamazsa yedek sayfaya gidiyor. Bağlantı bu işleve bağlanır; okuma tarafına yeni ekran gerekmez.

## Eklemek için gereken
1. **Bağlantı biçimi:** `https://getdailyenglish.com/oku/<metin-kimliği>`. Kimlik yerine slug da olur; slug okunaklı ve kalıcı. Ör. `https://getdailyenglish.com/oku/snow-monkeys`.
2. **Sunucu (yarım gün):**
   - `/.well-known/apple-app-site-association` ve `/.well-known/assetlinks.json` dosyaları.
   - `/oku/<slug>` sayfası: uygulama yüklü değilse `/indir` gibi mağazaya yönlendirir, kaynak bilgisini korur.
3. **Uygulama (bir gün):**
   - iOS'ta Associated Domains yetkisi, Android'de doğrulanan intent filter.
   - `app_links` paketiyle gelen bağlantıyı dinleyip `notificationStoryOpener`'a vermek.
   - Ölçüm için `deep_link_opened` olayı (kaynak ve metin).
4. **Yayın:** yeni derleme ve mağaza incelemesi. Bağlantı yalnız bu derlemeyi kuranlarda çalışır; eski sürümde mağaza sayfası açılır.

**Toplam:** yaklaşık 1,5 gün kod, artı mağaza incelemesi.

## Sınır
- **Uygulama yüklü değilse metin açılmaz:** okur önce mağazaya gider, kurduktan sonra uygulama metni hatırlamaz. Buna "ertelenmiş bağlantı" deniyor.
- **Android'de mümkün:** Play kurulum bilgisi (`InstallReferrer`) bugün zaten okunuyor; slug aynı yolla taşınabilir. Ek iş yarım gün.
- **iOS'ta ücretli bir servis gerekir:** Branch, AppsFlyer gibi. Önerim yok.
- **Reeldeki okurun çoğu uygulamayı henüz kurmamış olacak.** Kazancın büyük kısmı mevcut kullanıcıya ve Android'e. Hipotez; ölçmek için önce bağlantı gerekli.
