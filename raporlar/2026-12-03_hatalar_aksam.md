# #hatalar, 3 Ara 2026 akşam · tanı

Kaynak: Slack #hatalar, admin panel Abonelikler sayfası (23:3x), backend kodu (`DailyEnglish`, yerel kopya).

| Saat | Hata | Neden | Kullanıcıya etkisi | İş |
|---|---|---|---|---|
| 11:26 | Apple SUBSCRIBED, ID 31d85237… | Bildirim makbuzdan önce geldi (kayıt 45, 11:26) | Yok; kayıt 45 denemede, erişim var | PR #35 ("yap" bekliyor) |
| 20:42 | Google Type 4 (SUBSCRIPTION_PURCHASED), ID 22703349830516789 | Aynı yarış, Google tarafı: bildirim 20:42, kayıt 46 20:43. `HandleGooglePurchaseAsync` abonelik yoksa `false` | Yok; kayıt 46 (Android, yıllık deneme) erişimi var, bitiş 10.12.2026 | Kuyruk 40.1 |
| 22:36 | Antiforgery: key {e912d2f5…} not found in the key ring | Data Protection anahtarları kalıcı değil; sunucu yeniden başlayınca eski çerez çözülemiyor | Yok sayılır: istek düşmüyor, yeni belirteç üretiliyor. Uygulama oturumları OpenIddict sertifikasıyla, etkilenmez | Kuyruk 40.2 (düşük) |

Veri noktası: Google yarışı 1 kez görüldü (ilk Android denemelerinden biri); Apple'da 17/17. Hipotez değil, kodla doğrulandı.
