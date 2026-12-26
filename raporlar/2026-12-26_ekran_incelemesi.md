# Profil ve diğer ekranlar: tasarım ve işlev incelemesi (26 Aralık 2026)
**İsteyen:** Mehmet, 26 Ara 04:08. **Kaynak:** kod `chore/release-1.0.7-54` (04fcf582, telefondaki sürüm), Mehmet'in 26 Ara quiz ve yolculuk görüntüleri, 19 Kasım simülatör görüntüleri. **Sınır:** telefon ekranına canlı bağlanılamadı (iPhone Yansıtma: "iCloud Isn't Syncing"); 19 Kasım görüntüsü bugünkünden farklı olabilir, düzen koddan okundu. Kullanım verisi yeniden çekilmedi.

## 1. Bütün uygulama
| Bulgu | Kanıt |
|---|---|
| Kalın yazılar yapay kalınlaşıyor | `pubspec.yaml`'da Inter tek dosya (değişken yazı tipi). Kalınlık yalnız `fontVariations` yazılan birkaç yerde gerçek (alt bar, yolculuk, paylaşım kartları, belge). `w600`–`w900` ve `bold` yaklaşık 600 yerde yazılmış, görüntülerde yapay kalın; `w500` normalle aynı görünüyor |
| Turuncu üstüne beyaz yazı | Yeni ana sayfa koyu yazıya geçti, diğer ekranlar beyaz kaldı |
| "Siz" dili | Kullanılan metinlerde en az 29 satır: hesap silme, şifre, hata, defterden silme |
| "Kitap / hikâye / metin" karışık | Hikâye bitince "KİTABI BİTİRDİN", profilde "Kitap", ana sayfada "hikâye" |
| Hikâye adı bazı yerde yalnız İngilizce | Quiz sonu ve bitiş kartı (`next_reading_card.dart` `book.title`) |

## 2. Profil
- On üç blok alt alta. "Ben ne okudum?" sorusunun cevabı yalnız bir sayı; bitirilen hikâyeler görünmüyor.
- Rozet önizlemesi `items.take(6)`: kazanılanlar öne alınmıyor. Rozeti olan okur da ilk altıda kilitli ve "Gizli Rozet" görebilir.
- Unvan üstte, rütbe kartı altta: aynı bilgi iki adla ("Unvan", rütbe). Seviye ölçülmemişse seviye kutusuna unvan yazılıyor.
- Misafire iki hesap çağrısı. "Seviyeni yeniden ölç" ve "Seviyeni belgele" ayrı. (21'de onaylı.)
- **Misafir, Ayarlar'da Bildirimler'i ve Dil'i göremiyor** (`isAnonymous != true` koşulu); "Yarın hatırlat" kurabiliyor.
- "Profil herkese açık" anahtarı var; başkasının profiline bakılan ekran kodda bulunamadı.
- "Quiz Immortal", "Okuma Legend", "Kelime Master": yarı İngilizce rozet adları.
- Liderlik tablosu rozetleri (Top 100, Top 10, #1, Seviye Lideri, Haftalık Şampiyon) metinlerde duruyor. Tablo okura kapalıysa kazanılamaz; sunucudan doğrulanacak.

## 3. Diğer ekranlar
- **Bildirimler:** ana anahtar "Push bildirimleri / Uygulama içi bildirimleri aç/kapat": teknik ve yanlış (telefona gelen bildirimleri açıp kapatıyor). "İlerleme", "Rozet", "Seri", "Günlük hedef" okurun diliyle değil. Kaydet düğmesine basmadan çıkanın ayarı gider.
- **Kelime Defterim:** ana iş açık ve güçlü. "Gecikmiş! Hemen çalışın" ve "Bu kelime tekrarı geçmiş!" ses kuralına aykırı. "HAKİMİYET / Uzman" soğuk.
- **Hikâye sayfası:** Türkçe ad var, sıcak. "Hakkında" ve "Daily English Originals" gereksiz satır.
- **Bitiş:** sıradaki hikâyeye götürüyor, doğru kurulu. Altta beş ayrı çıkış var; Paylaş en silik olanı.
- **Keşfet:** "Tümü" ile açılıyor, ilk rafta kilitli hikâyeler karşılıyor. (21(a)'da onaylı.)
- **Ana sayfa quiz satırı:** "Yaklaşık 2 dakika, süre yok" burada da var (`homeDailyQuizTaskSubtitle`).

## 4. Karar
Net düzeltmeler kuyruk 34. Profilin yeni düzeni (ad ve avatar → bu hafta → okuduklarım → rütbe → rozetler → ayarlar) önce görsel, Mehmet'in onayından sonra kod.
