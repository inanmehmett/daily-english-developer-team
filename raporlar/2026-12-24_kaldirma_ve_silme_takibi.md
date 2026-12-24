# Uygulama kaldırma ve hesap silme takibi (24 Ara 2026, 15:20)
**Mehmet:** "Bunları takip etmeliyiz."

| Ne | Kaynak | Bugün |
|---|---|---|
| Android kaldırma | Google Analytics `app_remove`, otomatik | **28 günde 94 kullanıcı** (26 Kas – 23 Ara). Aynı sürede Android ilk açılış 209 |
| Önceki okuma | aynı, 30 Kas raporu | 59 kullanıcı / 28 gün |
| iPhone silme | App Store Connect "Deletions" (yalnız veri paylaşanlar) | okunamadı, oturum kapalı. iOS ilk açılış 320 |
| Hesap silme | Sunucu `AuditLogs`, `AccountDeletedEventType` (2 Eki 2026'dan beri, takma kimlikle) | kayıt VAR, kimse saymıyor; sayı editörden |

**Dikkat:** 94/209 bir "kaldırma oranı" değildir: kaldıranların bir kısmı 26 Kasım'dan önce yüklemiş olabilir, testçilerin yeniden kurmaları da içinde. 59'dan 94'e çıkış da indirme artışıyla birlikte okunmalı. 1 veri noktası.
**Eksik:** kaldıranın kaçıncı günde ve hangi ekrandan/hikâyeden sonra gittiği.
**Kod notu:** hesap silinince okuma, oturum, olay ve günlük hak kayıtları da siliniyor; silen okur başlatan/bitiren sayılarından tamamen düşer. Premium okura abonelik uyarısı silme ekranında zaten var.
**Haftalık takip:** bu tablo her haftalık raporda yenilenir.
| Hafta sonu | Android ilk açılış (28 g) | Android kaldırma (28 g) | iOS ilk açılış | iOS silme | Hesap silme (hafta) |
|---|---|---|---|---|---|
| 23 Ara | 209 | 94 | 320 | ? | ? |
