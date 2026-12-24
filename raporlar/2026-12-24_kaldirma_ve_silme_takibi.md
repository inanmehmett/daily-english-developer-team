# Uygulama kaldırma ve hesap silme takibi (24 Ara 2026, 15:20)
**Mehmet:** "Bunları takip etmeliyiz."

| Ne | Kaynak | Bugün |
|---|---|---|
| Android kaldırma | Google Analytics `app_remove`, otomatik | **28 günde 94 kullanıcı** (26 Kas – 23 Ara). Aynı sürede Android ilk açılış 209 |
| Önceki okuma | aynı, 30 Kas raporu | 59 kullanıcı / 28 gün |
| iPhone silme | App Store Connect "Deletions" (yalnız veri paylaşanlar) | **30 günde 56 silme, 145 kurulum** (23 Kas – 22 Ara; ikisi de yalnız veri paylaşanlar) |
| Hesap silme | Sunucu `AuditLogs`, `AccountDeletedEventType` (2 Eki 2026'dan beri, takma kimlikle) | kayıt VAR, kimse saymıyor; sayı editörden |

**Dikkat:** 94/209 bir "kaldırma oranı" değildir: kaldıranların bir kısmı 26 Kasım'dan önce yüklemiş olabilir, testçilerin yeniden kurmaları da içinde. 59'dan 94'e çıkış da indirme artışıyla birlikte okunmalı. 1 veri noktası.
**Eksik:** kaldıranın kaçıncı günde ve hangi ekrandan/hikâyeden sonra gittiği.
**Kod notu:** hesap silinince okuma, oturum, olay ve günlük hak kayıtları da siliniyor; silen okur başlatan/bitiren sayılarından tamamen düşer. Premium okura abonelik uyarısı silme ekranında zaten var.
**Haftalık takip:** bu tablo her haftalık raporda yenilenir.
| Hafta sonu | Android ilk açılış (28 g) | Android kaldırma (28 g) | iOS ilk açılış | iOS silme | Hesap silme (hafta) |
|---|---|---|---|---|---|
| 23 Ara | 209 | 94 | 320 | 56 (30 g, paylaşanlar; aynı grupta 145 kurulum) | ? |

## iPhone, hafta hafta (App Store Connect, 24 Ara 15:30)
| Hafta | İlk kez indirme | Kurulum (paylaşanlar) | Silme (paylaşanlar) |
|---|---|---|---|
| 25 Kas – 1 Ara | 79 | 32 | 7 |
| 2 – 8 Ara | 136 | 57 | 18 |
| 9 – 15 Ara | 83 | 30 | 18 |
| 16 – 22 Ara | **37** | 19 | 12 |

- Silme sayısı kurulumla aynı grup değil: silenler önceki haftalarda yüklemiş olabilir. 56/145 "oran" değil, büyüklük göstergesidir. App Store'un silen kişiyi hangi günde kaybettiğimizi gösteren verisi yok; elde tutma sayfası "yeterli veri yok" diyor.
- **Yan bulgu, daha önemli:** ilk kez indirme iki haftada 136'dan 37'ye indi. Ürün sayfası görüntülemesi 3–5 Aralık'ta günde 56–68, 21–22 Aralık'ta 6–9. Analytics ilk açılışı da aynı yönde (30'lardan 8–9'a). Neden bilinmiyor; ilk bakılacak yer Instagram'dan gelen trafik (iOS'ta kaynak ölçülemiyor).

## App Store Connect okuması (24 Ara 15:32)
- Silme / yükleme: iPhone 56/145 = %39, Android 94/209 = %45. İkisi de aynı dönemin silmesi bölü yüklemesi; aynı kişilerin izlenmesi değildir. İki platform aynı yönde: 2 veri noktası, hipotez.
- En yüksek silme günleri 6, 13 ve 14 Aralık (günde yaklaşık 5).
- Elde tutma sayfası "yeterli veri yok" diyor.
- **Yan bulgu:** mağaza sayfası görüntülemesi 5 Ara'da günde yaklaşık 68'ken 21–22 Ara'da 6 ve 9'a düştü (30 günde 915). Analytics ilk açılışları da ay başında günde 30–37, son günlerde 8–9. Yeni kullanıcı akışı azalıyor; Instagram ekibiyle bakılmalı.
