# İçerik sürümü 2026-12-24 · A1 metinleri, tam hâl

**Okuyacak olan:** editoryal değerlendirmeyi yapan editör (ChatGPT) ve Mehmet.

**Kaynak:** canlı veritabanı, 24 Ara 2026 08:40 TR, salt okuma. Sunucu `master` 4eff2211.

**Kapsam:** yayındaki 38 A1 metninin tamamı. Her dosyada şunlar var:
- kimlik ve yer: yolculuk, erişim, ses, kapak
- başlık ve açıklamalar
- İngilizce metnin tamamı
- kayıtlı Türkçe çeviri
- cümle cümle çeviri ve elle yazılmış kelime anlamları
- quiz: şıklar, doğru cevap, açıklama ve soru başına müşteri doğru oranı

**Okurken bilinmesi gerekenler:**
- Okur sayıları yalnız müşteri hesaplarının toplamıdır. 20'den az başlatanı olan metinde oran "az veri" diye işaretli.
- 1278 S3, 1278 S5 ve 1277 S2 24 Ara'da değişti. 1278'in bu iki sorusundaki doğru oranı ESKİ soruya aittir. 1277 S2'de yalnız soru metni değişti, şıklar aynı.
- Kayıtlı cümle çevirisi 1.717 cümlenin 644'ünde var. Geri kalanı okur dokununca üretiliyor ve kayıtlı değil.
- Ses dosyaları ve kapak resimleri pakete girmedi; kapak bağlantısı her dosyada yazılı.
- Metinler bu paketle değişmez. Değişiklik önerisi ekip turundan ve Mehmet'in "yap"ından geçer; sesi üretilmiş bir metnin cümlesi değişirse ElevenLabs'te yeniden üretim gerekir.

## Sıra

A1 başlangıç yolculuğunun 4 durağı önce gelir, sonra müşteri okuru çoktan aza.

| # | ID | Başlık (EN / TR) | Kelime | Yolculuk | Başlatan / bitiren | Oran | Dosya |
|---|---|---|---|---|---|---|---|
| 1 | 1275 | Show Me Your Dinner / Akşam Ne Yedin? | 176 | starter-a1 1. durak (ücretsiz) | 68 / 52 | %76 | [01_1275_family-show-me-your-dinner.md](01_1275_family-show-me-your-dinner.md) |
| 2 | 1276 | One More Story / Bir Masal Daha | 175 | starter-a1 2. durak (ücretsiz) | 46 / 37 | %80 | [02_1276_family-one-more-story.md](02_1276_family-one-more-story.md) |
| 3 | 1278 | Who Ate My Biscuits? / Bisküvileri Kim Yedi? | 190 | starter-a1 3. durak (ücretsiz) | 18 / 16 | %89 (az veri) | [03_1278_mystery-who-ate-my-biscuits.md](03_1278_mystery-who-ate-my-biscuits.md) |
| 4 | 1277 | Lights Out / Işıklar Söndü | 192 | starter-a1 4. durak (ücretsiz) | 14 / 12 | %86 (az veri) | [04_1277_daily-life-lights-out.md](04_1277_daily-life-lights-out.md) |
| 5 | 916 | Two Cups / İki Bardak Çay | 217 | — | 213 / 171 | %80 | [05_916_kitchen-table-two-cups.md](05_916_kitchen-table-two-cups.md) |
| 6 | 1083 | Thirty-One Mornings / Her Sabah Aynı Tilki | 254 | — | 123 / 88 | %72 | [06_1083_nature-thirty-one-mornings-v2.md](06_1083_nature-thirty-one-mornings-v2.md) |
| 7 | 124 | First Ramadan in London / Londra’da İlk Ramazan | 137 | — | 121 / 109 | %90 | [07_124_first-ramadan-in-london.md](07_124_first-ramadan-in-london.md) |
| 8 | 116 | Breakfast in New York / New York’ta Kahvaltı | 104 | — | 39 / 34 | %87 | [08_116_breakfast-in-new-york.md](08_116_breakfast-in-new-york.md) |
| 9 | 1085 | The Bench / Finalde Yedek | 290 | — | 26 / 19 | %73 | [09_1085_sports-the-bench-v2.md](09_1085_sports-the-bench-v2.md) |
| 10 | 118 | Sunday Lunch with Grandma / Pazar Sofrası | 89 | — | 22 / 20 | %91 | [10_118_sunday-lunch-with-grandma.md](10_118_sunday-lunch-with-grandma.md) |
| 11 | 917 | Fish on Friday / Küçük Balıklar, Lütfen | 222 | — | 12 / 11 | %92 (az veri) | [11_917_kitchen-table-fish-on-friday.md](11_917_kitchen-table-fish-on-friday.md) |
| 12 | 928 | Ten Steps / Denize On Adım | 235 | — | 9 / 7 | %78 (az veri) | [12_928_the-measure-ten-steps.md](12_928_the-measure-ten-steps.md) |
| 13 | 829 | Box Number Twelve / On İki Numaralı Kutu | 390 | new-in-town 1. durak (ücretsiz) | 8 / 5 | %62 (az veri) | [13_829_new-in-town-s1e1-box-number-twelve.md](13_829_new-in-town-s1e1-box-number-twelve.md) |
| 14 | 830 | The Mailbox Key / Yanlış Anahtar | 432 | new-in-town 2. durak (ücretsiz) | 4 / 4 | %100 (az veri) | [14_830_new-in-town-s1e2-the-wrong-key.md](14_830_new-in-town-s1e2-the-wrong-key.md) |
| 15 | 929 | Eleven Minutes / Ağır Çantayla Yokuş | 256 | — | 3 / 2 | %67 (az veri) | [15_929_the-measure-eleven-minutes.md](15_929_the-measure-eleven-minutes.md) |
| 16 | 1124 | Ketchup Had No Tomatoes / Domatessiz Ketçap | 221 | — | 2 / 2 | %100 (az veri) | [16_1124_wasnt-always-ketchup-had-no-tomatoes.md](16_1124_wasnt-always-ketchup-had-no-tomatoes.md) |
| 17 | 1215 | Snow Monkeys / Kaplıcadaki Maymunlar | 264 | — | 2 / 2 | %100 (az veri) | [17_1215_snow-monkeys.md](17_1215_snow-monkeys.md) |
| 18 | 831 | Milk and Bread / Süt ve Ekmek | 427 | new-in-town 3. durak | 1 / 1 | %100 (az veri) | [18_831_new-in-town-s1e3-milk-and-bread.md](18_831_new-in-town-s1e3-milk-and-bread.md) |
| 19 | 832 | The Cat at the Door / Kapıdaki Kedi | 435 | new-in-town 4. durak | 1 / 1 | %100 (az veri) | [19_832_new-in-town-s1e4-the-cat-at-the-door.md](19_832_new-in-town-s1e4-the-cat-at-the-door.md) |
| 20 | 833 | Bus Number 7 / 7 Numaralı Otobüs | 487 | new-in-town 5. durak | 1 / 1 | %100 (az veri) | [20_833_new-in-town-s1e5-bus-number-7.md](20_833_new-in-town-s1e5-bus-number-7.md) |
| 21 | 834 | A Name on the Mailbox / Posta Kutusundaki İsim | 410 | new-in-town 6. durak | 1 / 1 | %100 (az veri) | [21_834_new-in-town-s1e6-a-name-on-the-mailbox.md](21_834_new-in-town-s1e6-a-name-on-the-mailbox.md) |
| 22 | 835 | Rain and an Umbrella / İkinci Şemsiye | 434 | new-in-town 7. durak | 1 / 1 | %100 (az veri) | [22_835_new-in-town-s1e7-rain-and-an-umbrella.md](22_835_new-in-town-s1e7-rain-and-an-umbrella.md) |
| 23 | 836 | The Neighbour's Radio / Komşunun Radyosu | 444 | new-in-town 8. durak | 1 / 1 | %100 (az veri) | [23_836_new-in-town-s1e8-the-neighbours-radio.md](23_836_new-in-town-s1e8-the-neighbours-radio.md) |
| 24 | 837 | Saturday Market / Cumartesi Pazarı | 384 | new-in-town 9. durak | 1 / 1 | %100 (az veri) | [24_837_new-in-town-s1e9-saturday-market.md](24_837_new-in-town-s1e9-saturday-market.md) |
| 25 | 1126 | England Rented Its Pineapples / Sofrada Yenmeyen Meyve | 219 | — | 1 / 1 | %100 (az veri) | [25_1126_wasnt-always-england-rented-its-pineapples.md](25_1126_wasnt-always-england-rented-its-pineapples.md) |
| 26 | 1151 | The Same Blue Shoes / Ayakkabıdaki Taş | 302 | — | 1 / 0 | %0 (az veri) | [26_1151_lost-and-found-the-same-blue-shoes.md](26_1151_lost-and-found-the-same-blue-shoes.md) |
| 27 | 1153 | Wilma Rudolph Could Not Walk / Yürüyemez Dediler | 237 | — | 1 / 1 | %100 (az veri) | [27_1153_spotlight-wilma-rudolph-could-not-walk.md](27_1153_spotlight-wilma-rudolph-could-not-walk.md) |
| 28 | 1154 | Rosa Parks Was Not Tired / Otobüsteki Koltuk | 252 | — | 1 / 1 | %100 (az veri) | [28_1154_spotlight-rosa-parks-was-not-tired.md](28_1154_spotlight-rosa-parks-was-not-tired.md) |
| 29 | 1251 | The Ferry Simit / Martıların Simidi | 240 | — | 1 / 1 | %100 (az veri) | [29_1251_the-ferry-simit.md](29_1251_the-ferry-simit.md) |
| 30 | 838 | Home / Yuva | 445 | new-in-town 10. durak | 0 / 0 | — | [30_838_new-in-town-s1e10-home.md](30_838_new-in-town-s1e10-home.md) |
| 31 | 895 | Two Hours in Marden / Marden'de İki Saat | 270 | — | 0 / 0 | — | [31_895_passport-the-wrong-platform.md](31_895_passport-the-wrong-platform.md) |
| 32 | 899 | The Bird on the Balcony / Balkondaki Kuş | 288 | — | 0 / 0 | — | [32_899_wild-the-bird-on-the-balcony.md](32_899_wild-the-bird-on-the-balcony.md) |
| 33 | 910 | The Red Shirt / Kırmızı Forma | 318 | — | 0 / 0 | — | [33_910_game-day-the-red-shirt.md](33_910_game-day-the-red-shirt.md) |
| 34 | 956 | One Hundred / Hedef Yüz | 189 | — | 0 / 0 | — | [34_956_the-measure-one-hundred.md](34_956_the-measure-one-hundred.md) |
| 35 | 1035 | The London Eye / Londra Gözü | 132 | — | 0 / 0 | — | [35_1035_travel-london-eye-v2.md](35_1035_travel-london-eye-v2.md) |
| 36 | 1129 | Mexico Drank Its Chocolate / Çikolatanın İlk Hâli | 223 | — | 0 / 0 | — | [36_1129_wasnt-always-mexico-drank-its-chocolate.md](36_1129_wasnt-always-mexico-drank-its-chocolate.md) |
| 37 | 1149 | This Frog Freezes Every Winter / Donup Uyanan Kurbağa | 242 | — | 0 / 0 | — | [37_1149_wild-this-frog-freezes-every-winter.md](37_1149_wild-this-frog-freezes-every-winter.md) |
| 38 | 1150 | The Bread on the Step / Basamaktaki Ekmek | 303 | — | 0 / 0 | — | [38_1150_lost-and-found-the-bread-on-the-step.md](38_1150_lost-and-found-the-bread-on-the-step.md) |
