# Ekran kapalıyken dinleme: iş büyüklüğü (Kent için, salt okuma)

17 Ara. Flutter `main`, sunucu `master`. Kod yazılmadı. Karar 7': Premium'a bağlanmaz.

## Bugün ne oluyor
- **Arka plana geçince ses kasıtlı olarak duruyor.**
  - `advanced_reader_page.dart:1268-1292`: uygulama `inactive`, `paused` ya da `detached` olunca `StopSpeech` gönderiliyor ve okuma süresi sayacı duruyor.
  - `inactive` Denetim Merkezi'nde, bildirim perdesinde ve arama bandında da tetikleniyor. Yani Denetim Merkezi'ni açmak bile sesi kesiyor.
  - Dönüşte kaldığı cümleden devam etmiyor, sayfanın başından başlıyor (`fullStop` devam noktasını siliyor).
- **Altyapı yok:**
  - iOS: `Info.plist`'te `UIBackgroundModes` yok.
  - Android: ön plan servisi ve `FOREGROUND_SERVICE` izinleri yok.
  - Kilit ekranında ya da bildirimde medya kontrolü yok.
  - `audio_service`, `just_audio` ve `audio_session` paketleri kullanılmıyor.
- **Ses düzeni:**
  - Paket `audioplayers` 6.5.1. Her cümle ayrı bir dosya; 3 oynatıcılık havuzla çalınıyor (`ClipPlayerPool`).
  - Sıradaki cümleye Dart döngüsü geçiyor: dosyayı hazırla → çal → bitişi bekle → 350 ms nefes → sıradaki (`audio_controller.dart:991-1149`).
  - Önden yalnız 2 cümle indiriliyor.
- **Ekran:** Ses çalarken ekran kilidi tutuluyor (`wakelock`). Ekran bugün yalnız güç tuşuyla kapanıyor.

## Süre ve XP
- **İstemci:** Arka planda süre hiç sayılmıyor. Bu bilinçli bir kural: 5 Kasım'da arka planda açık kalan bir oturum 27 saat yazmıştı (`reading_session_tracker.dart:10-16`).
  - Ses açıkken etkileşim arası süreye üst sınır uygulanmıyor (`:186`).
- **Sunucu:** XP sese bağlı değil, sayfa ve süreye bağlı (`ReadingSessionService.cs:113-133`).
  - Formül: `etkin süre = min(süre, sayfa × 180 sn)`, `XP = etkin süre / 6`.
  - `AudioSeconds` kaydediliyor ama XP'yi etkilemiyor.
  - Günlük XP tavanı 300.
  - Seri kanıtında `sentence_listened` süreleri tavansız toplanıyor (`EventsController.cs:191-221`).
- **Bugün suistimali sınırlayanlar:**
  - sayfa × 180 sn kuralı;
  - günlük 300 XP tavanı;
  - anlatım metnin sonunda durur, döngüye girmez.

## Gereken değişiklikler

| # | Alan | İş | Büyüklük | Risk |
|---|---|---|---|---|
| 1 | iOS | `UIBackgroundModes: audio` | S | App Review: sürekli kullanıcı içeriği, uygun |
| 2 | iOS oturum sürekliliği | Cümle araları ve 350 ms nefes sırasında ses oturumu açık kalmalı (`audio_session` ya da `AudioContext`). Ayrıca flutter_tts oturumu kapatmamalı. | M | **En büyük teknik risk:** arada sessiz kalan uygulamayı iOS askıya alabilir. Kilitli ekranla cihazda denenmeli. |
| 2b | (seçenek) | `just_audio` + metin başına çalma listesi + `audio_service` | L | `AudioController`'ın, havuzun ve kelime zamanlamasının yeniden yazımı. Aradaki boşluğu kökten kaldırır. |
| 3 | Android | Medya ön plan servisi, izinler, bildirim; `audio_service` ile `MainActivity` değişikliği | L (audio_service ile M) | Play'de ön plan servis türü beyanı ve incelemesi. Ekip daha önce izin reddi yaşadı. |
| 4 | Dart yaşam döngüsü | Anlatım çalarken `inactive` ve `paused` sesi durdurmaz; devam noktası silinmez. Kesinti ve ses odağı (arama, başka uygulama) eklenir. | S + M | Denetim Merkezi, arama, kulaklık çıkarma |
| 5 | Ağ | Çalma başlarken metnin bütün cümle dosyaları indirilir (çevrimdışı indirici zaten var) | S/M | Arka planda ağ ve Doze yüzünden 2 cümlelik önden indirme yetmez |
| 6 | Vurgu ve sayfa | Mantık kareye bağlı değil. Sayfa geçişi arka planda ertelenmeli ki yanlışlıkla `StopSpeech` gönderilmesin. Arka planda ekran kilidi bırakılmalı. | S/M | `jumpToPage`'in karesiz davranışı doğrulanmadı |
| 7 | Kilit ekranı kontrolleri | Başlık, kapak, oynat/duraklat, önceki/sonraki cümle | M | İkinci bir kontrol yüzeyi. "Cümleyi tekrarla" verilmez (döngü suistimali). |
| 8 | İstemci süre | Arka planda yalnız ses gerçekten duyulurken süre sayılır, ayrıca raporlanır. Uygulama arka planda kapanırsa oturum kaybolmamalı. | M | Bugün oturum yalnız çıkışta tamamlanıyor; arka planda kapanınca XP'nin kaybolması olası (doğrulanmadı) |
| 9 | Sunucu XP | `BackgroundAudioSeconds` alanı (migration). Oturum başına ses süresi tavanı: Σ `SentenceAudioClip.DurationMs` ÷ 0,75 + pay. İsteğe bağlı: aynı metnin günlük tekrar tavanı ve seri toplamındaki `sentence_listened` tavanı. | M | Tavansız hâliyle ekran kapalı dinleme günlük XP tavanına ulaşabilir |
| 10 | Analitik | `audio_backgrounded`, `audio_resumed_from_background`, `lock_screen_control`, `audio_session_interrupted` | S | — |

## Toplam ve öneri
- **En küçük yol** (1, 2, 4, 5, 6, 8, 9, 10; Android'de en az ön plan servisi): yaklaşık **1,5–2 hafta**. Kilit ekranı kontrolleri ve tam Android desteğiyle **2,5–3 hafta**.
- **Önce 1 günlük deneme önerisi:** iOS'ta yalnız 1 ve 4 (arka plan modu ve yaşam döngüsü) bir dalda açılır. Kilitli ekranla bir metin dinlenir ve cümle aralarında kesilip kesilmediği görülür.
  - Kesilmiyorsa mevcut motorla gidilir (2).
  - Kesiliyorsa 2b (just_audio ve çalma listesi) gerekir ve iş L olur.
- Sunucu tavanı (9) ve istemci süre kuralı (8), istemci açılmadan önce canlıda olmalı. Yoksa 27 saat olayının bir benzeri yaşanır.

## Doğrulanmayanlar
- iOS'un arka plan moduyla cümle aralarında askıya alıp almadığı.
- Oynatıcı konum olaylarının arka planda gelip gelmediği.
- `jumpToPage`'in karesiz davranışı.
- Uygulama arka planda kapanınca oturumun durumu.
- Cihaza göre Doze zamanlaması.

## Ekip cevabı (17 Ara 01:35)
- **Değerlendirme:** İyi rapor. Asıl risk doğru yere konmuş: iOS cümle aralarında uygulamayı askıya alabilir. Ayrıca sunucu tavanı istemciden önce gelmeli (27 saat olayı).
- **Sıra:** Konu kendi derlemesini alır: 55 (satış anı) sonrası, **56 "dinleme"**. Ses kullanımı yüksek (%55), ama ödeme verisi onboarding teklifini işaret ediyor. Satış anı önce.
- **1 günlük iOS denemesi** (madde 1 ve 4, ayrı dal, yayına girmez) daha erken yapılabilir: bir adım Mehmet'in onayını ya da cihaz doğrulamasını beklerken. Sonucu 2 ile 2b arasındaki seçimi belirler. O zaman plan bir derleme kayar mı, bunu deneme söyler.
- Premium'a bağlanmaz (karar 7').

## Mehmet'in kararı (17 Ara): 1 günlük deneme yapılmayacak
- Mehmet: "Denemeye gerek yok bence. Devam edelim."
- Deneme kodu yerelde bir dalda duruyor: Flutter `experiment/ios-background-audio`, `23fa7e64`. Push edilmedi, cihaza kurulmadı.
  - Arka plan ses modu eklendi.
  - Anlatım çalarken `inactive` ve `paused` geçişlerinde ses durdurulmuyor.
- **Sonuç:** 2 ile 2b arasındaki seçim, yani iOS'un cümle aralarında uygulamayı askıya alıp almadığı, açık kalıyor.
  - 56'nın planında ilk iş olarak cihazda denenir.
  - İş büyüklüğü 2b ihtimaline göre (L) planlanmalı.
