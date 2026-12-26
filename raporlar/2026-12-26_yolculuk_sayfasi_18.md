# 18 · Yolculuk sayfası yenileme: kod hazır (26 Ara 2026)

**PR:** Flutter `feat/journey-page` → `chore/release-1.0.7-54`. Sürüm 1.0.8'e gider, 1.0.7 bunu beklemez. Birleştirme Mehmet'in sözüyle olur. Ekip bakmadan Mehmet'in telefonuna kurulmaz.
**Testler:** `flutter test` sonucu 1676 geçti, 1 atlandı. `flutter analyze` yalnız iki eski bilgi notu verdi (`home_header.dart:79`, `advanced_reader_page.dart:17`).

## Taban (değişiklikten önce)

Son 28 gün, `journey_page_shown` sonrası 10 dakika içinde `reading_started`:

| Platform | Görüntüleme | Kişi | Okumaya geçen görüntüleme | Okumaya geçen kişi |
|---|---|---|---|---|
| iOS | 326 | 212 | 266 (%82) | 184 (%87) |
| Android | 173 | 138 | 133 (%77) | 111 (%80) |
| Toplam | 499 | 350 | 399 (%80) | 295 (%84) |

Bugünkü sayfanın görüntüleri `ekran_2026-12-26_yolculuk_once/` altında: 0/4, 1/4, 2/4, hak bitmiş ve 10 duraklık yolculuk, 390×844 ve 360×640. Sayfa 1.0.6'dan beri değişmedi.

## Ne değişti

- **Yol yukarıdan aşağı akar.** Gökyüzü örnekteki gibi sabahtan geceye geçer. Manzarada güneş, tepeler, ağaçlar, bulut, yıldızlar ve ay var.
- **Sıradaki hikâye büyük kart.** Bu kart 19(b)'deki `JourneyHeroCard`. Kapak, Türkçe ad ve tek cümle üstünde, sayfanın tek düğmesi altında. Alttaki sabit düğme kalktı.
  - Hak bitince kartta "Yarın açılır", "Premium'la şimdi oku" ve "Yarın hatırlat" çıkar.
  - Kilitli durakta kartın Premium düğmesi çıkar.
- **Okunan hikâyeler küçülür:** 76'lık yuvarlak kapak, yeşil tik ve ad.
- **Uzun yolculukta** sıradaki kartın ardından 2 hikâye kapaklı gösterilir, kalanlar numarayla. Kilitli olanda kilit simgesi var. 4 hikâyelik ilk yolculukta bütün kapaklar görünür.
- **Sürpriz kutular** iki yerde durur:
  - Ortadaki kutu 2. hikâyeden sonra gelir; yalnız gözlüğü olmayan okurda çıkar.
  - Sondaki kutu yolculuğun sonunda; yuvarlak bir tabağın üstünde.
  - Kutuda yazı yok; ekran okuyucu yalnız "Sürpriz kutu" der.
  - Kutu ara sıra titrer. Ödülden önceki son hikâyede kapak aralanır ve ışık sızar.
  - Fotoğraf kullanan, eşyalarını gizleyen ya da bütün eşyaları alan okurda kutu yok.
- **Sayfadan kalkan yazılar:** `journeyRewardInStops` / `journeyRewardAtEnd` ("1 durak sonra gözlük" vb.) ve kartın dışındaki her Premium yazısı. "İlk yolculuğun tamam" paneli sayfaya konmadı.
- **Başlık:** ilk yolculukta "İlk yolculuğun", diğerlerinde yolculuğun adı. Altında her hikâye için bir parça ve "n hikâye". Ekran okuyucu "İlk yolculuğun · 1/4" der. İlk açılıştaki karşılama satırı aynen kaldı.
- **Avatar** sıradaki kartın üstünde, yolun üzerinde durur ve hafifçe başını sallar. Okunan yol turuncu, kalan yol soluk beyaz.
- **Açılış:** sayfa sıradaki kartta açılır. Kart düğmesiyle birlikte ekranın tamamına sığar.
- **Bitiş paneli (`JourneyFinishPanel`):** ilerleme çubuğunun yerine yol şeridi geldi. Avatar biten hikâyeden sıradakine yürür: 0,25 sn bekler, 0,9 sn yürür. Kalan kutular şeridin üstünde durur.
  - Şerit eski çubukla aynı yükseklikte (5 pt). Avatar ve kutular kartın iç boşluğuna taşar, düğmeler aşağı kaymaz. İlk denemede şerit 36 pt yer tutuyordu ve SE'de "Sıradaki hikâye" düğmesini ekranın dışına itti; test bunu yakaladı, düzeltildi.
  - Yeni ekran yok, düğmeler ilk kareden basılır.
- **Hareket azaltma:** kutular, avatar ve yürüyüş durağan kalır. Bu testle doğrulandı: hiç kare istenmiyor.
- **Yazı kalınlığı:** Inter ve Lora değişken font olduğu için kalınlık eksene açıkça verildi. Bu sayfada ve büyük kartta yapıldı; ana sayfadaki kart da bundan etkilenir.

## Şartların durumu

| Şart | Durum |
|---|---|
| "Okumaya başla" 360×640'ta ilk açılışta tam görünür | Test var: 360×640 ve 320×568, yazı ×1 ve ×1,3 |
| Uzun yolculuğun ortasında kart tam görünür | Test var: 10 duraklık yolculukta 2.–7. durak, 360×640 |
| Hareket azaltmada durağan | Test var |
| Taşma yok | Test var: 320×568, yazı ×1 ve ×1,6 |
| Yeni paket yok | Yok. Yalnız Flutter'ın kendi çizim araçları kullanıldı |
| Eski Android'de akıcılık | **Ölçülmedi.** Cihaz yok. Kapak efekti (Ken Burns, toz, yağmur) eklenmedi; hareket yalnız kutu ve avatarda, ikisi de ayrı katmanda çiziliyor. Ölçüm gerçek cihazda yapılmalı |

## Görüntüler

`ekran_2026-12-26_yolculuk_sonra/` altında.

| Dosya | Ne gösteriyor |
|---|---|
| `1_*_0of4` | İlk açılış, karşılama satırıyla |
| `2_*_1of4` | Ortadaki kutu aralanmış hâlde |
| `3_*_2of4` | Gözlük alınmış, ortadaki kutu yok; sonda kutu |
| `4_*_hak_bitti` | Hak bitmiş kart (26 Ara düzeltmesinden sonra yeniden çekildi) |
| `5_*_10_durak` | 10 duraklık yolculuk |
| `6_tum_yol_1of4`, `7_tum_yol_10_durak` | Yolun tamamı, örnekle yan yana koymak için |
| `9_360x640_bitis_sahnesi`, `9_375x667_bitis_sahnesi` | Bitiş sahnesinin tamamı, gerçek içerikle: 1/4, gözlüksüz okur, ortadaki kutu şeritte görünür; "Sıradaki hikâye" düğmesi ekranda |

Görüntülerin sınırları:
- Bunlar widget test çizimi. Kapaklar örnek klasöründeki dosyalardan geliyor; testte ağ olmadığı için `RemoteImage.debugProvider` adlı, yalnız testte kullanılan bir giriş eklendi.
- Telefonun durum çubuğu çizilmedi.
- Uzun görüntülerde alttaki boş gece kısmı, test ekranının çok uzun tutulmasından. Gerçek telefonda yol kısa yolculukta da ekranı doldurur.
- Görüntüleri üreten test dosyaları da klasörde. PR'a girmediler.

## Ekip incelemesinden sonra (26 Ara, `e2b819d6`)

- **"Hak bitti" kartı.** Kapağı karartan katman hiç çizilmiyordu, çünkü Flutter'da aynı kutuda geçiş renk verilince düz renk yok sayılıyor. Ayrıca "Yarın hatırlat" satırı yazıyı yukarı itiyor, yazı da geçişin açık kısmına düşüyordu. Karartma artık ayrı bir katman, geçiş de hatırlatma satırı kadar yukarı kayıyor. Yazının arkası öbür kartlarla aynı koyulukta; kapak bütünüyle hafif karanlık (19(b)'deki tanım).
- **Bitiş paneli, avatar ve yazı.** Avatar, beyaz çerçevesi hesaba katılmadan ortalanıyordu; 3 pt aşağıda duruyordu. Artık çerçevesiyle ortalanıyor. Geniş ekranda yazı 7 pt indi. Dar ekranda (700 pt altı) avatar 22'den 18'e küçüldü, yazı 1 pt indi. Yazı 7 pt inince SE'de "Sıradaki hikâye" düğmesi 6 pt ekranın dışına taşıyordu, bu yüzden dar ekranda ekibin öbür seçeneği kullanıldı.
- **Ortadaki kutu şeritte avatarın altında kalıyordu.** 1/4'te avatar 2. durakta durur, kutu da 2. durağın noktasının yerine çiziliyordu. Kutu artık yol sayfasındaki ve örnekteki gibi 2. ile 3. durağın arasında.
- **Testler:** avatar 360×640 ve 390×844'te yazıya değmiyor; gözlüksüz okurda ortadaki kutu avatarın sağında, üst üste binmiyor (kutu testi düzeltme olmadan düşüyor). Bütün testler 1679 geçti, 1 atlandı. Üç çalıştırmanın birinde 1 test düştü, öbür ikisi temiz; hangi test olduğu yakalanamadı.
- **Kalın yazı:** 34(a) henüz kodlanmadı. Bu PR'daki ayar (`fontVariations` ile kalınlık) 34(a)'da bütün uygulamaya aynı yoldan yayılmalı; iki ayrı çözüm olmasın.
- **Görülen ama dokunulmayan:** bitiş panelinde sıradaki hikâyenin adı İngilizce ("Dad has ten minutes"), yol sayfası Türkçe adı gösteriyor. Önceden de böyleydi; ekip isterse ayrı iş.

## Örnekten farklı kalanlar (bilerek)

- Kartın üst satırında "Sıradaki hikâye, 2 dakika" yerine ana sayfa kartının satırı var: "A1, 2 dakika". Bileşen ortak olduğu için. Değişsin mi, ekip karar versin.
- Kapakta hareket yok (Ken Burns, ışık, toz, yağmur). Akıcılık şartı yüzünden ilk kesilecek şey zaten buydu.
- Avatarın kutuya yürüyüp kutuyu açması sayfada yok. Kutu bitiş ekranında açılıyor (19(c), `ItemBoxOpening`). O ekranın kutu çizimi henüz yeni `SurpriseBox` değil; aynı çizime geçmesi 19(c) işinde.
- Başlıktaki "w kelime" yok. Yolculuk verisinde kelime sayısı gelmiyor.

## Geri alma

İlk açılışta 24 saat içinde okumaya başlama oranı %87'nin belirgin altına inerse eski sayfaya dönülür. Ölçü yukarıdaki sorgunun aynısı, 1.0.8 sürümüyle ayrılarak.

## İtirazlar

Bu turda ekip incelemesi yok; görüntüler ekip incelemesi için bekliyor.
