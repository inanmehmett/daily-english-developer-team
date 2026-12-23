# Köken: 1072 ve dört metin, editör işlemi (24 Ara 2026)

**Mehmet (24 Ara, editöre):**
- 1072'yi hemen gizle; yedeğini al; okur izi yoksa sil, varsa silme ve sayıyı rapora yaz.
- 153, 161, 175 ve 176'yı yalnız gizle.
- 1074, 1086 ve 178'e dokunma.

## Okur izi (müşteri hesapları, 24 Ara 02:30 TR)
| ID | Başlatan | Bitiren | Oturum | Kelime kaydı | Kaydeden | Günlük hak kullanımı | Yolculuk durağı |
|---|---|---|---|---|---|---|---|
| 1072 | 0 | 0 | **1** (18 Kas, 0 sn, 0 sayfa) | 0 | 0 | 0 | yok |
| 153 | 0 | 0 | 0 | 0 | 0 | 0 | yok |
| 161 | 14 | 8 | 40 | 2 | 1 | 15 | yok |
| 175 | 0 | 0 | 0 | 0 | 0 | 0 | yok |
| 176 | 0 | 0 | 0 | 0 | 0 | 0 | yok |

- **1072 SİLİNMEDİ.** Bir müşteri oturumu var: açılmış, 0 saniye sürmüş, sayfa çevrilmemiş. Quiz sonucu, ilerleme ve kelime kaydı yok.
- Talimat "okur izi varsa silme" diyor. Bu oturum iz sayıldı ve metin yalnız gizlendi.
- Silme için Mehmet'in bu oturumu iz saymayıp saymadığına karar vermesi gerekiyor.
- **161 zaten günlük ücretsiz havuzda değil** (`IsDailyUnlock=false`). Havuzda 21 etkin metin var, gizlemeden sonra da değişmiyor. 14 müşteri okuru var; okurların ilerlemesi silinmiyor.

## Betik
- Dosya: `MigrationScripts/HideTexts_2026_12_24.sql` ve `_REVERT.sql`.
- Yalnız `IsActive=false` yapıyor. Yedeği `_Backup_HideTexts_2026_12_24` tablosuna alıyor.
- Korumalar: hedef metinler değiştiyse ya da biri yolculuk durağıysa durur. Sonunda 1074, 1086 ve 178'in yayında kaldığını ve günlük havuzun boş olmadığını kontrol eder.
- Metin, ses, quiz, balon ve okur ilerlemesi silinmez.

## Erişim (koddan okundu)
- Metin servisi `GetReadingTextByIdAsync` gizli metni döndürmüyor (`IsActive` süzgeci).
- Bildirimin hikâye seçimi (`StoryAccess`) yalnız etkin metinleri alıyor.
- Hiçbiri yolculuk durağı değil.
- `Views/WebHome/text.cshtml` içinde metin yok, kullanılmayan bir şablon; kuyruktaki karar gereği sıradaki sunucu PR'ında silinecek.

## Durum
**24 Ara 02:50 TR: çalıştı.** 1072, 153, 161, 175, 176 `IsActive=false`; 1074, 1086, 178 yayında; günlük havuz 21. Geri alma: `HideTexts_2026_12_24_REVERT.sql`. Betik dosyaları henüz sunucu deposuna işlenmedi (sıradaki sunucu PR'ına girer).

**24 Ara 03:05 TR: 1072 SİLİNDİ** (Mehmet: "1072'yi tamamen sil"; 0 sn'lik oturum iz sayılmadı).
- **Silinenler:** metin, quiz (4 soru, 14 şık), 32 ses klibi kaydı, 28 balon, 2 oturum, 2 günlük etkinlik satırı, 5 olay kaydı.
- **Yedek:** silmeden önce `_Backup_Delete1072_2026_12_24_*` tablolarına alındı; bu tablolar yayında değil. Geri alma: `Delete1072_2026_12_24_REVERT.sql`.
- **Kapak:** başka metin kullanmıyordu. Dosya sunucu deposundan DailyEnglish#88 ile kalkıyor. #88'de iki betik ve kullanılmayan `text.cshtml` şablonu da var. #88 birleşene kadar kapak resmi adresinden açılabiliyor.
- **Ses dosyaları:** R2 deposundaki dosyalar yerinde; yalnız veritabanı kayıtları silindi.
