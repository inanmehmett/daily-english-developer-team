# 16: Bildirimden açılan ekranın ana sayfaya dönmesi düzeltildi (25 Ara 2026)

**Dal:** `fix/notification-cold-start-target`, taban `chore/release-1.0.7-54`. PR açık, birleştirme ve sürüm Mehmet'in "yap"ıyla.

## (a) Yeniden üretme
Cihazda yapılmadı (kapalı uygulamaya bildirim göndermek gerçek push ister). Bunun yerine hata bir widget testinde canlandırıldı: splash'in `pushReplacementNamed('/home')` çağrısından önce açılan quiz rotası siliniyor. Düzeltmeden önceki kodda bu sıra quiz'i siliyordu, rapor `2026-12-24_bildirim_soguk_acilis_hatasi.md`.

## (b) Düzeltme
- `lib/core/navigation/app_navigator.dart`: `navigateFromNotification` kabuk hazır değilse hedefi bekletir. `onAppShellShown()` kapıyı açar; bekleyen hedef bir kez açılır, sonraki çağrılar bir şey yapmaz. Hikâye açıcısı aynı kapıdan geçer.
- `lib/main.dart`: `AppShell.initState` ilk kareden sonra `onAppShellShown()` çağırır.
- Splash'in yolları değişmedi. Giriş, onboarding ya da ödeme ekranına düşen kullanıcıda hedef kabuk açılana kadar bekler.
- "Güncelleme" bildirimi mağazayı açtığı için kapıya takılmaz.

## (c) Test
`test/notification_cold_start_gate_test.dart`, 4 test:
- splash bitmeden gelen quiz hedefi açık kalır, geri tuşu ana sayfaya döner;
- hikâye hedefi kabuktan sonra yalnız bir kez açılır;
- arka plandan dokunma hedefi hemen açar;
- bildirim yoksa kabuk bir şey açmaz.

Eski hikâye testleri kapı açık başlayacak şekilde güncellendi. Flutter testlerinin tamamı: bkz. kuyruk satırı.

## (d) Dokunduktan sonra 10 dakikada hedefteki iş (25 Kas – 25 Ara, yalnız müşteri)

| Bildirim | Platform | Dokunma | Kişi | 10 dk'da quiz başladı | 10 dk'da okuma başladı |
|---|---|---|---|---|---|
| Günün quizi | Android | 6 | 5 | 6 | 4 |
| Günün quizi | iOS | 8 | 4 | 6 | 3 |
| Diğer | Android | 45 | 9 | 26 | 29 |
| Diğer | iOS | 25 | 14 | 3 | 11 |

- Hikâye kimliği taşıyan bildirime dokunma **0**. Hikâye kapağı yolunun etkisi bu veriden ölçülemiyor.
- Quiz dokunmalarının 12/14'ünde quiz 10 dakikada başlamış. Soğuk ve sıcak açılış olaylarda ayrılmıyor; hatadan sonra kullanıcı quiz'i elle de açmış olabilir. 14 dokunma tek veri kümesi, **hipotez**.
- Kaynak: `UserEvents` (`push_opened`, `user_action.daily_quiz_started`, `reading_started`), `PushNotificationLogs.ReadingTextId`.

## Kapsam dışı, not
Yerel bildirimlerde (günlük hatırlatma, "Yarın hatırlat") soğuk açılış dokunuşu hiç yönlendirilmiyor: `NotificationService` `getNotificationAppLaunchDetails()` sonucundan yalnız `LaunchOrigin` işaretliyor. Bu bildirimlerin çoğu zaten ana sayfaya gidiyor; ayrı iş olarak önerilir.
