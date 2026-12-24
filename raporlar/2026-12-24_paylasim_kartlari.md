# Paylaşım kartları: yeni tasarım (Mehmet onayı: 24 Ara 2026, 23:25)
Görseller `2026-12-24_paylasim_kartlari_gorseller/` (1080 × 1920). Ölçüler ve renkler `kaynak/*.html` içinde; uygulamadaki tasarım ölçüsü 360 × 640, yani hepsi 3'e bölünür. Örneklerdeki skor, kelime ve seviye uydurmadır.

## Üç aile, uzaktan ayırt edilsin (Mehmet'in fikri)
| Kart | Zemin | Tanıtan şey |
|---|---|---|
| Kitap | Kapağın üst kenar renginin koyusu; kapak tam genişlikte | İngilizce replik, iri Lora |
| Quiz | Pastel şeftali `#FBE0C6` | QUIZTIME: ArchivoBlack, eğik yeşil bant `#76C97F`; beyaz çerçeveli, hafif eğik küçük sahne |
| Kelime | Pastel mavi `#BFD9E8` | Beyaz sayfada cümle, siyah balonda anlam |

Ortak: altta solda içerik adı, sağda logo + "Daily English". "İndir" yazısı ve adres yok. Yazılar koyu kahve/siyah, güvenli bant kuralı (`share_card_crop_test`) geçerli.

## Kitap
- Üst satır: "Şu an bunu okuyorum" / "Bitirdim. Sonunu söylemem."
- İri satır: İngilizce replik (yeni alan). Yoksa İngilizce başlık.
- Türkçe satır: `PushHookBody` (18 metinde canlıda dolu). Yoksa Türkçe açıklamanın ilk cümlesi, en çok 2 satır.
- Alt: Türkçe ad, "A1 hikâye, 2 dakika". Süre 0 ise süre yazılmaz (1077'de alan 0).
- Kapak koyu geçişle zemine erir. Açık renkli kapakta yazının okunurluğu ayrıca denenir.
- Kullanıcı adı ve profil resmi kartta yok: Instagram adı zaten gösteriyor.

**Replikler (metinden birebir):**
| Slug | Replik |
|---|---|
| family-show-me-your-dinner | “Show me your dinner.” |
| family-one-more-story | The match started in ten minutes. |
| mystery-who-ate-my-biscuits | Nora sees two big black shoes. |
| daily-life-lights-out | “One minute,” Paul says. |
| daily-life-the-cat-knows-the-time-v2 | On Tuesday the cat is not there. |

Kural: hikâyenin sonunu söylemez, tek başına anlaşılır, en çok 40 karakter. Kalan 13 kancalı metnin repliğini ekip seçer; o güne kadar başlık görünür.

## Quiz
- Üst satır: "10 soruda 8 doğru. Bunda yanıldım:". Tam puanda: "10'da 10. Sıra sende:" ve setin en yüksek seviyeli kelimesi. Skor %70'in altındaysa skor yazılmaz: "Bugün bunda takıldım:".
- Kelime, altında seviye ve tür etiketi, örnek cümle, iki şık (doğru + sorudaki yanlış şıklardan biri, yeri rastgele). Cevap kartta yok.
- Tür yoksa ya da "Other" ise yalnız seviye.
- Sahne: örnek cümle bir hikâyemizde geçiyorsa o kapak; yoksa ekibin seçeceği 20–30 sahneden biri, kelime kimliğine göre sabit. Resim cevabı ele vermez.
- Alt: "Günün Quizi / Bugün herkese aynı 10 soru".
- Uzun kelime ve kalıpta (çarşamba) punto küçülür, kırpılmaz.

## Kelime
- "Bugün öğrendiğim kelime", kelime, seviye + tür, cümle (kelime vurgulu), anlam balonu. Kelime bugün eklenmediyse "Öğrendiğim kelime".
- Alt satırda hikâye adı yalnız biliniyorsa; bilinmiyorsa sol alt boş kalır. Örnek cümle yoksa İngilizce tanım.

## Link
Bugün yalnız kitapta panoya kopyalanıyor ve adres tanıtım sayfasına (`/?ref=`) gidiyor. Bütün kartlarda kopyalansın, adres `/indir?ref=...` olsun (cihaza göre mağaza; tıklama sayılıyor).

## Ölçü
Sürümden önceki ve sonraki 28 gün: `book_shared`, `daily_quiz_shared`, `word_shared` (kişi ve adet), `/indir?ref=` tıklaması.
