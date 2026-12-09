# Kendi analitiğimiz ile Firebase farkı (9 Ara 2026)

**İsteyen:** Mehmet, 9 Ara 19:59. **Hazırlayan:** Nate Gümüş (veri), Charles Kızılağaç (ölçme); kod okuması Kent Bekçi.
**Dönem:** 11 Kas – 8 Ara. **Kaynaklar:** yönetim paneli `/api/AdminAnalytics/{stats,events,paywall/funnel,retention/kpis}` ve aynı paneldeki Firebase (GA4) özeti `/firebase`.

## Sonuç
1. **Kendi sistemimiz olayların yaklaşık %20–25'ini kaybediyor.** Firebase kaybetmiyor. Sebep kodda bulundu (aşağıda).
2. **Oranlar bozulmuyor.** Başlayan → bitiren oranı iki sistemde aynı (olay bazında %75 ve %75, kişi bazında %64 ve %62). Raporlarımızdaki oran yorumları (bitirme, ilk gün bitirme → dönüş) geçerli. **Mutlak sayılar ise %20–25 düşük.**
3. **Satın alma sayılarına ikisi de güvenilmez:** biri 38, öteki 34 kişi diyor, gerçek ücretli müşteri yaklaşık 13. Gerçek satış yalnız mağazadan ve abonelik kayıtlarından okunur.

## Karşılaştırma
| Ölçü | Firebase | Bizim sistem | Fark |
|---|---|---|---|
| Yeni kullanıcı | 632 (`first_open`) | 535 yeni hesap | −15% |
| Aktif kullanıcı | 793 | 578 | −27% |
| Okuma başlatan (kişi / olay) | 457 / 1.864 | 411 / 1.453 | −10% / −22% |
| Okuma bitiren (kişi / olay) | 294 / 1.395 | 253 / 1.097 | −14% / −21% |
| Kelime bakma (olay) | 19.718 | 17.659 | −10% |
| Ödeme ekranı (kişi / olay) | 429 / 673 | 423 / 633 | −1% / −6% |
| Satın alma tamamlandı (kişi / olay) | 38 / 62 | 34 / 48 | ikisi de gerçek satıştan yüksek |
| Oturum | 1.949 | 1.342 `app_open` | tanım farkı |
| 1. gün dönüş | %21,7 (668 uygun) | %25,6 (524 uygun) | tanım farkı |
| 7. gün dönüş | %6,9 (478) | %8,8 (352) | tanım farkı |

## Farkın sebepleri

**A. Gerçek kayıp (düzeltilmeli):** `core/analytics/analytics_service.dart` ve `event_service.dart`
1. Olaylar yalnız bellekte bekliyor ve **5 dakikada bir** gönderiliyor (`_batchFlushInterval`). Diske yazılmıyor.
2. Uygulama arka plana alınınca gönderim yok. Tek gönderim `main.dart` `dispose()` içinde, kendi yorumunda "uygulama kapanmadan bitmeyebilir" yazıyor. iOS arka plandaki uygulamayı dondurup sonra kapatınca son 5 dakikanın olayları kayboluyor. Kısa oturum açıp çıkan kullanıcının olaylarının hepsi gidebilir.
3. Kuyruk 150 olayı geçince **en eski 50 olay atılıyor**. Okuma sırasında `sentence_listened` (13.000) ve `word_lookup` (17.659) hızla birikiyor; en eskisi çoğu zaman `reading_started`.
4. 429 (hız sınırı) alınca o paket hiç yeniden gönderilmiyor; 3 hatadan sonra da paket bırakılıyor.

Firebase SDK olayları cihazda saklayıp bağlantı olunca gönderiyor, bu yüzden kaybetmiyor.

**B. Tanım farkı (doğal, düzeltilmez):**
- Firebase cihaz sayıyor, biz hesap. Yeniden yükleyen ya da iki cihaz kullanan Firebase'de iki kişi.
- Firebase testçileri de sayıyor (TestFlight 13 aktif). Bizim panel müşteri kapsamında.
- Hesap onboarding sonunda açılıyor; onboarding'de bırakan, Firebase'de yeni kullanıcıdır, bizde yoktur.
- Dönüş: biz hesabın yerel gününe ve "uygulamada iz" ölçüsüne bakıyoruz, Firebase cihaza ve oturuma.
- Oturum: Firebase 30 dakika sessizlikten sonra yeni oturum sayıyor, `app_open` soğuk açılış.

**C. Satın alma olayları:** iki sistemde de deneme başlangıcı, geri yükleme ve testçi alımları "tamamlandı" sayılabiliyor. Karar ölçüsü değil.

## Neyi değiştirir?
- Önceki raporlardaki **oranlar geçerli**: bitirme, kelime bakışı, ödeme ekranı → okuma, yolculuk karşılaştırması.
- **Mutlak sayılar düşük:** "355 başladı, 213 bitirdi" gibi sayılar gerçekte yaklaşık %20–25 daha yüksek.
- Kayıp kısa oturumlarda daha olası; bu yüzden **kısa gelip giden kullanıcı bizde eksik görünüyor**. Dönüş kohortu "hiç açılmamış hesapları saymıyor", olayı kaybolan kullanıcı açılmamış görünebilir. Panel D1'imizin (%25,6) Firebase'den (%21,7) yüksek çıkmasının bir kısmı bu olabilir. **Hipotez**, düzeltmeden sonra ölçülür.
- Bildirim dönüşü ve kohortlar düzeltmeden sonra yeniden alınmalı.

## Öneri: kuyruk 48
Kod işi, ayrı dalda ve testle yapılır, yayın için "yap" beklenir.
1. Olay kuyruğu diske yazılsın; uygulama yeniden açılınca kalanlar gönderilsin.
2. Uygulama arka plana geçince (`paused` / `hidden`) hemen gönderim yapılsın.
3. Taşmada önemli olaylar atılmasın: okuma, quiz, ödeme ekranı, satın alma, yolculuk, `app_open`. Önce `sentence_listened` ve `reading_active` atılsın.
4. 429 ve ağ hatasında paket diske dönsün, kaybolmasın.
5. **Doğrulama:** yayından 2 hafta sonra aynı tablo yeniden çıkarılsın. Okuma olaylarında bizim sayı ÷ Firebase en az %95 olmalı.
