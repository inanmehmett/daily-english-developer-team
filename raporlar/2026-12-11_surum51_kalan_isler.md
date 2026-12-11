# Sürüm 1.0.4+51: kalan işler (11 Ara 2026, gece)

**İsteyen:** kuyruk T00000 (Mehmet: "sürümden önce kalan iş var mı?").
**Yöntem:** salt okuma. Hiçbir şey birleştirilmedi ya da yayına alınmadı.
**Kaynaklar:**
- GitHub PR durumları (Flutter ve DailyEnglish);
- `origin/main` ve `origin/master` geçmişi;
- prod veritabanı, salt okuma (`de-prod-psql-ro`);
- `ortak/editor_kuyrugu.md` ve `raporlar/` altındaki raporlar.

**Takvim (planlama toplantısı):**
- Kod 13 Ara akşamı kesilir.
- 14 Ara cihaz denemesi.
- 15 Ara Mehmet'e "hazır" ve görüntüler.

**Kalan süre** sütunu editör tahminidir. Birleştirme ve gönderim süresi Mehmet'in "yap"ına bağlıdır.

## Özet

- **Sürüm 51'in kodu bitti.** Ana dalda olmayan iş yalnız 4 açık PR'da: #17, #18, #19, #20. Hepsi birleştirme bekliyor; kodlanmamış madde yok.
- **Sunucu tarafında sürümü bekleten iş yok.**
  - #53 canlı.
  - 53.1 ve 53.2 çalışmış.
  - Radar (#60) ve deneme kartları (#61) canlı.
- **Asıl kalan iş cihaz denemesi.**
  - Mehmet sürüm 51'i yalnız kendi telefonunda (iOS) ve #16'ya kadar denedi.
  - Android'de hiç denenmedi.
  - T12 listesinin çoğu yapılmadı.
  - Sürüm notu yazılmadı.
- **Pazar riski.**
  - 14 Ara pazar akşamki haftalık rapor bildirimi sunucu PR #58'e bağlı. #58 açık.
  - #58 pazar 19:00'dan önce canlıya çıkmazsa bu bildirim ancak 21 Ara'da denenebilir.
  - Pazar kartı uygulamada olduğu için cihaz denemesini beklemez.

## Durum tablosu

### Sunucu

| İş | Durum | Kanıt | Kalan süre |
|---|---|---|---|
| #53 olay paketleri iki kez yazılmaz | **Yapıldı, canlı** | 9 Ara'da birleşti. `ProcessedEventBatches` prod'da 1.219 satır, son kayıt 11 Ara 19:49 UTC. | 0 |
| 53.1 kayıt 54/57 yenileme düzeltmesi | **Yapıldı** | İkisi de `AutoRenew = false`. 57 son güncelleme 11 Ara 16:20 UTC. | 0 |
| 53.2 paylaşılan bildirim adresi temizliği | **Yapıldı** | Birden çok hesapta duran `FcmToken`: 0 adres, 0 hesap (önce 42 adres, 98 hesap). | 0 |
| #54 yeniden doğrulama yenilemeyi açmasın | **Yapıldı, canlı** | 9 Ara'da birleşti (`72e27cd`). | 0 |
| #48 yönetim paneli, tüm kayıtlar | **Kapandı, yerine #57** | #48 birleşmeden kapandı. Aynı iş #57 ile `master`'da (`10c5b64`). | 0 |
| `feat/subscriptions-last-activity` | **Yapıldı** | PR #56, 9 Ara'da birleşti. | 0 |
| #59 hesap silmede abonelik kayıtları kalsın | **PR açık, bilerek bekliyor** | Kural: uygulama metni (Flutter #14, birleşti) mağazada yayına çıktıktan sonra canlıya, önce migration. | Sürüm 51 mağazada yayına çıktıktan sonra ~20 dk |
| #60 kayıp radarı (51.1) | **Yapıldı, canlı** | `UserLifecycles` 716 satır, son 11 Ara 12:31 UTC. | 0 |
| #61 deneme iptal ve bitiş (52, sunucu) | **Yapıldı, canlı** | Migration `AddTrialEmailKind` prod'da. | 0 |
| #63 e-posta kodu nereye girilir (65) | **PR açık** | Sürümden bağımsız çıkabilir. | Birleştirme ve yayın ~15 dk |
| #64 Google girişinde kendi fotoğrafı korunur (63.1) | **PR açık** | Sürümden bağımsız. | Birleştirme ve yayın ~15 dk |

### Uygulama PR'ları

| PR | İş | Durum | Kalan süre |
|---|---|---|---|
| #10 | Olay kaybı (48) | **Birleşti**, 9 Ara | 0 |
| #16 | Cihaz testi düzeltmeleri, seri anları | **Birleşti**, 11 Ara | 0 |
| #17 | Seri kutlama metinleri, kart satırı | **PR açık** | Birleştirme ~10 dk |
| #18 | Canlı ateşli seri kutlaması (64). Tabanı #17. | **PR açık** | #17'den sonra ~10 dk |
| #19 | Günün quizi bitti ekranı, sürüm 51 kısmı (68) | **PR açık** | Birleştirme ~10 dk |
| #20 | E-posta yükseltmesinden sonra kod ekranı (65) | **PR açık** | Birleştirme ~10 dk |
| #21 | Günün quizi bitti ekranı, sürüm 52 kısmı (68). Tabanı #19. | **PR açık, sürüm 52'ye** | Bu sürümde yok |

### Kod maddeleri

| Madde | Durum | Nerede |
|---|---|---|
| 46.3 seri görünürlüğü (1. gün, şerit, kutlama) | **Yapıldı.** 62/64 düzeltmeleri #17 ve #18'de açık. | #11, #12, #16 birleşti. |
| 46.4 haftalık rapor ve ilerleme görseli | **Yapıldı (uygulama).** Pazar bildirimi sunucuda, #58 açık. | `80de67c5` (#11) |
| 46.5 ödeme noktaları (3. metin kartı, ilk gün orta tetik) | **Yapıldı** | `f02f2c4a` (#11) |
| 46.6 bildirim metinleri, günde tek bildirim | **PR açık (sunucu #58).** Sürüme bağlı değil. | #58; 66/67 aynı PR'da |
| 47.2 tek seri (quiz) | **Yapıldı** | `0f3441f8` (#11) |
| 47.3 quiz görsel yenileme | **Yapıldı** | `0f3441f8` (#11), `3f631079` (#16) |
| 51, sürüm 51 kısmı: olaylar, ilk bitişte hatırlatma, "Neden bıraktın?" | **Yapıldı** | #13 (`f9af3c19`, `cfe10a82`) |
| 52, sürüm 51 kısmı: iptal nedeni, "açık" ve "bitti" kartları | **Yapıldı** | #15 |
| 68, sürüm 51 kısmı | **PR açık** | #19 |
| 65 e-posta doğrulama ekranı | **PR açık** | Uygulama #20, sunucu #63 |

**68 notu:** iki madde bilerek yapılmadı.
- Madde 1, "Quiz serisi" adı: ekrandaki "1 günlük seri" sunucunun okuma ve quiz ortak serisi, yalnız quiz serisi değil. Ad değişirse yanlış olur.
- Madde 11, sunucuda ayrı quiz serisi: aynı sebeple yapılmadı.
- Ekip isterse sürüm 52'de ayrıca konuşulur.

### Yayın öncesi taban

| Taban | Durum | Nerede |
|---|---|---|
| 46.2 seri başlangıç değerleri | **Alındı**, 9 Ara | `raporlar/2026-12-10_seri_baslangic_degerleri_46.md` |
| 47.1 quiz ekranları, önce | **Alındı**, 10 Ara: 10 ekran, açık ve koyu | `raporlar/2026-12-10_surum51_gorseller/once/` |
| Quiz ve seri ekranları, sonra | **Eksik.** `sonra/` altında yalnız 5 ekran var, #16'dan önceki hâlleriyle. 64'ün görüntüleri Mehmet'in masaüstünde (`Seri_ekranlari/K64`). | #17–#20 birleştikten sonra simülatörde bir tur, ~45 dk |

### T12: cihaz denemesi ve sürüm notu

| Kontrol | iOS | Android | Kalan süre |
|---|---|---|---|
| Seri: 1. gün, şerit, quiz ile artış, her yerde aynı sayı, kutlama | Kısmen. Mehmet'in telefonu, #16 ve 64 kurulumu. | **Denenmedi** | Birleşmiş `main` ile iki cihazda ~1 sa |
| Haftalık rapor: pazar kartı ve bildirimi, umut satırı | **Denenmedi** | **Denenmedi** | Kart ~15 dk. Bildirim için #58 canlıda olmalı. |
| 50'den 51'e güncelleme: oturum, okumaya devam, seri, defter | **Denenmedi** | **Denenmedi** | ~30 dk (mağazadaki 50'nin üstüne kurulum) |
| Onboarding, plan özeti, ödeme ekranı, sandbox deneme, bildirim izni | **Denenmedi** | **Denenmedi** | ~30 dk |
| Olay kaybı: arka plan, kapat, uçak modu, panelde tek kayıt | **Denenmedi** | **Denenmedi** | ~20 dk |
| Okuyucu düzeltmeleri (balon, çeviri, geri sarma) | **Yapıldı**: Mehmet "gayet iyi" | **Denenmedi** | ~15 dk |
| Sürüm notu (TR), derleme 51 | **Yazılmadı** | | Taslak ~30 dk; ses kuralı turuyla ~1 sa |

**Toplam:** birleştirmeden sonra iki cihazda yaklaşık 3–3,5 saat, görüntüler ve sürüm notu dahil. 14 Ara'ya sığar.

### Bildirimler (66/67): sürüme bağlı değil

| İş | Durum | Kalan süre |
|---|---|---|
| Sürüm 51 bildirimleri (46.6, 66/67): günde bir, seri, haftalık rapor, tutma grubu | **PR açık: sunucu #58 + #65 (66/67, #58'in üstünde).** Tutma grubu kaldırıldı (Mehmet'in kararı), metinler `copy_v6` ve iki varyant dönüşümü, erişim ölçümü panelde. Derleme geçti, testler çalıştırılmadı. | Kod ve test 66/67 işi bitince. Sonra birleştirme ve yayın ~30 dk. Tutma grubu sürüm 51'den 3 gün sonra başlar. |

## 13 Ara akşamı kesmesine kalmayanlar

- **Kodda kalan yok.** Sürüm 51 kapsamındaki her madde ya birleşti ya açık PR'da.
- Bilerek sürüm dışında kalanlar:
  - #21 (68'in sürüm 52 kısmı);
  - 68'in 1. ve 11. maddeleri (yukarıdaki sebep);
  - #59 (yayından sonra canlıya).
- Tarih riski olan iki iş:
  - **#58:** pazar 14 Ara 19:00'dan önce çıkmazsa haftalık rapor bildirimi bu hafta denenemez. Sürüm bunu beklemez.
  - **Android cihaz denemesi:** 14 Ara'da Android telefon yoksa T12'nin yarısı açık kalır.

## Mehmet'ten beklenen "yap"lar

1. **Flutter #17, sonra #18** birleşsin (seri kutlaması).
2. **Flutter #19 ve #20** birleşsin. #21 sürüm 52'ye kalır.
3. **Sunucu #63 ve #64** birleşsin ve canlıya çıksın. Sürümden bağımsız.
4. **Sunucu #58, ardından #65** (bildirimler ve 66/67). Pazar bildirimi denenecekse 14 Ara 19:00'dan önce.
5. **Mağazaya gönderim** (1.0.4+51), cihaz denemesi, görüntüler ve sürüm notuyla tek seferde. Planlanan tarih 15 Ara.
6. **Sunucu #59:** sürüm 51 mağazada yayına çıktıktan sonra.

Cihaz denemesi Mehmet'in telefonlarıyla yapılır; Android için bir cihaz gerekir.
