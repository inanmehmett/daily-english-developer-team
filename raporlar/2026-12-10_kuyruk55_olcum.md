# Kuyruk 55: Sipariş ve motor için ölçüm (10 Ara 2026)

Salt okuma. Kaynaklar: canlı veritabanı (`ReadingProgresses`, `UserProfiles`, `ReadingTexts`, `Categories`), backend `origin/master`, uygulama `origin/main` (ab2b928c). Müşteri = `Users.AccountKind='customer'`.

## Özet
- Metin uzadıkça bitirme düşüyor: A1'de 89–137 kelimede %88–89, 250–290 kelimede %72–73. 14 metin, hipotez değil eğilim (aynı yönde 3 seviyede veri).
- İlgi alanı seçimi katalog adlarıyla birebir; en çok Daily Life (%86), Travel (%70), Culture (%69).
- Etiketsiz kategoriler önerilerden dışlanmıyor; yalnız "Sana Özel" sıralamasında ilgi puanı alamıyor. Music boş raf üretmiyor.
- Katalog fiilen İngiliz yazımında: 161 metin İngiliz, 10 metin Amerikan, 3 metin karışık.
- `PACKAGE_FORMAT.md` `ortak/yazim_motoru/`'na kopyalandı. `İçerik Teslim Şablonu.md` hiçbir yerde yok.

## 1. Uzunluk, bitirme ve 1. sayfayı geçme
En az 20 başlatanı olan müşteri metinleri (14 metin; çoğu başlangıç yolculuğu durağı, bu yüzden seçilim etkisi var).

| Metin | Seviye | Kelime | Başlatan | Bitiren | Bitirme | 1. sayfayı geçen | Ort. sayfa | Kelime/sayfa |
|---|---|---|---|---|---|---|---|---|
| 118 | A1 | 89 | 20 | 18 | %90 | %90 | 1.6 | 56 |
| 116 | A1 | 104 | 35 | 30 | %86 | %86 | 1.5 | 69 |
| 124 | A1 | 137 | 117 | 104 | %89 | %90 | 1.9 | 72 |
| 916 | A1 | 217 | 200 | 162 | %81 | %88 | 3.8 | 57 |
| 1083 | A1 | 254 | 115 | 83 | %72 | %82 | 3.1 | 82 |
| 1085 | A1 | 290 | 26 | 19 | %73 | %77 | 3.3 | 88 |
| 127 | A2 | 121 | 37 | 36 | %97 | %97 | 1.8 | 67 |
| 1037 | A2 | 162 | 71 | 59 | %83 | %86 | 2.2 | 74 |
| 1023 | A2 | 287 | 134 | 100 | %75 | %81 | 3.6 | 80 |
| 1070 | A2 | 291 | 46 | 32 | %70 | %72 | 3.5 | 83 |
| 1045 | A2 | 446 | 32 | 27 | %84 | %88 | 4.8 | 93 |
| 1032 | B1 | 177 | 40 | 30 | %75 | %83 | 2.7 | 66 |
| 1024 | B1 | 281 | 53 | 38 | %72 | %79 | 3.6 | 78 |
| 120 | B1 | 332 | 101 | 69 | %68 | %78 | 3.7 | 90 |

- Sayfa başına ortalama ≈75 kelime (56–93; ekran ve yazı boyutuna göre değişiyor).
- Kayıp çoğunlukla 1. sayfadan sonra: 1. sayfayı geçenle bitiren arasındaki fark uzun metinlerde 5–10 puan.
- İstisna: 1045 (Baba Yaga, 446 kelime) %84. Uzunluk tek etken değil; hikâyenin çekiciliği uzunluğu telafi edebiliyor (tek veri noktası, hipotez).
- Sipariş için çıkarım: A1'de 140, A2'de 170, B1'de 180 kelimenin altı %83+ bitirme bandında. Sipariş v4'teki uzunluk aralıkları bu veriye göre gözden geçirilmeli (ekip kararı).

## 2. İlgi alanı dağılımı (müşteri)
Kaynak `UserProfiles.Interests` (olay verisi değil). 714 müşteri profili; 41'inde alan boş, 673'ünde dolu.

| İlgi alanı | Seçen | Pay |
|---|---|---|
| Daily Life | 579 | %86 |
| Travel | 474 | %70 |
| Culture | 462 | %69 |
| Legends | 373 | %55 |
| Literature | 358 | %53 |
| Mystery | 345 | %51 |
| Family | 344 | %51 |
| Survival | 323 | %48 |
| Work | 317 | %47 |
| Drama | 279 | %41 |
| Sports | 258 | %38 |
| Famous People | 248 | %37 |
| Eski anahtarlar (general vb.) | 29 | %4 |

- Kişi başı ortalama ~6 seçim: seçim ayırt edici değil, tercihten çok "hepsi olur" sinyali (hipotez).
- Önceki raporda geçen "190 boş" `onboarding_completed` olayından geliyordu; profil alanında boş 41. Fark olayın sonradan doldurulmuş profilleri kapsamamasından olabilir, doğrulanmadı.

## 3. Teslim dosyaları
- `PACKAGE_FORMAT.md`: `Downloads/Teslim Paketleri*` içinde yok; backend deposunda `tools/content-importer/PACKAGE_FORMAT.md` (son değişiklik 25 Tem 2026) var. `ortak/yazim_motoru/PACKAGE_FORMAT.md` olarak kopyalandı.
- `İçerik Teslim Şablonu.md`: Downloads'ta ve iki depoda bulunamadı.

## 6. Etiketsiz kategoriler ve öneri motoru (koddan)
Canlı sayım (aktif / toplam): Science 9/15, Romance 12/12, Thriller 10/10, Adventure 2/2, Curiosity 2/14, Music 0/0.

- **Onboarding seçenekleri:** cihazda katalog yüklüyse en çok metni olan 12 kategori, yüklü değilse sabit liste (`onboarding_v2_page.dart` `_fallbackInterests`). İlk açılışta hesap olmadığı için pratikte sabit liste gösteriliyor; müşteri verisi de bunu doğruluyor (12 seçenek birebir sabit liste).
- **Başlangıç yolculuğu (backend `JourneyService.StarterJourneyAsync`):** ilgi alanı yalnız `Journeys.Interest` ile eşleşen yolculuğu seçmek için kullanılıyor. Metin kategorisine bakmıyor.
- **"Sana Özel" ve ana sayfa önerisi (`book_list_view_model.dart` `_rankRecommended`, `getPersonalizedBooks`):** sıralama önce kalite (yalnız katalog), sonra seviye uzaklığı, sonra ilgi eşleşmesi (`categoryName` == seçilen ad; 1 ya da 0), sonra yenilik. Etiketsiz kategorideki metinler dışlanmıyor; aynı seviyede ilgi eşleşen metinlerin arkasına düşüyor.
- **Kütüphane rafları (`categoryShelves`):** aktif kataloğun kategorilerinden kuruluyor; 4 ve üstü metni olan kategori raf, altındakiler "kısa keşifler" bölümünde. Music'te metin olmadığı için raf hiç oluşmuyor: boş raf yok.
- **Görünen ad sorunu:** Science, Romance, Thriller, Adventure için Türkçe etiket yok (`book_list_page.dart` `_categoryNamesTr` ve `v2_category_labels.dart`). Türkçe arayüzde raf başlığı İngilizce görünüyor. Curiosity kütüphanede "Merak", onboarding etiket dosyasında yok.
- Değişiklik yapılmadı; ekip kararı: (a) eksik 4 Türkçe etiket, (b) bu kategorilerin onboarding'e girip girmeyeceği ya da metinlerin mevcut kategorilere taşınması.

## 5. Yazım standardı
295 aktif metin, iki yazımda farklı yazılan sözcük çiftleriyle sayıldı. İki yazımda da geçerli olanlar (story/storey, check/cheque, tire/tyre, practice, program, license, encyclopedia) sayılmadı.

| | Metin | En sık |
|---|---|---|
| Yalnız İngiliz yazımı | 158 | grey 80, metre 62, kilometre 57, harbour 42, colour 37, centre 27, neighbour 26, mum 14 |
| Yalnız Amerikan yazımı | 7 | 137, 140, 143, 1025, 1027, 1053, 1074 |
| Karışık | 3 | 996 (traveled), 1028 (honor, jewelry, labor, recognize), 1060 (recognize) |
| Ayırt edici sözcük yok | 127 | |

- Unvanlar: Mr 60 / Mr. 7, Mrs 161 / Mrs. 6, Dr ve Ms yok. Bu da İngiliz kullanımı (noktasız).
- Öneri (ekip kararı): standart İngiliz yazımı; sipariş v4 ve yazar başlangıç mesajına bir satır. 10 Amerikan ya da karışık metnin sesi var; metni değiştirmek kelime zamanlamasını bozabilir ("sesli metin bozulmasın" kuralı). Şimdilik bırakılmalı, yeni metinler İngiliz yazımıyla gelir.

## İtirazlar
- Nassim: 1. maddedeki 14 metin çoğunlukla yolculuk durağı; kullanıcı onları sırayla açıyor, bu yüzden bitirme oranı katalog geneline genellenemez. **Kabul**, raporda seçilim notu düşüldü.
- Paul: ilgi seçimi ayırt edici değilse ilgiye göre sipariş dağıtmak anlamsız mı? **Kısmen kabul**: sıralama yine de (Daily Life, Travel, Culture önde) sipariş hücre önceliğini destekliyor; seçim sayısı kişi başı ~6 olduğu için oranlar mutlak talep değil.
