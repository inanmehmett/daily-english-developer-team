# Bildirimden açılan ekran bir saniye sonra ana sayfaya dönüyor (24 Ara 2026)
**Bildiren:** Mehmet, kendi telefonu, günün quizi bildirimi. **Kaynak:** kod okuması, `origin/chore/release-1.0.6-53`. Cihazda ya da simülatörde henüz yeniden üretilmedi.

## Neden
Uygulama kapalıyken bildirime dokununca iki yönlendirme yarışıyor:
1. `FcmService._completeSetup` → `getInitialMessage()` → `navigateFromNotification` → `navigator.pushNamed('/daily-quiz')`. Bu anda altta hâlâ `SplashScreen` var.
2. Splash işini bitirince (en az 1,2 sn gösterim + çıkış) `main.dart` `onComplete`: `Navigator.of(context).pushReplacementNamed('/home')`.

`pushReplacement` çağıran sayfayı değil, **en üstteki rotayı** değiştirir. En üstte artık quiz var; quiz gidiyor, yerine ana sayfa geliyor. Splash altta kaldığı için `mounted` denetimi de bunu durdurmuyor.

## Kapsam
- Quiz'e özgü değil: uygulama kapalıyken dokunulan ve ana sayfa dışına giden bütün sunucu bildirimleri (quiz, kelime tekrarı, haftalık özet, kariyer, Keşfet).
- **Hikâye bildirimleri de risk altında:** `NotificationStoryOpener` hikâyeyi splash bitmeden bulursa kapak sayfası aynı biçimde silinir. Katalog geç gelirse kurtulur; yani bazen olur, bazen olmaz.
- Uygulama arka planda açıkken (`onMessageOpenedApp`) splash yok, sorun beklenmez.
- `push_opened` olayı dokunmada yazılıyor. Dokunma sayıları doğru, ama dokunandan sonraki okuma/quiz sayıları bu hata yüzünden düşük olabilir (hipotez).
