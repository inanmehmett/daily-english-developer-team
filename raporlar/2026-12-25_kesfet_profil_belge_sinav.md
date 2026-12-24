# Keşfet, profil, belge ve sınav değerlendirmesi; "aktif gün" sorusu (25 Aralık 2026)
**İsteyen:** Mehmet, 25 Ara 00:15. **Kaynak:** panel olayları 1–25 Aralık (salt okuma, müşteri), kod `chore/release-1.0.6-53` ve `origin/master`. Ekran görüntüleri 19–22 Kasım; güncel düzen koddan okundu. **ÖNERİ; ekran değişiklikleri "yap" bekliyor.**

## 1. "Aktif gün 3" (hata değil, etiket yanıltıyor)
- 881 hesabın 2'sinde aktif gün, kayıttan bugüne geçen günden fazla: biri 25 Ara 00:05, öteki 24 Ara 20:34 kayıtlı misafir.
- İkisi de uygulamayı kayıttan önce açmış. Birincisi 21 Ara 23:27'de ve 22 Ara 21:53'te açıp tanıtımı yarım bırakmış, 25 Ara 00:03'te dönüp bitirmiş.
- Hesap ancak tanıtım bitince açılıyor (`_createGuestIfNeeded`). Önceki olaylar telefonda bekliyor (`EventOutbox`, en çok 7 gün) ve hesap açılınca eski tarihleriyle gönderiliyor. Sayının 1'den 3'e çıkması bu gönderim.
- Aynı günler yaşam döngüsü aşamasını da etkileyebilir (`LifecycleStageService` olay günlerini sayıyor): yeni okur "döngüde" görünebilir.
- 10 Aralık'tan beri açılan 190 müşteri hesabının 6'sı kayıttan bir saatten önce uygulamayı açmış. Hiç dönmeyenler panelde görünmez.

## 2. Keşfet
- 1–25 Aralık'ta 407 kişiden 40'ı kategori rafından hikâye açtı (118 kez). Sayfanın açılması ölçülmüyor; oran hesaplanamıyor.
- Sıra: kaldığın yerden, diziler, kategoriler. Açılışta süzgeç "Tümü"; okurun seviyesi seçili gelmiyor.
- Kasım görüntülerinde ilk raflarda B2 ve "Premium" kilitleri vardı; bugünkü görüntü istenecek.

## 3. Profil
- Sıra: avatar, ad, (misafire) hesap aç kartı, sayılar, okuma listesi, rütbe, 6 rozet, Premium, (misafire) ikinci hesap aç satırı, seviye ölç, belge, bilgiler, paylaş, puanla, görüş, ayarlar.
- Misafir hesap çağrısını aynı sayfada iki kez görüyor (`_GuestSaveCta`, `_saveProgressTile`).
- Kilitli soluk rozetler, okurun okuduğu hikâyelerden daha görünür. Bitirilen hikâyelerin kapakları yok, yalnız sayı var.
- "Seviyeni yeniden ölç" ile "Seviyeni belgele" alt alta ve benzer; fark okura belli değil.

## 4. Sınav ve belge
| Kısa seviye ölçümü (yaklaşık 3 dk) | Kişi | Belge sınavı (yaklaşık 10 dk) | Kişi |
|---|---|---|---|
| Tanıtımı gördü | 115 | Tanıtımı gördü | 20 |
| Bitirdi | 103 (%90) | Başladı | 5 |
| | | Bitirdi | 4 |
| | | Seviye çıktı | 2 (A2, B2) |

- Bitiren dört kişinin ikisi sonuçsuz kaldı: biri "çok hızlı", biri "net sonuç çıkmadı". Örnek çok küçük.
- Tanıtım ekranı beş maddelik kural listesi; belgenin kendisi gösterilmiyor.
- Belgesi olan okurun profilinde satır değişmiyor: `asmEntryTileHasCert` ("Seviye belgen: B1") yazılmış ama kullanılmıyor.
- Belge kartı bütünüyle İngilizce, sade, büyük seviye harfi; "resmî dil sınavı değildir" notu duruyor, kalmalı. Notun boyu 9,5 punto: okunaklılığı cihazda bakılacak.
- Soruları ekip okudu (22 Kas), insan öğretmen denetimi hâlâ yok. Belge bunun için öne çıkarılıp satış vaadi yapılmamalı.

## Öneri (sırayla)
1. **Belge tanıtımı:** üstte örnek belge ("ÖRNEK" yazılı, okurun avatarı/adı değil), altında tek satır "10 dakika", düğme. Kurallar başladıktan sonra, gerektiği yerde.
2. **Belgesi olan okur** profilinde belgesini görür (küçük kart), sınav satırı yerine.
3. Profilde iki seviye satırı tek satır olur: "Okuma seviyen: A2"; içinde "yeniden ölç" ve "belge al".
4. Profilde rozetlerin üstüne bitirilen hikâyelerin kapakları; ikinci hesap çağrısı kalkar.
5. Keşfet okurun seviyesinde açılır; "Tümü" yanında durur.
6. Ölçüm: Keşfet ve profil açılışı, belge görüntüleme.
