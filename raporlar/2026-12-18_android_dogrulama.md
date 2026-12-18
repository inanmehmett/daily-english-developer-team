# Android denemesi: sürüm öncesi (18 Ara 2026, editör)

Kuyruk: "SÜRÜM ÖNCESİ KALANLAR", madde 1.

## Ortam

| | |
|---|---|
| Derleme | `main` 0575be30. Bu derleme 63bb32ec'ye ek olarak #40 (rütbe kartı yüzdesi) ve #41'i (gece biten okumanın hatırlatması 21:00'e) içeriyor. |
| Cihaz | Android 35 emülatörü (Pixel 6, arm64, 2 GB bellek) |
| Hesap | `sarah` |
| Test | `Flutter-box/integration_test/android_release_verify_test.dart` (commit edilmedi) |
| Sonuç | Testin kendisi geçti ("All tests passed"). Görüntüler `veri_2026-12-18_android/` klasöründe. |

## Sonuçlar

| Kontrol | Sonuç | Kanıt |
|---|---|---|
| Sıradaki hikâyeye geçince ekran açık kalıyor (#35) | **GEÇTİ** | Ayrıntısı aşağıda. |
| Çıkışta kaydetme: 5 sn'de sayfa çevirmeden çık → Keşfet rafı (#39) | **GEÇTİ** | `kesfet_hizli_cikis.png`: "Kaldığın yerden devam" rafında One More Story %33 görünüyor. |
| Kutu kapalıyken eşya görünmüyor (#38) | **GEÇTİ** | `kutu_gozluk_kapali.png` ve `kutu_atki_kapali.png`: yalnız kutu ve "Açmak için kutuya dokun" var; "GÖZLÜK" ve "ATKI" yazıları ekranda bulunamadı. |
| Eşyalarım'da gözlük ve atkı ayrı ayrı (#37) | **GEÇTİ (görsel)** | `esyalarim.png`: Gözlük ve Atkı ayrı anahtarlar, ikisi de açık; Çay kilitli ("İkinci yolculuğu tamamlayınca"). Sarah aşama 2'de. |

**Ekran kilidinin ayrıntısı.** Önce bir okuyucu açıldı, sonra uygulamanın kendi geçişiyle yerine sıradaki hikâye açıldı (`pushReplacement`, ardından eski okuyucu kaldırıldı). Geçişten hemen sonra telefonun kararma süresi 15 sn'ye indirildi. Ekran 80 sn boyunca hep açık kaldı (`mWakefulness=Awake`), pencerede `KEEP_SCREEN_ON` vardı ve uygulamanın kilit sayacı açıktı.

## Kesin olmayanlar

- **Kutunun kare kare görünümü emülatörde güvenilir değil.** Emülatör çok yavaştı: kare süresi 0,5–3 sn.
  - Kapalı kutuda avatar dairesi boş görünüyor. Mehmet'in telefonunda (`veri_2026-12-18_mehmet_cihaz/kutu_acilmadan_0100.png`) avatar görünüyordu, yani büyük olasılıkla görsel henüz yüklenmemişti.
  - Gözlük kutusu açıldıktan sonraki karede baykuş henüz gözlüksüz.
  - Bu ikisi hata sayılmadı. Dieter'in istediği kare kare kayıt gerçek cihazda alınmalı.
- **Eşyalarım'da anahtarlara dokunup gözlük ile atkıyı ayrı ayrı kapatmak denenmedi.** Yalnız ekran görüntüsü alındı. Bunu birim testleri kapsıyor (#37).
- **Keşfet görüntüsü:** Rafın altında "Hikâye rafına yeni hikâye gelince haber verelim mi?" penceresi açıktı. Bu, ilk açılıştaki izin sorusu; raf görünüyor.

## Not: Sarah'nın Premium durumu Android'de

- `/api/Entitlement` Android'de `isPremium=false` döndü (books=5, translations=25).
- Demo aboneliği iOS kaydı (`store-demo-sarah-2026`). Sunucu günlük hakta Sarah'yı Premium sayıyor, ama yetki ucu saymıyor.
- Sonuç: mağaza görsellerinde Sarah Android'de Premium'suz görünür. Bu, `2026-12-17_magaza_sarah_durum.md`'deki "Premium'lu mu Premium'suz mu" kararını etkiler. Hiçbir şey değiştirilmedi.

## Mac'te Android çalıştırmanın bedeli

- **İlk derleme:** Gradle önbelleği boştu. İlk derleme yaklaşık 50 dk sürdü, `~/.gradle` 1,1 GB'tan 6,6 GB'a çıktı.
- **Bellek:** Gradle ile emülatör aynı anda açıkken swap 8,6 GB'a çıktı. Boş alan 1,2 GB'a indi ve disk koruyucu ilk turu APK kurulurken durdurdu. Gradle kapanınca alan geri geldi (8,3 GB).
- **Uyku:** Mac boşta uyuyunca test de duruyor. Son tur `caffeinate` altında çalıştı.
- **Sonraki Android turları için:** hazır APK ile `flutter drive --use-application-binary` kullanılmalı, Gradle çalıştırılmamalı.
- **Ekran zaman aşımı:** Kısa zaman aşımı açılışta ayarlanmamalı. Ekran kapanınca test başlamıyor; 15 sn ayarı yalnız kontrol anında yapılmalı.

## Durum

- Emülatör `de_test_35` açık. AVD'nin veri bölümü 3 GB.
- `Flutter-box/android/app/google-services.json` kopyası ve test dosyası commit edilmedi.
