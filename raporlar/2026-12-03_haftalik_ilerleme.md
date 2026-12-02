# Haftalık ilerleme: bugünkü durum (kuyruk 30)

**Kimden:** editör · **Tarih:** 3 Aralık 2026 · **Kaynak:** kod (Flutter, .NET) ve canlı veritabanı (salt okuma). Sayılar yalnız `customer` hesaplar; hafta 23–29 Kasım, TR saatiyle.

## Özet
- **Haftalık özet sayfasını kaç kişinin açtığı bilinmiyor.** Sayfa hiçbir olay göndermiyor. Sayfaya giden tek yol, 7 günlük seriye ilk ulaşıldığında bir kez çıkan bildirim; sunucudan haftalık bildirim gitmiyor.
- **Sayfadaki "kelime" sayısı yanlış.** Geçen hafta müşteriler deftere 381 kelime ekledi; sayfanın kaynağı aynı haftayı 25 sayıyor.
- **İstenen beş sayının dördü bugünkü verilerle sayılabiliyor:** okunan İngilizce kelime, bitirilen hikâye, deftere eklenen kelime, okuma günü. Geçen haftayla fark yalnız sorgu ister. Hepsi yeni sorgu; uç noktada bugün yalnız okuma günü var, o da yaklaşık.

## 1. Son 30 günde sayfayı kaç kişi açtı
- **Ölçülmüyor.** `weekly_summary_page.dart` ekran ya da açılış olayı göndermiyor; `UserEvents`'te ilgili olay yok. Sunucu istek kaydı da tutulmuyor.
- **Sayfaya giriş yolları:**
  1. Seri 7. güne ilk ulaştığında bir kez çıkan bildirim, "Özeti gör" düğmesiyle (`main.dart:1122–1137`, `week1_summary_prompted`).
  2. Bildirimle açılma yolu (`app_navigator.dart:200`, `weekly_summary`). Ama sunucuda bu türde bildirim gönderen kod yok, yol hiç kullanılmıyor.
- **Ölçmek için:** sayfa açılınca `weekly_summary_viewed` olayı (`source`: `day7_toast` ya da `push`). Bir satırlık istemci işi, sonraki derlemeye.

## 2. Sunucu haftada neleri doğru sayabiliyor
Uç nokta: `GamificationController.GetWeeklySummary` (`Controllers/Api/GamificationController.cs:308`). Hafta, okurun yerel pazartesisinden başlıyor.

| İstenen | Bugün uç noktada | Doğru kaynak | Geçen hafta (müşteriler) | Durum |
|---|---|---|---|---|
| Okunan İngilizce kelime | yok | Bitirilen metinlerin `ReadingTexts.WordCount` toplamı (doluluk %100) | 38.821 kelime | **Yeni sorgu.** `ReadingProgresses.WordsRead` hep 0, kullanılamaz. Bitmemiş kitap bölümleri sayılmıyor; bölüm bazında sayım ayrı iş. |
| Bitirilen hikâye | yok | `ReadingProgresses` (`IsCompleted`, `CompletedAt`) | 150 hikâye, 63 kişi | **Yeni sorgu**, hazır veri |
| Deftere eklenen kelime | `words`, ama **yanlış kaynaktan** | `UserVocabularies.CreatedAt` (silinenler hariç) | **381** (uç noktanın kaynağı 25 sayıyor) | **Düzeltme:** `words` bugün `LearningActivities` içindeki `VocabularyLearning` kayıtlarını sayıyor; deftere ekleme çoğunlukla oraya yazılmıyor. |
| Okuma günü | `activeDays` (tüm etkinlik türlerinden) | `ReadingSessions.StartedAt` ya da `reading_active` olayı, yerel gün | kişi başı ortalama 1,7 gün (iki kaynak aynı) | **Kısmen hazır.** `activeDays` quiz ve rozet günlerini de sayıyor; okuma günü olarak oturumlardan sayılmalı. |
| Geçen haftayla fark | yok | aynı sorgular, bir önceki hafta | – | **Yeni sorgu** (aynı dört sorgu, iki hafta) |
| (bugün var) Okuma dakikası | `minutesRead` | `ReadingSessions.DurationSeconds` | 1.098 dakika | Oturumların %78'inde süre dolu; dakika gerçeğin altında kalıyor. |

**Not:** okuma dakikası ve "kelime" bugün sayfanın en üstünde. "Kelime" sayısı gerçeğin yaklaşık 15'te biri; ilerlemeyi olduğundan küçük gösteriyor.

## 3. Ekran görüntüsü
**Alınamadı.**
- Sayfaya simülatörde tek giriş yolu 7. gün serisi bildirimi. Bunun için yerel veritabanında seri kurmak gerekiyor.
- Bildirimle açılma yolunu deneyemedim, çünkü sunucu bu bildirimi hiç göndermiyor.
- Sonraki oturumda yerel hesapla seri kurulup çekilir. Tasarım ekibi isterse bugünkü sayfanın kodu `lib/features/game/pages/weekly_summary_page.dart`.

## Ekibe (Don, Dieter, Paul)
- **İlerleme hissi için en somut sayı okunan İngilizce kelime.** Geçen hafta bitiren 63 kişi ortalama ~616 kelime okudu. "Bu hafta 1.240 İngilizce kelime okudun, geçen haftadan 300 fazla" cümlesi bugünkü veriyle kurulabilir.
- **Kod sırası önerisi:**
  1. `words` kaynağı düzeltmesi (sunucu, küçük).
  2. Dört yeni sayı ve geçen hafta farkı (sunucu).
  3. `weekly_summary_viewed` olayı (istemci).
  4. Haftalık bildirim (sunucu, metni Sean yazar).
  5. Sayfa tasarımı (Don ve Dieter).

  1–3 ölçülebilir ve geri alınabilir. 4 ve 5, ekibin metin ve tasarımından sonra.
