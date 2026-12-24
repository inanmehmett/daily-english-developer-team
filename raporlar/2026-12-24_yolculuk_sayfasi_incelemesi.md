# Yolculuk sayfası incelemesi (24 Ara 2026) · ÖNERİ, Mehmet'in "yap"ını bekliyor
Kaynak: `journey_page.dart` (`origin/chore/release-1.0.6-53`), 20 Kasım ekran görüntüleri (bugünkü sürümün görüntüsü yok). Görsel: `2026-12-24_yolculuk_sayfasi_oneri.jpg` (solda 20 Kasım, sağda öneri).

## Bulgular
1. **Türkçe ad ve açıklama uygulamaya geliyor, sayfada çizilmiyor.** Sunucu her durak için `subtitleTr` ve `descriptionTr` gönderiyor; `_StopLabel` yalnız İngilizce `title` ve süreyi yazıyor. Yeni A1 okuru neyi açacağını anlamadan seçiyor.
2. Sıradaki kapak 104 punto genişlikte; en güçlü malzeme küçük. Sonrakiler %45 soluk.
3. Emek görünmüyor: başlıkta yalnız "1/4".
4. Okuma üç adım: sayfa → kapak → okuyucu (Mehmet, 20 Kas kararı). Öneride sıradaki kart kapağın bilgisini taşıdığı için kapak sayfası tekrar olur.
5. Düğmede turuncu üstüne beyaz yazı; `app_share_card.dart` kendi notunda bu oranı 2,2:1 diye yazıyor.
6. Hakkı biten okurda ana düğme "Premium'la şimdi oku", altında "Yarın hatırlat". Doğru; kalır.

## Öneri
- Sıradaki hikâye büyük kart: kapak, Türkçe ad, tek merak cümlesi (`PushHookBody`, yoksa `descriptionTr`), süre, düğme kartın içinde.
- Okunan ve gelecek duraklar tek satır: küçük kapak, Türkçe ad, altında kısa merak cümlesi (okunanda İngilizce ad). Yol çizgisi kalır, yukarıdan aşağı akar.
- Üstte dörde bölünmüş çubuk ve "1 hikâye bitirdin, 176 İngilizce kelime okudun".
- Düğme yazısı koyu. Eşya satırı ("1 durak sonra gözlük") son durakta kalır.
- "Okumaya başla" doğrudan okuyucuyu açar. Bu, 20 Kasım kararını değiştirir; Mehmet'e soruldu.

## Ölçü
Önceki ve sonraki 14 gün, kayıt haftasına göre: sayfayı görüp ilk metni açan (8 haftada %78), 1→2 geçiş (A1 %65), 2→3 geçiş (A1 %38), ilk metni bitirme.
