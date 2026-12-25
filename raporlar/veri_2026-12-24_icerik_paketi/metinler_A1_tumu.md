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
# 1275 · Show Me Your Dinner / Akşam Ne Yedin?

| Alan | Değer |
|---|---|
| Slug | `family-show-me-your-dinner` |
| Seviye | A1 |
| Kategori | Family |
| Dizi | — |
| Kelime / cümle | 176 / 36 |
| Kartta yazan süre | 2 dk |
| Yolculuk | starter-a1 1. durak (ücretsiz) |
| Erişim | her zaman açık |
| Ses | Christopher (ElevenLabs, İngiliz) · kliplerde: Christopher (ElevenLabs, İngiliz) |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/cover-family-show-me-your-dinner-1112.jpg |
| Eklenme / yayın | 2026-12-10 / 2026-12-11 |
| Müşteri okuru (tümü) | başlatan 68, bitiren 52, oran %76 |
| Yazar | Daily English Originals |
| Metin md5 | `f3a5a8df07f372d2a282b0eed68ee47c` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** Bread, ketchup and Mum
- **Açıklama (EN):** On the phone, Mum wants to see Leo's dinner. Leo's dinner is bread and ketchup. The dinner next door is hot.
- **Açıklama (TR):** Annesi telefonda Leo'nun akşam yemeğini görmek istiyor. Leo'nun yemeği ekmek ve ketçap. Yan komşunun yemeği ise sıcak.
- **Özet:** On the phone, Mum wants to see Leo's dinner. Leo's dinner is bread and ketchup. The dinner next door is hot.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** Maç on dakika sonra başlıyor. Mia yatağında, elinde kitap: "Bir masal daha."
- **Bildirim kancası:** "Akşam yemeğini göster" — Annesi telefonda. Leo'nun yemeği ekmek ve ketçap.

## Metin (İngilizce, okura gösterilen)

"Show me your dinner," Mum says.

Leo looks at his phone. Mum's face is very big on it. She is far away, but she sees everything.

His dinner is on the bed. It is bread with ketchup. Mum must not see it.

"One minute, Mum," he says. "The internet is bad."

He puts the phone down and runs next door. Mrs Hill opens her door.

"Mrs Hill, can I have your dinner?"

"My dinner?"

"Only for two minutes. Please!"

Leo runs back with her dinner. It is still hot.

"Look, Mum. Chicken and rice."

Mum looks at it for a long time. "Very good," she says. "Did you cook it?"

"Yes, Mum."

Then Mrs Hill walks into the room. "Leo, I am hungry," she says. "Give me my dinner."

"Leo," Mum says. "Who is that? Give her the phone."

Leo gives Mrs Hill the phone.

Now Mum calls every evening. But she does not call Leo. She calls Mrs Hill.

"What did he eat today?" she asks.

Mrs Hill always knows. She cooks for two now.

## Metnin kayıtlı Türkçe çevirisi

"Yemeğini göster," diyor annesi.

Leo telefonuna bakıyor. Annesinin yüzü ekranda kocaman. Annesi çok uzakta ama her şeyi görüyor.

Leo'nun akşam yemeği yatağın üstünde. Ketçaplı ekmek. Annesi bunu görmemeli.

"Bir dakika anne," diyor. "İnternet kötü."

Telefonu bırakıp yan kapıya koşuyor. Mrs Hill kapısını açıyor.

"Mrs Hill, akşam yemeğinizi alabilir miyim?"

"Benim yemeğimi mi?"

"Yalnızca iki dakikalığına. Lütfen!"

Leo onun yemeğiyle koşarak dönüyor. Yemek hâlâ sıcak.

"Bak anne. Tavuk ve pilav."

Annesi yemeğe uzun uzun bakıyor. "Çok güzel," diyor. "Sen mi pişirdin?"

"Evet anne."

O sırada Mrs Hill odaya giriyor. "Leo, ben açım," diyor. "Yemeğimi ver."

"Leo," diyor annesi. "O kim? Telefonu ona ver."

Leo telefonu Mrs Hill'e veriyor.

Annesi artık her akşam arıyor. Ama Leo'yu aramıyor. Mrs Hill'i arıyor.

"Bugün ne yedi?" diye soruyor.

Mrs Hill her zaman biliyor. Artık iki kişilik yemek yapıyor.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | "Show me your dinner," Mum says. | "Akşam yemeğini göster bana," diyor annem. | me → bana |
| 2 | Leo looks at his phone. | Leo telefonuna bakar. |  |
| 3 | Mum's face is very big on it. | Annemın yüzü o fotoğrafta çok büyük görünüyor. |  |
| 4 | She is far away, but she sees everything. | O çok uzakta, ama her şeyi görüyor. |  |
| 5 | His dinner is on the bed. | Akşam yemeği yatağın üstünde. | bed → yatak |
| 6 | It is bread with ketchup. | Ketçaplı ekmek. | bread → ekmek; ketchup → ketçap |
| 7 | Mum must not see it. | Annem bunu görmemeli. |  |
| 8 | "One minute, Mum," he says. | "Bir dakika, anne," diyor. |  |
| 9 | "The internet is bad." | "İnternet kötüdür." |  |
| 10 | He puts the phone down and runs next door. | Telefonu kapatıp yan daireye koştu. | next → yan ev; door → yan ev |
| 11 | Mrs Hill opens her door. | Bayan Hill kapısını açar. | mrs → Bayan Hill; hill → Bayan Hill; her → onun (kadın) |
| 12 | "Mrs Hill, can I have your dinner?" | "Bayan Hill, akşam yemeğinizi alabilir miyim?" | mrs → Bayan Hill; hill → Bayan Hill; have → almak |
| 13 | "My dinner?" | "Akşam yemeğim?" |  |
| 14 | "Only for two minutes. | "Sadece iki dakika. | two → iki |
| 15 | Please!" | "Lütfen!" |  |
| 16 | Leo runs back with her dinner. | Leo akşam yemeğiyle birlikte geri koşar. | her → onun (kadın) |
| 17 | It is still hot. | Hava hâlâ sıcak. |  |
| 18 | "Look, Mum. | "Bak, anne. |  |
| 19 | Chicken and rice." | "Tavuk ve pilav." | rice → pilav |
| 20 | Mum looks at it for a long time. | Annem ona uzun süre bakıyor. |  |
| 21 | "Very good," she says. | "Çok güzel," diyor. |  |
| 22 | "Did you cook it?" | "Sen mi pişirdin?" | did → geçmiş zaman sorusu; cook → pişirmek |
| 23 | "Yes, Mum." | "Evet, anne." | yes → evet |
| 24 | Then Mrs Hill walks into the room. | Ardından Bayan Hill odaya girdi. | mrs → Bayan Hill; hill → Bayan Hill |
| 25 | "Leo, I am hungry," she says. | "Leo, karnım aç," diyor. |  |
| 26 | "Give me my dinner." | "Bana akşam yemeğimi ver." | me → bana |
| 27 | "Leo," Mum says. | "Leo," diyor annem. |  |
| 28 | "Who is that? | "O kim?" |  |
| 29 | Give her the phone." | "Telefonu ona ver." | her → ona |
| 30 | Leo gives Mrs Hill the phone. | Leo, telefonu Bayan Hill’e uzatır. | mrs → Bayan Hill; hill → Bayan Hill |
| 31 | Now Mum calls every evening. | Artık annem her akşam arıyor. | calls → aramak; evening → akşam |
| 32 | But she does not call Leo. | Ancak Leo’yu aramıyor. | does → -mez, -maz; not → -mez, -maz; call → aramak |
| 33 | She calls Mrs Hill. | Bayan Hill’i arıyor. | calls → aramak; mrs → Bayan Hill; hill → Bayan Hill |
| 34 | "What did he eat today?" she asks. | "Bugün ne yedi?" diye soruyor. | did → geçmiş zaman sorusu |
| 35 | Mrs Hill always knows. | Bayan Hill her şeyi bilir. | mrs → Bayan Hill; hill → Bayan Hill |
| 36 | She cooks for two now. | Artık iki kişilik yemek pişiriyor. | two → iki |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 41, doğru %63): What is Leo's dinner?
- Chicken and rice
- Fish and salad
- ✓ Bread with ketchup
- Soup
- *Açıklama:* "It is bread with ketchup."

**S2** (çoktan seçmeli · müşteri cevabı 41, doğru %93): Whose dinner does Leo show to Mum?
- ✓ Mrs Hill's dinner
- His own dinner
- A friend's dinner
- Mum's dinner
- *Açıklama:* "Leo runs back with her dinner."

**S3** (doğru/yanlış · müşteri cevabı 41, doğru %56): Leo cooked the chicken and rice.
- True
- ✓ False
- *Açıklama:* "Mrs Hill, can I have your dinner?"

**S4** (çoktan seçmeli · müşteri cevabı 41, doğru %83): "Leo, I am hungry," she says. "Give me my ______."
- phone
- ✓ dinner
- money
- book
- *Açıklama:* "Give me my dinner."

**S5** (çoktan seçmeli · müşteri cevabı 41, doğru %71): Why does Mum call Mrs Hill every evening now?
- Because Leo has no phone
- ✓ Because Mrs Hill knows what Leo eats
- Because Mrs Hill is her sister
- Because the internet is bad
- *Açıklama:* Leo'nun yemeğini artık Mrs Hill pişiriyor; ne yediğini en iyi o biliyor.

# 1276 · One More Story / Bir Masal Daha

| Alan | Değer |
|---|---|
| Slug | `family-one-more-story` |
| Seviye | A1 |
| Kategori | Family |
| Dizi | — |
| Kelime / cümle | 175 / 43 |
| Kartta yazan süre | 2 dk |
| Yolculuk | starter-a1 2. durak (ücretsiz) |
| Erişim | her zaman açık |
| Ses | Christopher (ElevenLabs, İngiliz) · kliplerde: Christopher (ElevenLabs, İngiliz) |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/cover-family-one-more-story-1112.jpg |
| Eklenme / yayın | 2026-12-10 / 2026-12-11 |
| Müşteri okuru (tümü) | başlatan 46, bitiren 37, oran %80 |
| Yazar | Daily English Originals |
| Metin md5 | `f1507ef633fb76239aa7aef0cdcc614e` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** Dad has ten minutes
- **Açıklama (EN):** The match starts in ten minutes. Mia wants one more story, and then one more. Will Dad get to the match?
- **Açıklama (TR):** Maç on dakika sonra başlıyor. Mia bir masal daha istiyor, sonra bir tane daha. Baba maça yetişebilecek mi?
- **Özet:** The match starts in ten minutes. Mia wants one more story, and then one more. Will Dad get to the match?
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** Nora'nın bisküvileri gece kayboluyor. Bu akşam masasının altında bekleyecek.
- **Bildirim kancası:** Maça 10 dakika var — Mia bir masal daha istiyor. Baba maça yetişebilecek mi?

## Metin (İngilizce, okura gösterilen)

"One more story," Mia said.

Dad looked at the clock. The match started in ten minutes.

"It is late, Mia. Close your eyes."

"One more. A short one. Please, Dad."

Dad opened the book again. He read very fast.

"That was too fast," Mia said. "Read it again. Slowly."

Dad read it again. Outside, people shouted. The match was on.

"Was that a goal?" Mia asked.

"I don't know," Dad said. "I am here with you."

"Good. Now the story about the bear."

"Mia, no."

"It is very short."

It was not short. Dad read and read. The bed was warm. The room was quiet. Slowly, his eyes closed.

Mia looked at him. Dad was sleeping. She put her blanket on him. She turned off the light. Then she went to the TV.

In the morning, Dad opened his eyes. He was in Mia's bed. Mia sat next to him.

"Good morning, Dad. We won, two to one."

"You watched the match?"

"All of it. Now close your eyes. I will tell you the story."

## Metnin kayıtlı Türkçe çevirisi

"Bir masal daha," dedi Mia.

Babası saate baktı. Maç on dakika sonra başlıyordu.

"Geç oldu Mia. Gözlerini kapat."

"Bir tane daha. Kısa bir tane. Lütfen baba."

Babası kitabı yeniden açtı. Çok hızlı okudu.

"Bu çok hızlıydı," dedi Mia. "Bir daha oku. Yavaş yavaş."

Babası bir daha okudu. Dışarıda insanlar bağırdı. Maç başlamıştı.

"Gol mü oldu?" diye sordu Mia.

"Bilmiyorum," dedi babası. "Ben burada, seninleyim."

"Güzel. Şimdi ayı masalı."

"Mia, hayır."

"Çok kısa."

Kısa değildi. Babası okudu, okudu. Yatak sıcaktı. Oda sessizdi. Gözleri yavaş yavaş kapandı.

Mia ona baktı. Babası uyuyordu. Battaniyesini onun üstüne örttü. Işığı kapattı. Sonra televizyonun başına gitti.

Sabah babası gözlerini açtı. Mia'nın yatağındaydı. Mia yanında oturuyordu.

"Günaydın baba. Kazandık, iki bir."

"Maçı sen mi izledin?"

"Hepsini. Şimdi gözlerini kapat. Sana masalını anlatacağım."

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | "One more story," Mia said. | "Bir hikâye daha," dedi Mia. | more → daha |
| 2 | Dad looked at the clock. | Babam saate baktı. |  |
| 3 | The match started in ten minutes. | Maç on dakika sonra başladı. | match → maç; ten → on |
| 4 | "It is late, Mia. | "Saat geç oldu, Mia. | late → geç |
| 5 | Close your eyes." | "Gözlerini kapat." | eyes → göz |
| 6 | "One more. | "Bir tane daha. | more → daha |
| 7 | A short one. | Kısa bir yazı. | one → tane |
| 8 | Please, Dad." | "Lütfen, baba." |  |
| 9 | Dad opened the book again. | Babam kitabı tekrar açtı. |  |
| 10 | He read very fast. | Çok hızlı okuyordu. | fast → hızlıca |
| 11 | "That was too fast," Mia said. | "Bu çok hızlıydı," dedi Mia. | too → fazla; fast → hızlı |
| 12 | "Read it again. | "Bir kez daha oku. |  |
| 13 | Slowly." | "Yavaşça." |  |
| 14 | Dad read it again. | Babam onu bir kez daha okudu. |  |
| 15 | Outside, people shouted. | Dışarıda insanlar bağırıyordu. | people → insanlar |
| 16 | The match was on. | Maç başlamıştı. | match → maç; was → yayında olmak; on → yayında olmak |
| 17 | "Was that a goal?" | "O bir gol müydü?" | goal → gol |
| 18 | Mia asked. | Mia sordu. |  |
| 19 | "I don't know," Dad said. | "Bilmiyorum," dedi babam. | don't → bilmiyorum; know → bilmiyorum |
| 20 | "I am here with you." | "Ben de sizinle birlikteyim." |  |
| 21 | "Good. | "Güzel. |  |
| 22 | Now the story about the bear." | "Şimdi de ayıyla ilgili hikâye." |  |
| 23 | "Mia, no." | "Mia, hayır." |  |
| 24 | "It is very short." | "Çok kısa." |  |
| 25 | It was not short. | Kısa değildi. | not → değil |
| 26 | Dad read and read. | Babam durmadan okurdu. |  |
| 27 | The bed was warm. | Yatak sıcaktı. | bed → yatak; warm → sıcak |
| 28 | The room was quiet. | Oda sessizdi. |  |
| 29 | Slowly, his eyes closed. | Gözleri yavaşça kapandı. | eyes → göz; closed → kapanmak |
| 30 | Mia looked at him. | Mia ona baktı. | him → ona |
| 31 | Dad was sleeping. | Babam uyuyordu. |  |
| 32 | She put her blanket on him. | Battaniyesini onun üzerine örttü. | her → onun (kadın); blanket → battaniye; him → ona |
| 33 | She turned off the light. | Işığı kapattı. |  |
| 34 | Then she went to the TV. | Sonra televizyonun yanına gitti. |  |
| 35 | In the morning, Dad opened his eyes. | Sabah, babam gözlerini açtı. | eyes → göz |
| 36 | He was in Mia's bed. | Mia'nın yatağındaydı. | bed → yatak |
| 37 | Mia sat next to him. | Mia onun yanına oturdu. |  |
| 38 | "Good morning, Dad. | "Günaydın, baba. | good → günaydın; morning → günaydın |
| 39 | We won, two to one." | "İki bir kazandık." | two → iki; to → (skorda) karşı |
| 40 | "You watched the match?" | "Maçı izledin mi?" | watched → seyretmek; match → maç |
| 41 | "All of it. | "Hepsi. |  |
| 42 | Now close your eyes. | Şimdi gözlerini kapat. | close → kapatmak; eyes → göz |
| 43 | I will tell you the story." | "Sana bu hikayeyi anlatacağım." | will → -ecek/-acak; tell → anlatmak; you → sana |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 30, doğru %77): What does Dad want to do?
- Read a new book
- ✓ Watch the match
- Go to bed early
- Cook dinner
- *Açıklama:* "Dad looked at the clock. The match started in ten minutes."

**S2** (çoktan seçmeli · müşteri cevabı 30, doğru %77): Which story does Mia ask for last?
- ✓ The story about the bear
- The story about the match
- The story about Dad
- The story about the clock
- *Açıklama:* "Good. Now the story about the bear."

**S3** (doğru/yanlış · müşteri cevabı 30, doğru %87): Mia fell asleep before Dad.
- True
- ✓ False
- *Açıklama:* "Mia looked at him. Dad was sleeping."

**S4** (çoktan seçmeli · müşteri cevabı 30, doğru %63): "It was not ______. Dad read and read."
- late
- warm
- ✓ short
- fast
- *Açıklama:* "It was not short. Dad read and read."

**S5** (çoktan seçmeli · müşteri cevabı 30, doğru %93): Why did Dad not see the match?
- ✓ Because he fell asleep in Mia's bed
- Because Mia turned off the TV
- Because the match was in the morning
- Because the TV was broken
- *Açıklama:* Babası masal okurken Mia'nın yatağında uyuyakaldı; maçı Mia izledi.

# 1278 · Who Ate My Biscuits? / Bisküvileri Kim Yedi?

| Alan | Değer |
|---|---|
| Slug | `mystery-who-ate-my-biscuits` |
| Seviye | A1 |
| Kategori | Mystery |
| Dizi | — |
| Kelime / cümle | 190 / 35 |
| Kartta yazan süre | 2 dk |
| Yolculuk | starter-a1 3. durak (ücretsiz) |
| Erişim | günlük ücretsiz havuz |
| Ses | Christopher (ElevenLabs, İngiliz) · kliplerde: Christopher (ElevenLabs, İngiliz) |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/cover-mystery-who-ate-my-biscuits-1112.jpg |
| Eklenme / yayın | 2026-12-10 / 2026-12-11 |
| Müşteri okuru (tümü) | başlatan 18, bitiren 16, oran %89 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `f7d20e6f34d127f031f863e4893d80c1` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** A box, a desk, two shoes
- **Açıklama (EN):** Nora has just started a new job. At night, her mother's biscuits disappear from her desk. This evening she is not going home.
- **Açıklama (TR):** Nora işe yeni başladı. Annesinin bisküvileri gece çekmecesinden kayboluyor. Bu akşam eve gitmeyecek.
- **Özet:** Nora has just started a new job. At night, her mother's biscuits disappear from her desk. This evening she is not going home.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** Nina bir şey anlatmak istiyor. Paul maçta. Sonra bütün ışıklar sönüyor.
- **Bildirim kancası:** Bisküvileri kim yiyor? — Nora bu akşam eve gitmiyor. Masasının altında bekleyecek.

## Metin (İngilizce, okura gösterilen)

On Monday, Nora puts her mother's biscuits on the big table.

Ben takes three. "Very good," he says.

"Not for me," says Mr Ross, the boss. He looks at his big black shoes.

In the evening, Nora puts the blue box in her desk.

On Tuesday morning, the box is empty.

Nora looks. There are crumbs on her chair. So somebody sat here.

She looks at Ben. There are crumbs on his shirt too.

"Not me," Ben says. "Maybe it was a mouse."

"A mouse can't open a box, Ben."

That evening, everybody goes home. Nora does not. She puts new biscuits in the box. Then she sits under her desk and waits.

At seven, the light comes on. Nora sees two big black shoes.

The box opens. A phone rings.

"Yes, dear," a man says. "Only salad today."

Nora knows those shoes. She knows the voice too. It is Mr Ross.

She does not come out.

On Wednesday morning, there are expensive chocolates in the blue box. There is a note too.

"Please don't tell my wife."

Nora takes a pen. She writes two words under it.

"More chocolate."

## Metnin kayıtlı Türkçe çevirisi

Pazartesi günü Nora annesinin bisküvilerini büyük masaya koyuyor.

Ben üç tane alıyor. "Çok güzel," diyor.

"Ben almayayım," diyor patron Bay Ross. Büyük siyah ayakkabılarına bakıyor.

Akşam Nora mavi kutuyu çekmecesine koyuyor.

Salı sabahı kutu boş.

Nora bakıyor. Sandalyesinde kırıntılar var. Demek biri buraya oturmuş.

Ben'e bakıyor. Onun gömleğinde de kırıntılar var.

"Ben değilim," diyor Ben. "Belki fareydi."

"Fare kutu açamaz, Ben."

O akşam herkes eve gidiyor. Nora gitmiyor. Kutuya yeni bisküviler koyuyor. Sonra masasının altına oturup bekliyor.

Saat yedide ışık yanıyor. Nora iki büyük siyah ayakkabı görüyor.

Kutu açılıyor. Bir telefon çalıyor.

"Evet canım," diyor bir adam. "Bugün yalnızca salata."

Nora o ayakkabıları tanıyor. Sesi de tanıyor. Bu Bay Ross.

Dışarı çıkmıyor.

Çarşamba sabahı mavi kutuda pahalı çikolatalar var. Bir de not var.

"Lütfen eşime söyleme."

Nora bir kalem alıyor. Altına iki kelime yazıyor.

"Daha çok çikolata."

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | On Monday, Nora puts her mother's biscuits on the big table. | Pazartesi günü Nora, annesinin kurabiyelerini büyük masanın üzerine koyar. | on → pazartesi günü; monday → pazartesi günü; her → onun (kadın); biscuits → bisküvi |
| 2 | Ben takes three. | Ben üç tane alır. | three → üç |
| 3 | "Very good," he says. | "Çok iyi," diyor. |  |
| 4 | "Not for me," says Mr Ross, the boss. | "Bana göre değil," diyor patron Bay Ross. | not → değil; me → ben; boss → patron |
| 5 | He looks at his big black shoes. | Kocaman siyah ayakkabılarına bakıyor. | shoes → ayakkabı |
| 6 | In the evening, Nora puts the blue box in her desk. | Akşamüstü Nora, mavi kutuyu masasına koyar. | blue → mavi; box → kutu; her → onun (kadın) |
| 7 | On Tuesday morning, the box is empty. | Salı sabahı kutu boştur. | on → salı sabahı; tuesday → salı sabahı; morning → salı sabahı; box → kutu; empty → boş |
| 8 | Nora looks. | Nora bakar. |  |
| 9 | There are crumbs on her chair. | Sandalyesinde kırıntılar var. | there → var; are → var; crumbs → kırıntı; her → onun (kadın); chair → sandalye |
| 10 | So somebody sat here. | Demek ki biri burada oturmuş. | so → demek ki |
| 11 | She looks at Ben. | Ben’e bakıyor. |  |
| 12 | There are crumbs on his shirt too. | Gömleğinde de kırıntılar var. | there → var; are → var; crumbs → kırıntı; too → de/da |
| 13 | "Not me," Ben says. | "Ben değilim," diyor Ben. | not → değil; me → ben |
| 14 | "Maybe it was a mouse." | "Belki de bir fareydi." |  |
| 15 | "A mouse can't open a box, Ben." | "Bir fare bir kutuyu açamaz, Ben." | box → kutu |
| 16 | That evening, everybody goes home. | O akşam herkes evine gider. | evening → akşam |
| 17 | Nora does not. | Nora öyle düşünmüyor. | does → gitmez; not → gitmez |
| 18 | She puts new biscuits in the box. | Kutuya yeni kurabiyeler koyuyor. | biscuits → bisküvi; box → kutu |
| 19 | Then she sits under her desk and waits. | Sonra masasının altına oturur ve bekler. | her → onun (kadın); waits → beklemek |
| 20 | At seven, the light comes on. | Saat yedi olduğunda ışık yanar. | at → (belli bir saatte); seven → yedi; comes → yanmak; on → yanmak |
| 21 | Nora sees two big black shoes. | Nora iki büyük siyah ayakkabı görüyor. | two → iki; shoes → ayakkabı |
| 22 | The box opens. | Kutu açılıyor. | box → kutu; opens → açılmak |
| 23 | A phone rings. | Bir telefon çalar. | rings → çalmak |
| 24 | "Yes, dear," a man says. | "Evet, canım," diyor bir adam. | yes → evet |
| 25 | "Only salad today." | "Bugün sadece salata." |  |
| 26 | Nora knows those shoes. | Nora o ayakkabıları tanıyor. | knows → tanımak; shoes → ayakkabı |
| 27 | She knows the voice too. | O da o sesi tanıyor. | knows → tanımak; voice → ses; too → de/da |
| 28 | It is Mr Ross. | O, Bay Ross’tur. |  |
| 29 | She does not come out. | Dışarı çıkmıyor. | does → -mez, -maz; not → -mez, -maz |
| 30 | On Wednesday morning, there are expensive chocolates in the blue box. | Çarşamba sabahı, mavi kutuda pahalı çikolatalar var. | on → çarşamba sabahı; wednesday → çarşamba sabahı; morning → çarşamba sabahı; there → var; are → var; expensive → pahalı; blue → mavi; box → kutu |
| 31 | There is a note too. | Bir not da var. | there → var; is → var; note → not; too → de/da |
| 32 | "Please don't tell my wife." | "Lütfen karıma söyleme." | don't → söyleme; tell → söyleme; wife → eş |
| 33 | Nora takes a pen. | Nora bir kalem alır. | pen → kalem |
| 34 | She writes two words under it. | Bunun altına iki kelime yazıyor. | two → iki |
| 35 | "More chocolate." | "Biraz daha çikolata." |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 11, doğru %64): Who says "Not for me" on Monday?
- Ben
- Nora
- ✓ Mr Ross
- Nora's mother
- *Açıklama:* "Not for me," says Mr Ross, the boss.

**S2** (çoktan seçmeli · müşteri cevabı 11, doğru %91): Where does Nora wait in the evening?
- Behind the door
- ✓ Under her desk
- In the kitchen
- At home
- *Açıklama:* "Then she sits under her desk and waits."

**S3** (doğru/yanlış · müşteri cevabı 11, doğru %55 — ESKİ soruya ait, soru 24 Ara'da değişti): Mr Ross opens the box on Tuesday evening.
- ✓ True
- False
- *Açıklama:* Salı akşamı kutu açılıyor; Nora sesi ve ayakkabıları tanıyor: "It is Mr Ross."

**S4** (çoktan seçmeli · müşteri cevabı 11, doğru %55): "A mouse ______ open a box, Ben."
- can
- ✓ can't
- is
- don't
- *Açıklama:* "A mouse can't open a box, Ben."

**S5** (çoktan seçmeli · müşteri cevabı 11, doğru %64 — ESKİ soruya ait, soru 24 Ara'da değişti): Who must not know about the biscuits?
- Ben
- Nora
- Nora's mother
- ✓ Mr Ross's wife
- *Açıklama:* Notta yazıyor: "Please don't tell my wife."

# 1277 · Lights Out / Işıklar Söndü

| Alan | Değer |
|---|---|
| Slug | `daily-life-lights-out` |
| Seviye | A1 |
| Kategori | Daily Life |
| Dizi | — |
| Kelime / cümle | 192 / 40 |
| Kartta yazan süre | 2 dk |
| Yolculuk | starter-a1 4. durak (ücretsiz) |
| Erişim | günlük ücretsiz havuz |
| Ses | Christopher (ElevenLabs, İngiliz) · kliplerde: Christopher (ElevenLabs, İngiliz) |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/cover-daily-life-lights-out-1112.jpg |
| Eklenme / yayın | 2026-12-10 / 2026-12-11 |
| Müşteri okuru (tümü) | başlatan 14, bitiren 12, oran %86 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `8c791a64c9cfb91bda0c67d18b31dfd0` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** One minute, Nina
- **Açıklama (EN):** Nina has something to tell Paul. His answer is always the same: "One minute." Then all the lights in the house go out.
- **Açıklama (TR):** Nina'nın anlatacak bir şeyi var. Paul'ün cevabı hep aynı: "Bir dakika." Sonra evde bütün ışıklar sönüyor.
- **Özet:** Nina has something to tell Paul. His answer is always the same: "One minute." Then all the lights in the house go out.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** Işıklar neden söndü? — Nina bir şey anlatacaktı. Paul yine "Bir dakika" dedi.

## Metin (İngilizce, okura gösterilen)

"Paul?"

"One minute," Paul says. He looks at the match on TV.

"Paul, today at work—"

"One minute, Nina."

Nina does not say it again. She gets up and goes into the hall.

Click. The TV stops. The lights go out.

"The lights," Paul says.

Nina comes back with two candles. The room is dark and quiet. It is raining.

"Is it the grey box in the hall?" Paul says.

"No. I looked. It is the whole street."

They sit down. The rain is loud on the window.

"They want my drawings," Nina says. "For a children's book."

"The dog with the umbrella?"

"The dog with the umbrella."

"That is good," Paul says. "That is very good."

They talk for two hours, and the candles get small.

Before bed, Paul looks out of the hall window. Every house in the street has light. He opens the grey box. The black switch is down. He does not touch it.

The next evening, Nina is on the sofa with her phone.

"Nina? Today at work—"

"One minute."

Paul gets up and goes into the hall.

Click.

In the dark, Nina puts down her phone.

## Metnin kayıtlı Türkçe çevirisi

"Paul?"

"Bir dakika," diyor Paul. Televizyondaki maça bakıyor.

"Paul, bugün işte—"

"Bir dakika, Nina."

Nina bir daha söylemiyor. Kalkıp koridora çıkıyor.

Çıt. Televizyon kapanıyor. Işıklar sönüyor.

"Işıklar," diyor Paul.

Nina iki mumla geri geliyor. Oda karanlık ve sessiz. Yağmur yağıyor.

"Koridordaki gri kutudan mı?" diyor Paul.

"Hayır. Baktım. Bütün sokak böyle."

Oturuyorlar. Yağmur camda gürültüyle yağıyor.

"Çizimlerimi istiyorlar," diyor Nina. "Bir çocuk kitabı için."

"Şemsiyeli köpeği mi?"

"Şemsiyeli köpeği."

"Bu güzel," diyor Paul. "Bu çok güzel."

İki saat konuşuyorlar, mumlar da küçülüyor.

Yatmadan önce Paul koridor penceresinden dışarı bakıyor. Sokaktaki her evde ışık var. Gri kutuyu açıyor. Siyah şalter aşağıda. Ona dokunmuyor.

Ertesi akşam Nina koltukta, elinde telefonu.

"Nina? Bugün işte—"

"Bir dakika."

Paul kalkıp koridora çıkıyor.

Çıt.

Karanlıkta Nina telefonunu bırakıyor.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | "Paul?" |  |  |
| 2 | "One minute," Paul says. | "Bir dakika," der Paul. |  |
| 3 | He looks at the match on TV. | Televizyondaki maçı izliyor. | match → maç; on → televizyonda; tv → televizyonda |
| 4 | "Paul, today at work—" | "Paul, bugün iş yerinde—" |  |
| 5 | "One minute, Nina." | "Bir dakika, Nina." |  |
| 6 | Nina does not say it again. | Nina bunu bir daha söylemez. | does → -mez, -maz; not → -mez, -maz |
| 7 | She gets up and goes into the hall. | Ayağa kalkıp koridora çıkıyor. | hall → hol |
| 8 | Click. | Tıkla. | click → tık sesi |
| 9 | The TV stops. | Televizyon durur. |  |
| 10 | The lights go out. | Işıklar söner. | lights → ışıklar; go → sönmek; out → sönmek |
| 11 | "The lights," Paul says. | "Işıklar," diyor Paul. | lights → ışıklar |
| 12 | Nina comes back with two candles. | Nina iki mumla geri gelir. | two → iki |
| 13 | The room is dark and quiet. | Oda karanlık ve sessiz. | dark → karanlık |
| 14 | It is raining. | Yağmur yağıyor. | raining → yağmur yağmak |
| 15 | "Is it the grey box in the hall?" | "Koridordaki gri kutu mu?" | grey → gri kutu (elektrik kutusu); box → gri kutu (elektrik kutusu); hall → hol |
| 16 | Paul says. |  |  |
| 17 | "No. | "Hayır. |  |
| 18 | I looked. | Baktım. |  |
| 19 | It is the whole street." | "Bütün sokak öyle." |  |
| 20 | They sit down. | Otururlar. |  |
| 21 | The rain is loud on the window. | Yağmur, pencereye şiddetle vuruyor. | loud → gürültülü |
| 22 | "They want my drawings," Nina says. | "Çizimlerimi istiyorlar," diyor Nina. |  |
| 23 | "For a children's book." | "Bir çocuk kitabı için." |  |
| 24 | "The dog with the umbrella?" | "Şemsiyeli köpek mi?" | dog → köpek |
| 25 | "The dog with the umbrella." | "Şemsiyeli köpek." | dog → köpek |
| 26 | "That is good," Paul says. | "Bu iyi," diyor Paul. |  |
| 27 | "That is very good." | "Bu çok güzel." |  |
| 28 | They talk for two hours, and the candles get small. | İki saat boyunca sohbet ederler ve mumlar eriyip küçülür. | for → boyunca; two → iki; get → hale gelmek |
| 29 | Before bed, Paul looks out of the hall window. | Yatmadan önce Paul, koridor penceresinden dışarı bakar. | out → -den dışarı; of → -den dışarı; hall → hol |
| 30 | Every house in the street has light. | Sokaktaki her evde ışık yanıyor. |  |
| 31 | He opens the grey box. | Gri kutuyu açar. | grey → gri kutu (elektrik kutusu); box → gri kutu (elektrik kutusu) |
| 32 | The black switch is down. | Siyah anahtar aşağıda. | switch → şalter; down → inik |
| 33 | He does not touch it. | O ona dokunmaz. | does → -mez, -maz; not → -mez, -maz |
| 34 | The next evening, Nina is on the sofa with her phone. | Ertesi akşam, Nina kanepede telefonuyla oturuyor. | evening → akşam; her → onun (kadın) |
| 35 | "Nina? |  |  |
| 36 | Today at work—" | Bugün iş yerinde—" |  |
| 37 | "One minute." | "Bir dakika." |  |
| 38 | Paul gets up and goes into the hall. | Paul ayağa kalkar ve salona gider. | hall → hol |
| 39 | Click. | Tıkla. | click → tık sesi |
| 40 | In the dark, Nina puts down her phone. | Karanlıkta Nina telefonunu bir kenara koyar. | dark → karanlık; puts → elinden bırakmak; down → elinden bırakmak; her → onun (kadın) |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 14, doğru %86): What does Paul say when Nina wants to talk?
- "Tell me."
- ✓ "One minute."
- "Good night."
- "Not today."
- *Açıklama:* "One minute," Paul says. He looks at the match on TV.

**S2** (çoktan seçmeli · müşteri cevabı 14, doğru %93): What does Nina bring back?
- A glass of water
- Her phone
- ✓ Two candles
- A book
- *Açıklama:* "Nina comes back with two candles."

**S3** (doğru/yanlış · müşteri cevabı 14, doğru %36): The lights are out in the whole street.
- True
- ✓ False
- *Açıklama:* "Every house in the street has light."

**S4** (çoktan seçmeli · müşteri cevabı 14, doğru %79): "They want my ______," Nina says.
- candles
- ✓ drawings
- books
- lights
- *Açıklama:* "They want my drawings," Nina says.

**S5** (çoktan seçmeli · müşteri cevabı 14, doğru %57): Why do the lights go out?
- There is a problem in the street
- The TV is old
- ✓ Nina puts the switch down
- Paul puts the switch down
- *Açıklama:* Şalter aşağıda ve sokakta ışık var. Işıklar, Nina koridora çıkınca sönüyor.

# 916 · Two Cups / İki Bardak Çay

| Alan | Değer |
|---|---|
| Slug | `kitchen-table-two-cups` |
| Seviye | A1 |
| Kategori | Daily Life |
| Dizi | — |
| Kelime / cümle | 217 / 42 |
| Kartta yazan süre | 3 dk |
| Yolculuk | — |
| Erişim | her zaman açık |
| Ses | Jessa (ElevenLabs) · kliplerde: Google Charon, Jessa (ElevenLabs) |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/kitchen-table-two-cups.jpg |
| Eklenme / yayın | 2026-07-27 / — |
| Müşteri okuru (tümü) | başlatan 213, bitiren 171, oran %80 |
| Yazar | Daily English Originals |
| Metin md5 | `37e83f52d36ca3990d88b1129a73677d` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** He Comes at Six
- **Açıklama (EN):** Every morning at six I pour myself a cup of tea. The man who washes the stairs arrives at that exact hour too. This morning I poured two cups.
- **Açıklama (TR):** Her sabah altıda kendime bir bardak çay koyarım. Merdivenleri silen adam da tam o saatte gelir. Bu sabah iki bardak koydum.
- **Özet:** Every morning he makes one glass of tea and drinks it at the window. The man who cleans the stairs comes at the same time. This morning, the tea is not for one.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** Emma her sabah tilkiye biraz daha yaklaşıyor. Tilki her sabah kaçıyor. Şimdilik.
- **Bildirim kancası:** "Çay?" "Sonra." — Merdiveni silen adam çayı alacak mı? Bardaklar sıcak.

## Metin (İngilizce, okura gösterilen)

The man who cleans our stairs comes at six.

I make my tea at six too.

He has a blue bucket.

This morning I looked at him again. His shoes were wet. The rain was still on them.

I went to the kitchen. I put water in the pot. Two glasses this time.

I opened the door and stood on the stairs.

"Tea?" I said.

"Later," he said.

"It is hot now."

He looked up at the stairs above him. They were still dirty.

"Later," he said again.

I stood there with the two glasses. My hands were hot.

He looked at my hands. "Okay."

"Sugar?"

"No sugar."

He put the bucket down. He took the glass.

"The rain is bad today," I said.

"Very bad."

"Your shoes are wet."

"They are old shoes," he said.

Outside, the sea was grey and flat.

We drank our tea on the stairs. Nobody talked. A door opened downstairs and closed again.

He gave me the empty glass. "Good tea," he said. Then he took his bucket and went down.

I washed the two glasses. My bus was gone.

I put them on the table, next to each other.

Tomorrow I will make tea at six. I will make two glasses.

Then I took my bag and went to work.

## Metnin kayıtlı Türkçe çevirisi

Merdivenlerimizi temizleyen adam altıda gelir.

Ben de çayımı altıda yaparım.

Mavi bir kovası var.

Bu sabah ona bir daha baktım. Ayakkabıları ıslaktı. Yağmur hâlâ üstlerindeydi.

Mutfağa gittim. Çaydanlığa su koydum. Bu kez iki bardak.

Kapıyı açtım, merdivene çıktım.

"Çay?" dedim.

"Sonra," dedi.

"Şimdi sıcak."

Yukarıdaki merdivenlere baktı. Hâlâ kirliydiler.

"Sonra," dedi yine.

İki bardakla orada durdum. Ellerim yanıyordu.

Ellerime baktı. "Tamam."

"Şeker?"

"Şekersiz."

Kovayı yere bıraktı. Bardağı aldı.

"Yağmur bugün fena," dedim.

"Çok fena."

"Ayakkabıların ıslak."

"Eski ayakkabı," dedi.

Dışarıda deniz gri ve dümdüzdü.

Çayımızı merdivende içtik. Kimse konuşmadı. Aşağıda bir kapı açıldı, sonra kapandı.

Boş bardağı bana verdi. "Güzel çay," dedi. Sonra kovasını aldı ve aşağı indi.

İki bardağı yıkadım. Otobüsüm gitmişti.

Masaya, yan yana koydum.

Yarın çayı altıda yapacağım. İki bardak yapacağım.

Sonra çantamı alıp işe gittim.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | The man who cleans our stairs comes at six. | Merdivenlerimizi temizleyen adam saat altıda geliyor. | who → (…yapan) kişi |
| 2 | I make my tea at six too. | Ben de saat altıda çayımı yaparım. |  |
| 3 | He has a blue bucket. | Mavi bir kovası var. |  |
| 4 | This morning I looked at him again. | Bu sabah ona bir kez daha baktım. |  |
| 5 | His shoes were wet. | Ayakkabıları ıslaktı. |  |
| 6 | The rain was still on them. | Yağmur hâlâ üzerlerine yağıyordu. |  |
| 7 | I went to the kitchen. | Mutfağa gittim. |  |
| 8 | I put water in the pot. | Tencereye su koydum. | pot → demlik |
| 9 | Two glasses this time. | Bu sefer iki bardak. | glasses → bardak; time → sefer |
| 10 | I opened the door and stood on the stairs. | Kapıyı açtım ve merdivenlerde durdum. | opened → açmak |
| 11 | "Tea?" | "Çay?" |  |
| 12 | I said. | Dedim. |  |
| 13 | "Later," he said. | "Sonra," dedi. |  |
| 14 | "It is hot now." | "Şu anda hava sıcak." |  |
| 15 | He looked up at the stairs above him. | Yukarıdaki merdivenlere doğru baktı. | above → yukarıdaki |
| 16 | They were still dirty. | Hâlâ kirliydiler. |  |
| 17 | "Later," he said again. | "Sonra," dedi yine. |  |
| 18 | I stood there with the two glasses. | Orada iki bardakla öylece durdum. | glasses → bardak |
| 19 | My hands were hot. | Ellerim sıcaktı. |  |
| 20 | He looked at my hands. | Ellerime baktı. |  |
| 21 | "Okay." | "Tamam." |  |
| 22 | "Sugar?" | "Şeker?" |  |
| 23 | "No sugar." | "Şeker yok." |  |
| 24 | He put the bucket down. | Kovayı yere bıraktı. |  |
| 25 | He took the glass. | Bardağı aldı. | glass → bardak |
| 26 | "The rain is bad today," I said. | "Bugün yağmur çok şiddetli," dedim. |  |
| 27 | "Very bad." | "Çok kötü." |  |
| 28 | "Your shoes are wet." | "Ayakkabıların ıslak." |  |
| 29 | "They are old shoes," he said. | "Bunlar eski ayakkabılar," dedi. | old → eski |
| 30 | Outside, the sea was grey and flat. | Dışarıda deniz gri ve dalgasızdı. | outside → dışarıda; flat → durgun, dalgasız |
| 31 | We drank our tea on the stairs. | Çayımızı merdivenlerde içtik. |  |
| 32 | Nobody talked. | Kimse konuşmadı. |  |
| 33 | A door opened downstairs and closed again. | Alt katta bir kapı açıldı ve tekrar kapandı. | opened → açılmak; closed → kapanmak |
| 34 | He gave me the empty glass. | Bana boş bardağı uzattı. | glass → bardak |
| 35 | "Good tea," he said. | "Çay güzelmiş," dedi. |  |
| 36 | Then he took his bucket and went down. | Sonra kovasını alıp aşağı indi. |  |
| 37 | I washed the two glasses. | İki bardağı yıkadım. | glasses → bardak |
| 38 | My bus was gone. | Otobüsüm gitmişti. | gone → gitmiş |
| 39 | I put them on the table, next to each other. | Onları masanın üzerine, yan yana koydum. |  |
| 40 | Tomorrow I will make tea at six. | Yarın saat altıda çay demleyeceğim. |  |
| 41 | I will make two glasses. | İki bardak hazırlayacağım. | glasses → bardak |
| 42 | Then I took my bag and went to work. | Sonra çantamı alıp işe gittim. |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 139, doğru %60): What does the man bring with him?
- ✓ A blue bucket
- A bag of bread
- Two glasses
- An umbrella
- *Açıklama:* "He has a blue bucket."

**S2** (çoktan seçmeli · müşteri cevabı 139, doğru %73): What does the narrator notice before making a second glass of tea?
- ✓ The man's shoes were wet
- The man asked for a glass of tea
- The narrator was very thirsty
- A sister was coming to visit
- *Açıklama:* İki bardak, ıslak ayakkabılara ikinci bakıştan sonra gelir. Metin sebebi söylemez, sırayı gösterir.

**S3** (doğru/yanlış · müşteri cevabı 139, doğru %85): The man takes his tea with sugar.
- True
- ✓ False
- *Açıklama:* "Sugar?" — "No sugar."

**S4** (tür 3 · henüz müşteri cevabı yok): His shoes were ______.
- ✓ wet
- dry
- new
- blue
- *Açıklama:* Metinde: "His shoes were wet."

# 1083 · Thirty-One Mornings / Her Sabah Aynı Tilki

| Alan | Değer |
|---|---|
| Slug | `nature-thirty-one-mornings-v2` |
| Seviye | A1 |
| Kategori | Nature |
| Dizi | — |
| Kelime / cümle | 254 / 39 |
| Kartta yazan süre | 2 dk |
| Yolculuk | — |
| Erişim | günlük ücretsiz havuz |
| Ses | Jessa (ElevenLabs) · kliplerde: Google Vindemiatrix, Jessa (ElevenLabs) |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/nature-thirty-one-mornings-v2.jpg |
| Eklenme / yayın | 2026-08-08 / — |
| Müşteri okuru (tümü) | başlatan 123, bitiren 88, oran %72 |
| Yazar | Daily English Originals |
| Metin md5 | `56fc985fff1c0f3eff01ff64777343bf` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** Forty Steps, Then Ten
- **Açıklama (EN):** Every morning, Emma sees the same fox in the same spot in the forest. Every morning, she gets one step closer. Today is the thirty-first morning.
- **Açıklama (TR):** Emma her sabah ormanda aynı yerde aynı tilkiyi görüyor. Her sabah bir adım daha yaklaşıyor. Bugün otuz birinci sabah.
- **Özet:** Every morning Emma sees the fox at the same place in the forest. Every morning she takes one step closer. Day thirty-one.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** Final sabahı hoca isimleri okuyor. Tom'un adı listede yok. Babası çitin arkasında bekliyor.
- **Bildirim kancası:** Tilkinin sınırı — Arada 40 adım var. Ya bir adım daha?

## Metin (İngilizce, okura gösterilen)

The fox is always at the big rock. Every morning, at seven, Emma walks in the forest, and the fox is there. Day one: it sees her and runs. Day two: it runs. Day three: it runs, but late.

Emma starts to count steps. Day seven, she stops at forty steps from the rock. The fox looks at her. It does not run. Forty steps is fine. Thirty-nine is not. She tries. It runs.

She walks the same path every day. Same shoes, same hour, same slow walk. She learns the fox's rules. No fast hands. No looking in its eyes for a long time. Stand still, look at the trees, be boring. Emma is very good at being boring now.

Day fifteen: thirty steps. Day twenty-two: twenty steps. The fox eats something small in the grass and watches her with one eye. Rain comes one morning; she goes anyway. The fox is under the rock, dry and orange, and she stands in the rain, wet and stupid, and laughs very quietly. The fox does not run from a quiet laugh. Now she knows that too.

Day thirty-one. Ten steps. The fox sits. Emma sits too, on the wet grass, very slowly. The forest makes its morning sounds. Birds up high. Water somewhere. The fox closes its eyes for one second — one whole second — with Emma there, ten steps away.

Then it stands, walks along the rock, and is gone between the trees.

Emma stays on the grass. Tomorrow: nine steps. Maybe.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | The fox is always at the big rock. | Tilkisi her zaman o büyük kayanın yanındadır. |  |
| 2 | Every morning, at seven, Emma walks in the forest, and the fox is there. | Her sabah saat yedide Emma ormanda yürüyüşe çıkar ve tilki de oradadır. |  |
| 3 | Day one: it sees her and runs. | İlk gün: Onu görür ve kaçar. | one → bir |
| 4 | Day two: it runs. | İkinci gün: Çalışıyor. |  |
| 5 | Day three: it runs, but late. | Üçüncü gün: Çalışıyor, ama gecikmeli. |  |
| 6 | Emma starts to count steps. | Emma adımlarını saymaya başlar. |  |
| 7 | Day seven, she stops at forty steps from the rock. | Yedinci gün, kayadan kırk adım uzaklıkta durur. |  |
| 8 | The fox looks at her. | Tilkisi ona bakıyor. |  |
| 9 | It does not run. | Çalışmıyor. |  |
| 10 | Forty steps is fine. | Kırk adım yeterli. | fine → olur, yeterli |
| 11 | Thirty-nine is not. | Otuz dokuz değil. |  |
| 12 | She tries. | Elinden geleni yapıyor. |  |
| 13 | It runs. | Çalışıyor. |  |
| 14 | She walks the same path every day. | Her gün aynı yolu yürüyor. |  |
| 15 | Same shoes, same hour, same slow walk. | Aynı ayakkabılar, aynı saat, aynı yavaş yürüyüş. |  |
| 16 | She learns the fox's rules. | Tatil kurallarını öğrenir. |  |
| 17 | No fast hands. | Hızlı eller yok. | no → yok |
| 18 | No looking in its eyes for a long time. | Uzun süre gözlerine bakmamak. | no → yok |
| 19 | Stand still, look at the trees, be boring. | Hareketsiz dur, ağaçlara bak, sıkıcı ol. | still → kıpırdamadan |
| 20 | Emma is very good at being boring now. | Emma artık sıkıcı olmakta oldukça başarılı. |  |
| 21 | Day fifteen: thirty steps. | On beşinci gün: otuz adım. |  |
| 22 | Day twenty-two: twenty steps. | Yirmi ikinci gün: yirmi adım. |  |
| 23 | The fox eats something small in the grass and watches her with one eye. | Tilkisi çimlerdeki küçük bir şeyi yiyor ve tek gözüyle onu izliyor. | one → bir |
| 24 | Rain comes one morning; she goes anyway. | Bir sabah yağmur yağar; o yine de gider. | one → bir; anyway → yine de |
| 25 | The fox is under the rock, dry and orange, and she stands in the rain, wet and stupid, and laughs very quietly. | Tilkisi kayanın altında, kuru ve turuncu; o ise yağmurun altında, ıslak ve aptal bir halde duruyor ve çok sessizce gülüyor. |  |
| 26 | The fox does not run from a quiet laugh. | Timsah, sessiz bir kahkahadan kaçmaz. |  |
| 27 | Now she knows that too. | Artık o da bunu biliyor. |  |
| 28 | Day thirty-one. | Otuz birinci gün. |  |
| 29 | Ten steps. | On adım. |  |
| 30 | The fox sits. | Tilkisi oturuyor. |  |
| 31 | Emma sits too, on the wet grass, very slowly. | Emma da ıslak çimlerin üzerine, çok yavaşça oturur. |  |
| 32 | The forest makes its morning sounds. | Orman sabah seslerini duyuruyor. | sounds → ses |
| 33 | Birds up high. | Yüksekte uçan kuşlar. |  |
| 34 | Water somewhere. | Bir yerlerde su var. |  |
| 35 | The fox closes its eyes for one second — one whole second — with Emma there, ten steps away. | Tilki, Emma on adım ötedeyken gözlerini bir saniye — tam bir saniye — kapatır. | one → bir; whole → tam, koca; second → saniye; away → uzakta |
| 36 | Then it stands, walks along the rock, and is gone between the trees. | Sonra orada durur, kayanın üzerinde yürür ve ağaçların arasında kaybolur. | along → boyunca |
| 37 | Emma stays on the grass. | Emma çimlerin üzerinde kalıyor. |  |
| 38 | Tomorrow: nine steps. | Yarın: dokuz adım. |  |
| 39 | Maybe. | Belki. |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 74, doğru %91): What does Emma count?
- ✓ Steps to the rock
- Birds in the trees
- Days without rain
- Stones on the path
- *Açıklama:* "Emma starts to count steps."

**S2** (çoktan seçmeli · müşteri cevabı 74, doğru %53): What happens at thirty-nine steps on day seven?
- ✓ The fox runs
- The fox sleeps
- The fox sits down
- The fox comes closer
- *Açıklama:* "Forty steps is fine. Thirty-nine is not. She tries. It runs."

**S3** (doğru/yanlış · müşteri cevabı 74, doğru %89): When it rains, Emma stays at home.
- True
- ✓ False
- *Açıklama:* "Rain comes one morning; she goes anyway."

**S4** (çoktan seçmeli · müşteri cevabı 74, doğru %54): What does the fox do on day thirty-one?
- ✓ It closes its eyes for one second
- It runs away at once into the trees
- It makes a loud sound and leaves
- It comes and sits next to Emma
- *Açıklama:* "The fox closes its eyes for one second — one whole second — with Emma there."

# 124 · First Ramadan in London / Londra’da İlk Ramazan

| Alan | Değer |
|---|---|
| Slug | `first-ramadan-in-london` |
| Seviye | A1 |
| Kategori | Culture |
| Dizi | — |
| Kelime / cümle | 137 / 17 |
| Kartta yazan süre | 3 dk |
| Yolculuk | — |
| Erişim | günlük ücretsiz havuz |
| Ses | Christopher (ElevenLabs, İngiliz) · kliplerde: Google Charon, Christopher (ElevenLabs, İngiliz) |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/cover-first-ramadan-in-london-2611.jpg |
| Eklenme / yayın | 2026-01-13 / — |
| Müşteri okuru (tümü) | başlatan 121, bitiren 109, oran %90 |
| Yazar | Daily English |
| Metin md5 | `e322a99afd95445df1cf369a4b0593a0` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** Alone at the Suhur Table
- **Açıklama (EN):** His first Ramadan away from family: in London, Ahmed gets up alone for suhur, and in class he has to explain why he isn't eating lunch.
- **Açıklama (TR):** Ailesinden uzakta ilk Ramazan: Ahmed, Londra'da sahura tek başına kalkıyor ve sınıfta neden öğle yemeği yemediğini anlatmak zorunda.
- **Özet:** A student experiences his first Ramadan away from home.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** Her sabah altıda biri çay koyuyor, biri merdiven siliyor. Bu sabah masada iki bardak var.
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

This is Ahmed's first Ramadan in London. He moved here three months ago for university. Back home in Egypt, Ramadan was always special with family and friends. Here in London, everything feels different. Ahmed wakes up early for suhur, the pre-dawn meal. He makes simple food: dates, bread, and tea. The house is quiet. His flatmates are still sleeping. After eating, he prays and reads the Quran. During the day, Ahmed attends lectures at university. He doesn't tell many people that he is fasting. Some classmates ask why he doesn't eat lunch. Ahmed explains about Ramadan and fasting. They are curious and ask more questions. In the evening, Ahmed breaks his fast alone in his room. He misses his family's big iftar dinners. But he calls home every day, and his mother's voice makes him feel better.

## Metnin kayıtlı Türkçe çevirisi

Bu Ahmed'in Londra'daki ilk Ramazanı. Üniversite için üç ay önce buraya taşındı. Mısır'daki evinde Ramazan hep aile ve arkadaşlarla özeldi. Burada Londra'da her şey farklı hissettiriyor. Ahmed sahur için erken uyanıyor. Basit yiyecekler yapıyor: hurma, ekmek ve çay. Ev sessiz. Ev arkadaşları hâlâ uyuyor. Yemekten sonra namaz kılıyor ve Kuran okuyor. Gün boyunca üniversitede derslere katılıyor. Oruçlu olduğunu pek kimseye söylemiyor. Bazı sınıf arkadaşları neden öğle yemeği yemediğini soruyor. Ahmed Ramazan ve orucun ne olduğunu açıklıyor. Merak ediyorlar ve daha çok soru soruyorlar. Akşam Ahmed odasında tek başına oruç açıyor. Ailesinin büyük iftar yemeklerini özlüyor. Ama her gün eve telefon ediyor ve annesinin sesi onu daha iyi hissettiriyor.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | This is Ahmed's first Ramadan in London. | Bu Ahmed'in Londra'daki ilk Ramazanı. |  |
| 2 | He moved here three months ago for university. | Üç ay önce üniversite için buraya taşındı. |  |
| 3 | Back home in Egypt, Ramadan was always special with family and friends. | Mısır'daki evimizde, Ramazan her zaman aile ve arkadaşlarla özeldi. | back → memlekette |
| 4 | Here in London, everything feels different. | Burada, Londra'da her şey farklı hissettiriyor. |  |
| 5 | Ahmed wakes up early for suhur, the pre-dawn meal. | Ahmed, şafak öncesi yemeği olan sahur için erken kalkıyor. |  |
| 6 | He makes simple food: dates, bread, and tea. | Basit yiyecekler yapıyor: hurma, ekmek ve çay. | dates → hurma |
| 7 | The house is quiet. | Ev sessizdir. |  |
| 8 | His flatmates are still sleeping. | Ev arkadaşları hala uyuyor. |  |
| 9 | After eating, he prays and reads the Quran. | Yemek yedikten sonra dua eder ve Kur'an okur. |  |
| 10 | During the day, Ahmed attends lectures at university. | Ahmed gün boyunca üniversitede derslere katılıyor. | lectures → ders |
| 11 | He doesn't tell many people that he is fasting. | Oruç tuttuğunu pek fazla kişiye söylemez. |  |
| 12 | Some classmates ask why he doesn't eat lunch. | Bazı sınıf arkadaşları neden öğle yemeği yemediğini soruyor. | some → bazı |
| 13 | Ahmed explains about Ramadan and fasting. | Ahmed Ramazan ve oruç hakkında bilgi veriyor. | explains → açıklamak |
| 14 | They are curious and ask more questions. | Meraklıdırlar ve daha fazla soru sorarlar. |  |
| 15 | In the evening, Ahmed breaks his fast alone in his room. | Akşam olduğunda Ahmed odasında tek başına orucunu açar. | breaks → (orucunu) açmak; fast → oruç |
| 16 | He misses his family's big iftar dinners. | Ailesinin büyük iftar yemeklerini özlüyor. | iftar → iftar |
| 17 | But he calls home every day, and his mother's voice makes him feel better. | Ama her gün evi arıyor ve annesinin sesi onu daha iyi hissettiriyor. |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 72, doğru %72): How long has Ahmed been in London?
- ✓ For three months, since he arrived
- For a whole year, he tells them
- For about six months, he thinks
- For only a few short weeks now
- *Açıklama:* Metin açıkça söyler: Ahmed üniversite için üç ay önce Londra'ya taşındı.

**S2** (çoktan seçmeli · müşteri cevabı 72, doğru %97): What does Ahmed eat for suhur?
- ✓ Simple dates, some bread, and hot tea
- A big plate of rice and chicken
- Just eggs and toast, quickly made
- Cold cereal with a glass of milk
- *Açıklama:* Sahurda basit bir yemek yer: hurma, ekmek ve çay.

**S3** (çoktan seçmeli · müşteri cevabı 72, doğru %83): What does Ahmed do after eating suhur?
- ✓ He prays and reads from the Quran
- He simply goes back to sleep again
- He quickly leaves for morning work
- He calls his mother back in Egypt
- *Açıklama:* Yemekten sonra namaz kılar ve Kur'an okur; ev sessizdir çünkü ev arkadaşları hâlâ uyumaktadır.

**S4** (çoktan seçmeli · müşteri cevabı 72, doğru %90): Where is Ahmed from?
- ✓ Egypt
- Turkey
- Saudi Arabia
- Morocco
- *Açıklama:* Ahmed Mısır'dan gelmiştir; Ramazan'ı orada ailesiyle geçirmeye alışkındır.

**S5** (çoktan seçmeli · müşteri cevabı 72, doğru %92): How does Ahmed stay connected with his family?
- ✓ He calls home every single day
- He goes to visit them each week
- He simply writes them letters
- He sends them long emails often
- *Açıklama:* Her gün ailesini arar; annesinin sesi içini rahatlatır.

# 116 · Breakfast in New York / New York’ta Kahvaltı

| Alan | Değer |
|---|---|
| Slug | `breakfast-in-new-york` |
| Seviye | A1 |
| Kategori | Daily Life |
| Dizi | — |
| Kelime / cümle | 104 / 12 |
| Kartta yazan süre | 2 dk |
| Yolculuk | — |
| Erişim | günlük ücretsiz havuz |
| Ses | Google Erinome · kliplerde: Google Erinome |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/cover-breakfast-in-new-york-2611.jpg |
| Eklenme / yayın | 2026-01-13 / — |
| Müşteri okuru (tümü) | başlatan 39, bitiren 34, oran %87 |
| Yazar | Daily English |
| Metin md5 | `7a7e412d16dbbe11424950ea0bff66fd` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** A Quiet Café Near the Park
- **Açıklama (EN):** A small café in one of the world's loudest cities, and a quiet morning that feels like it belongs to you alone.
- **Açıklama (TR):** Dünyanın en gürültülü şehirlerinden birinde küçük bir kafe ve sanki yalnız sana ait sakin bir sabah.
- **Özet:** A peaceful morning scene in a New York café.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

It's early morning in New York City. Sarah sits in a small café near Central Park. The sun is just starting to rise. She orders a coffee and a croissant. The café is quiet, with only a few other people. Through the window, she can see the park. The trees are green, and birds are singing. Sarah takes a photo of her breakfast. She posts it on social media with the caption "Perfect morning in NYC." The barista smiles and asks if she wants more coffee. Sarah says yes. She has a meeting at 9 AM, but for now, she enjoys this peaceful moment.

## Metnin kayıtlı Türkçe çevirisi

New York şehrinde erken bir sabah. Sarah, Central Park yakınındaki küçük bir kafede oturuyor. Güneş yeni yeni doğuyor. Bir kahve ve kruvasan sipariş ediyor. Kafe sessiz, sadece birkaç kişi var. Pencereden parkı görebiliyor. Ağaçlar yeşil ve kuşlar şarkı söylüyor. Sarah kahvaltısının fotoğrafını çekiyor. "NYC'de mükemmel sabah" yazısıyla sosyal medyada paylaşıyor. Barista gülümsüyor ve daha fazla kahve isteyip istemediğini soruyor. Sarah evet diyor. Saat 9'da bir toplantısı var, ama şimdilik bu huzurlu anın tadını çıkarıyor.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | It's early morning in New York City. | New York'ta sabahın erken saatleri. |  |
| 2 | Sarah sits in a small café near Central Park. | Sarah Central Park yakınlarında küçük bir kafede oturuyor. |  |
| 3 | The sun is just starting to rise. | Güneş daha yeni doğmaya başlıyor. | rise → doğmak |
| 4 | She orders a coffee and a croissant. | Bir kahve ve kruvasan sipariş ediyor. | orders → sipariş etmek; croissant → kruvasan |
| 5 | The café is quiet, with only a few other people. | Kafe sessiz, sadece birkaç kişi var. |  |
| 6 | Through the window, she can see the park. | Pencereden parkı görebiliyor. |  |
| 7 | The trees are green, and birds are singing. | Ağaçlar yeşil ve kuşlar şarkı söylüyor. |  |
| 8 | Sarah takes a photo of her breakfast. | Sarah kahvaltısının fotoğrafını çekiyor. | takes → (fotoğraf) çekmek |
| 9 | She posts it on social media with the caption "Perfect morning in NYC." | Bu fotoğrafı sosyal medyada "New York'ta mükemmel bir sabah" başlığıyla paylaşıyor. | posts → paylaşmak; social → sosyal |
| 10 | The barista smiles and asks if she wants more coffee. | Barista gülümser ve biraz daha kahve isteyip istemediğini sorar. | smiles → gülümsemek |
| 11 | Sarah says yes. | Sarah evet diyor. | yes → evet |
| 12 | She has a meeting at 9 AM, but for now, she enjoys this peaceful moment. | Sabah 9'da bir toplantısı var ama şimdilik bu huzurlu anın tadını çıkarıyor. |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 31, doğru %90): Where does Sarah sit in the morning?
- ✓ In a small café near Central Park
- In a busy office near Times Square
- On a green bench inside Central Park
- In a hotel room above the city
- *Açıklama:* Metnin ikinci cümlesi "Sarah sits in a small café near Central Park" diyor.

**S2** (çoktan seçmeli · müşteri cevabı 31, doğru %97): What does Sarah order?
- ✓ Coffee and a croissant
- Pancakes and maple syrup
- Fried eggs and bacon
- Tea and a sandwich
- *Açıklama:* Metinde "She orders a coffee and a croissant" deniyor.

**S3** (çoktan seçmeli · müşteri cevabı 31, doğru %77): What does Sarah do with her breakfast?
- ✓ Takes a photo and posts it on social media
- Asks the barista to take a picture of her
- Shares it with the people at the table
- Eats it quickly and leaves the café
- *Açıklama:* Metinde "Sarah takes a photo of her breakfast. She posts it on social media" geçiyor.

**S4** (çoktan seçmeli · müşteri cevabı 31, doğru %100): What time does Sarah have a meeting?
- ✓ 9 AM
- 8 AM
- 10 AM
- 11 AM
- *Açıklama:* Metnin son cümlesinde "She has a meeting at 9 AM" deniyor.

**S5** (çoktan seçmeli · müşteri cevabı 31, doğru %87): What does Sarah see through the window?
- ✓ The park
- The street
- Buildings
- The river
- *Açıklama:* Metinde "Through the window, she can see the park" deniyor.

# 1085 · The Bench / Finalde Yedek

| Alan | Değer |
|---|---|
| Slug | `sports-the-bench-v2` |
| Seviye | A1 |
| Kategori | Sports |
| Dizi | — |
| Kelime / cümle | 290 / 45 |
| Kartta yazan süre | 2 dk |
| Yolculuk | — |
| Erişim | günlük ücretsiz havuz |
| Ses | Amsdell (ElevenLabs) · kliplerde: Amsdell (ElevenLabs), Google Puck |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/sports-the-bench-v2.jpg |
| Eklenme / yayın | 2026-08-08 / — |
| Müşteri okuru (tümü) | başlatan 26, bitiren 19, oran %73 |
| Yazar | Daily English Originals |
| Metin md5 | `f6a1ea8ac2e0fc094cb73d92010e03e0` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** —
- **Açıklama (EN):** The final match. His father behind the fence. Tom on the bench.
- **Açıklama (TR):** Final maçı. Çitin ardında babası. Tom yedek kulübesinde.
- **Özet:** It is the final, Tom's father is watching — and Tom is on the bench.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** Maya yeni bir şehre taşınıyor. Kapının arkasında istemediği eski bir kutu duruyor.
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

The final starts at ten. At five to ten, the coach reads the names. Tom's name is not there.

Tom sits on the bench. His boots are clean. Everyone else's boots are dirty. His father stands behind the fence with the other parents. He lifts his hand. Tom lifts his hand back. Then he looks at the grass.

The Eagles play in red and white. Marco plays in Tom's place today. Marco is fast, everyone knows it. The other team scores first. Then Marco falls and holds his leg. The coach looks at the bench. He looks at Tom for one second — then he sends Ben.

"Warm up," the coach says at half time. "Maybe."

Tom runs up and down the line. He runs harder than anyone in the game. Minute fifty, still 0-1. Minute sixty, Ben is tired. The coach calls: "Tom."

The grass is soft under his boots. The ball comes to him one time, two times. He is not fast like Marco, but he is there, again and again. Minute seventy, a corner. The ball flies in high, touches a head, falls — and Tom's foot is the first foot. 1-1.

The game ends 1-1. There are penalties now. The coach picks five names, and this time Tom's name is there, last of the five. Tom looks at the fence. His father's hands are on the fence, white.

Four penalties for them, four for us. Tom puts the ball on the spot and takes three steps back.

He runs. The ball hits the post and goes out. Their last player scores. The final is over. Tom stands on the spot. Then he looks at the fence. His father lifts his hand. Tom lifts his hand back.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | The final starts at ten. | Final saat 10’da başlıyor. | final → final maçı; starts → başlamak |
| 2 | At five to ten, the coach reads the names. | Saat 10'a 5 kala, antrenör isimleri okur. |  |
| 3 | Tom's name is not there. | Tom'un adı listede yok. |  |
| 4 | Tom sits on the bench. | Tom bankta oturuyor. | bench → yedek kulübesi |
| 5 | His boots are clean. | Çizmeleri temiz. |  |
| 6 | Everyone else's boots are dirty. | Diğer herkesin botları kirli. | everyone → herkes; else's → diğer |
| 7 | His father stands behind the fence with the other parents. | Babası, diğer ebeveynlerle birlikte çitin arkasında duruyor. |  |
| 8 | He lifts his hand. | Elini kaldırdı. |  |
| 9 | Tom lifts his hand back. | Tom elini geri çekti. |  |
| 10 | Then he looks at the grass. | Sonra çimlere bakar. |  |
| 11 | The Eagles play in red and white. | Eagles takımı kırmızı ve beyaz renklerde oynuyor. | eagles → Eagles; play → oynamak |
| 12 | Marco plays in Tom's place today. | Marco bugün Tom'un yerine oynuyor. |  |
| 13 | Marco is fast, everyone knows it. | Marco hızlıdır, bunu herkes bilir. | fast → hızlı; everyone → herkes |
| 14 | The other team scores first. | Rakip takım ilk golü atar. | scores → gol atmak |
| 15 | Then Marco falls and holds his leg. | Sonra Marco yere düşer ve bacağına tutunur. | holds → tutmak |
| 16 | The coach looks at the bench. | Koç yedek kulübesine bakıyor. | bench → yedek kulübesi |
| 17 | He looks at Tom for one second — then he sends Ben. | Tom’a bir saniye baktı — sonra Ben’i gönderdi. | one → bir |
| 18 | "Warm up," the coach says at half time. | "Isının," diyor koç devre arasında. | half → devre arası; time → devre arası |
| 19 | "Maybe." | "Belki." |  |
| 20 | Tom runs up and down the line. | Tom, sıranın önünde bir aşağı bir yukarı koşuyor. |  |
| 21 | He runs harder than anyone in the game. | Oyundaki herkesten daha sıkı koşuyor. | harder → daha çok |
| 22 | Minute fifty, still 0-1. | 50. dakika, skor hâlâ 0-1. |  |
| 23 | Minute sixty, Ben is tired. | 60. dakika, Ben yorgun. |  |
| 24 | The coach calls: "Tom." | Koç şöyle seslenir: "Tom." |  |
| 25 | The grass is soft under his boots. | Çizmelerinin altındaki çim yumuşak. |  |
| 26 | The ball comes to him one time, two times. | Top ona bir kez, iki kez geliyor. | one → bir; time → kez; times → kez |
| 27 | He is not fast like Marco, but he is there, again and again. | Marco kadar hızlı değil, ama her seferinde yine orada. | fast → hızlı |
| 28 | Minute seventy, a corner. | 70. dakika, bir köşe vuruşu. | minute → dakika |
| 29 | The ball flies in high, touches a head, falls — and Tom's foot is the first foot. | Top yüksekte uçar, bir kafaya çarpar, düşer — ve Tom’un ayağı ilk dokunan ayak olur. | falls → düşmek |
| 30 | 1-1. |  |  |
| 31 | The game ends 1-1. | Maç 1-1 berabere bitti. |  |
| 32 | There are penalties now. | Artık cezalar var. | there → var; penalties → penaltı |
| 33 | The coach picks five names, and this time Tom's name is there, last of the five. | Koç beş isim seçer ve bu sefer Tom’un adı da listede yer alır; beş kişinin en sonuncusu olarak. | time → sefer |
| 34 | Tom looks at the fence. | Tom çite bakıyor. |  |
| 35 | His father's hands are on the fence, white. | Babasının elleri çitin üzerindedir, bembeyaz. |  |
| 36 | Four penalties for them, four for us. | Onlara dört penaltı, bize dört penaltı. | penalties → penaltı |
| 37 | Tom puts the ball on the spot and takes three steps back. | Tom topu penaltı noktasına yerleştirir ve üç adım geriye çekilir. | spot → penaltı noktası; takes → (adım) atmak |
| 38 | He runs. |  |  |
| 39 | The ball hits the post and goes out. | Top direğe çarparak dışarı çıkar. | post → direk; out → dışarı |
| 40 | Their last player scores. | Son oyuncuları gol atıyor. | last → son; scores → gol atmak |
| 41 | The final is over. | Final maçı sona erdi. | final → final (maçı); over → bitti |
| 42 | Tom stands on the spot. | Tom olduğu yerde duruyor. | spot → penaltı noktası |
| 43 | Then he looks at the fence. | Sonra çite bakar. |  |
| 44 | His father lifts his hand. | Babası elini kaldırdı. |  |
| 45 | Tom lifts his hand back. | Tom elini geri çekti. |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 18, doğru %78): Why does Tom sit on the bench at the start?
- ✓ The coach does not read his name
- His leg hurts and he cannot run
- He comes late to the final match
- He does not want to play today
- *Açıklama:* "the coach reads the names. Tom's name is not there."

**S2** (çoktan seçmeli · müşteri cevabı 18, doğru %78): How do we know Tom has not played yet?
- ✓ His boots are clean
- He has no uniform
- He is not wearing boots
- He sits with the parents
- *Açıklama:* "His boots are clean. Everyone else's boots are dirty."

**S3** (doğru/yanlış · müşteri cevabı 18, doğru %61): When Marco is hurt, the coach sends Ben.
- ✓ True
- False
- *Açıklama:* "He looks at Tom for one second — then he sends Ben."

**S4** (çoktan seçmeli · müşteri cevabı 18, doğru %44): How does the story end?
- ✓ Tom misses, but his father lifts his hand
- Tom scores the last penalty and they win
- Tom does not take a penalty
- The game stops because of heavy rain
- *Açıklama:* "The ball hits the post and goes out." Then: "His father lifts his hand. Tom lifts his hand back."

# 118 · Sunday Lunch with Grandma / Pazar Sofrası

| Alan | Değer |
|---|---|
| Slug | `sunday-lunch-with-grandma` |
| Seviye | A1 |
| Kategori | Family |
| Dizi | — |
| Kelime / cümle | 89 / 10 |
| Kartta yazan süre | 2 dk |
| Yolculuk | — |
| Erişim | günlük ücretsiz havuz |
| Ses | Google Aoede · kliplerde: Google Aoede |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/cover-sunday-lunch-with-grandma-2611.jpg |
| Eklenme / yayın | 2026-01-13 / — |
| Müşteri okuru (tümü) | başlatan 22, bitiren 20, oran %91 |
| Yazar | Daily English |
| Metin md5 | `7f48fc171c98541312d4edea486d3046` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** Same Table Every Sunday
- **Açıklama (EN):** Every Sunday, the same door, the same table, the same grandmother: the one lunch of the week that never changes.
- **Açıklama (TR):** Her pazar aynı kapı, aynı masa, aynı büyükanne: haftanın hiç değişmeyen öğle yemeği.
- **Özet:** A heartwarming story about weekly visits to grandmother.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

Every Sunday, Maria visits her grandmother. Grandma lives in a small house with a beautiful garden. When Maria arrives, Grandma is always cooking something delicious. Today, she is making pasta with tomato sauce and fresh basil from her garden. The kitchen smells wonderful. Maria sits at the old wooden table and tells Grandma about her week at school. They eat together and talk about many things. After lunch, they walk in the garden and water the plants. Maria loves these Sunday visits. They make her feel happy and loved.

## Metnin kayıtlı Türkçe çevirisi

Her Pazar, Maria büyükannesini ziyaret eder. Büyükanne güzel bahçeli küçük bir evde yaşar. Maria geldiğinde, büyükanne her zaman lezzetli bir şeyler pişiriyor. Bugün, bahçesinden taze fesleğenle domates soslu makarna yapıyor. Mutfak harika kokuyor. Maria eski ahşap masaya oturur ve büyükannesine okuldaki haftasını anlatır. Birlikte yemek yerler ve birçok şey hakkında konuşurlar. Yemekten sonra bahçede yürürler ve bitkileri sularlar. Maria bu Pazar ziyaretlerini sever.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | Every Sunday, Maria visits her grandmother. | Maria her pazar büyükannesini ziyaret eder. | grandmother → büyükanne |
| 2 | Grandma lives in a small house with a beautiful garden. | Büyükannem güzel bir bahçesi olan küçük bir evde yaşıyor. |  |
| 3 | When Maria arrives, Grandma is always cooking something delicious. | Maria geldiğinde, büyükanne her zaman lezzetli bir şeyler pişirir. | when → …ınca, (…dığı) zaman |
| 4 | Today, she is making pasta with tomato sauce and fresh basil from her garden. | Bugün domates soslu makarna ve bahçesinden taze fesleğen yapıyor. | fresh → taze |
| 5 | The kitchen smells wonderful. | Mutfak harika kokuyor. | smells → kokmak |
| 6 | Maria sits at the old wooden table and tells Grandma about her week at school. | Maria eski ahşap masaya oturur ve büyükannesine okulda geçirdiği haftayı anlatır. | old → eski |
| 7 | They eat together and talk about many things. | Birlikte yemek yerler ve pek çok şey hakkında konuşurlar. |  |
| 8 | After lunch, they walk in the garden and water the plants. | Öğle yemeğinden sonra bahçede yürür ve bitkileri sularlar. |  |
| 9 | Maria loves these Sunday visits. | Maria bu Pazar ziyaretlerine bayılıyor. |  |
| 10 | They make her feel happy and loved. | Onu mutlu ve sevilmiş hissettiriyorlar. | loved → sevilmiş |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 22, doğru %82): How often does Maria visit her grandmother?
- ✓ Every Sunday
- Every Saturday
- Every day
- Once a month
- *Açıklama:* Maria her pazar büyükannesini ziyaret eder.

**S2** (çoktan seçmeli · müşteri cevabı 22, doğru %91): Where does Grandma live?
- ✓ In a small house with a beautiful garden
- In a small apartment near the city centre
- In a big old mansion by the river
- In a quiet cottage beside the forest
- *Açıklama:* Büyükanne güzel bir bahçesi olan küçük bir evde yaşar.

**S3** (çoktan seçmeli · müşteri cevabı 22, doğru %95): What does Grandma cook for Maria?
- ✓ Pasta with tomato sauce and fresh basil
- A warm bowl of chicken soup instead
- A large cheese pizza from the oven
- Grilled fish with a side of rice
- *Açıklama:* Büyükanne bugün domates soslu ve taze fesleğenli makarna pişiriyor.

**S4** (çoktan seçmeli · müşteri cevabı 22, doğru %91): What do Maria and Grandma do after lunch?
- ✓ Walk in the garden and water the plants
- Sit and watch TV together for a while
- Go shopping together in the town centre
- Play cards at the old wooden table
- *Açıklama:* Öğle yemeğinden sonra bahçede yürüyüp bitkileri sularlar.

**S5** (çoktan seçmeli · müşteri cevabı 22, doğru %95): Where does the basil come from?
- ✓ From Grandma's garden
- From the supermarket
- From the neighbor
- From a market stall
- *Açıklama:* Fesleğen büyükannenin kendi bahçesinden geliyor.

# 917 · Fish on Friday / Küçük Balıklar, Lütfen

| Alan | Değer |
|---|---|
| Slug | `kitchen-table-fish-on-friday` |
| Seviye | A1 |
| Kategori | Daily Life |
| Dizi | — |
| Kelime / cümle | 222 / 38 |
| Kartta yazan süre | 3 dk |
| Yolculuk | — |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | varsayılan (Google Charon) · kliplerde: Google Charon |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/kitchen-table-fish-on-friday.jpg?v=20260904 |
| Eklenme / yayın | 2026-07-27 / — |
| Müşteri okuru (tümü) | başlatan 12, bitiren 11, oran %92 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `4242b8808fdea10dffcfb2616d8bc36a` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** The Woman with the Old Bag
- **Açıklama (EN):** Every Friday at the market, the same woman, the same old bag, always the smallest fish. This Friday, the man behind the stall does something small, and nobody says it out loud.
- **Açıklama (TR):** Her cuma pazarda aynı kadın, aynı eski çanta, hep en küçük balıklar. Bu cuma tezgâhın arkasındaki adam küçük bir şey yapıyor ve kimse bunu yüksek sesle söylemiyor.
- **Özet:** The narrator goes to the market on Fridays. The woman in front of him always asks for the small fish. This Friday the fish man puts one more on the paper and gives it a reason.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

On Friday the small fish are at the front.

I go to the market on Fridays. I do not always buy fish. I like the noise and the water on the stones.

The woman in front of me comes every Friday too. She has an old bag. She always asks for the small ones.

"How much are these?" she said.

"Cheap today," the fish man said.

"Give me two."

He put two small fish on the paper. Then he looked at her bag. He put a third fish on the paper.

"I said two."

"This one is broken," he said. "Nobody buys it."

The fish was not broken. I was close and I saw it.

She looked at the fish for a moment. Then she opened her bag.

"Thank you," she said.

"Friday," he said. That was all.

"Next week?" she said.

"Next week."

She went out through the wet part of the market. Her bag was heavy on one side.

I looked at the fish man again. He was washing his hands in the cold water. He did not look at me.

"The small ones," I said.

"Two?"

"Two."

He gave me two and no third one. My bag was not old.

Outside the rain had stopped. The street was wet and bright.

I walked to the bus with my fish.

## Metnin kayıtlı Türkçe çevirisi

Cuma günü küçük balıklar ön tarafta olur.

Cuma günleri pazara giderim. Her zaman balık almam. Gürültüyü ve taşların üstündeki suyu severim.

Önümdeki kadın da her cuma gelir. Eski bir poşeti var. Hep küçük olanları ister.

"Bunlar kaça?" dedi.

"Bugün ucuz," dedi balıkçı.

"İki tane ver."

Kâğıda iki küçük balık koydu. Sonra poşetine baktı. Kâğıda bir üçüncü balık koydu.

"İki dedim."

"Bu kırık," dedi. "Kimse almaz."

Balık kırık değildi. Yakındaydım ve gördüm.

Kadın bir an balığa baktı. Sonra poşetini açtı.

"Teşekkür ederim," dedi.

"Cuma," dedi. Hepsi bu.

"Haftaya?" dedi kadın.

"Haftaya."

Pazarın ıslak tarafından çıkıp gitti. Poşeti bir yanına ağır geliyordu.

Balıkçıya bir daha baktım. Ellerini soğuk suda yıkıyordu. Bana bakmadı.

"Küçük olanlardan," dedim.

"İki mi?"

"İki."

Bana iki tane verdi, üçüncüyü koymadı. Benim poşetim eski değildi.

Dışarıda yağmur durmuştu. Sokak ıslak ve parlaktı.

Balığımla otobüse doğru yürüdüm.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | On Friday the small fish are at the front. | Cuma günü küçük balıklar önde yer alır. |  |
| 2 | I go to the market on Fridays. | Cuma günleri pazara giderim. |  |
| 3 | I do not always buy fish. | Her zaman balık almam. |  |
| 4 | I like the noise and the water on the stones. | Taşların üzerindeki suyun çıkardığı sesi ve sesini seviyorum. |  |
| 5 | The woman in front of me comes every Friday too. | Karşımda oturan kadın da her cuma geliyor. |  |
| 6 | She has an old bag. | Eski bir çantası var. | old → eski |
| 7 | She always asks for the small ones. | O her zaman küçük olanları ister. |  |
| 8 | "How much are these?" she said. | "Bunlar ne kadar?" dedi. |  |
| 9 | "Cheap today," the fish man said. | "Bugün ucuz," dedi balıkçı. |  |
| 10 | "Give me two." | "Bana iki tane ver." |  |
| 11 | He put two small fish on the paper. | Kağıdın üzerine iki küçük balık koydu. |  |
| 12 | Then he looked at her bag. | Sonra çantasına baktı. |  |
| 13 | He put a third fish on the paper. | Kağıda üçüncü balığı da koydu. |  |
| 14 | "I said two." | "İki demiştim." |  |
| 15 | "This one is broken," he said. | "Bu bozuk," dedi. | broken → kırık |
| 16 | "Nobody buys it." | "Kimse buna inanmıyor." |  |
| 17 | The fish was not broken. | Balık kırılmamıştı. | broken → kırık |
| 18 | I was close and I saw it. | Çok yakındım ve gördüm. |  |
| 19 | She looked at the fish for a moment. | Bir anlığına balığa baktı. |  |
| 20 | Then she opened her bag. | Sonra çantasını açtı. | opened → açmak |
| 21 | "Thank you," she said. | "Teşekkür ederim," dedi. |  |
| 22 | "Friday," he said. | "Cuma," dedi. |  |
| 23 | That was all. | Hepsi bu kadar. |  |
| 24 | "Next week?" she said. | "Haftaya mı?" dedi. |  |
| 25 | "Next week." |  |  |
| 26 | She went out through the wet part of the market. | Pazarın ıslak kısmından dışarı çıktı. |  |
| 27 | Her bag was heavy on one side. | Çantası bir tarafı ağırdı. | one → bir |
| 28 | I looked at the fish man again. | Balıkçıya bir kez daha baktım. |  |
| 29 | He was washing his hands in the cold water. | Soğuk suda ellerini yıkıyordu. |  |
| 30 | He did not look at me. | Bana bakmadı. |  |
| 31 | "The small ones," I said. | "Küçük olanlar," dedim. |  |
| 32 | "Two?" |  |  |
| 33 | "Two." |  |  |
| 34 | He gave me two and no third one. | Bana iki tane verdi, üçüncüsünü vermedi. |  |
| 35 | My bag was not old. | Çantam eski değildi. | old → eski |
| 36 | Outside the rain had stopped. | Dışarıda yağmur dinmişti. | outside → dışarıda |
| 37 | The street was wet and bright. | Sokak ıslak ve aydınlıktı. | bright → aydınlık |
| 38 | I walked to the bus with my fish. | Balıklarımla birlikte otobüse doğru yürüdüm. |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 9, doğru %67): What does the fish man put on the paper for the woman?
- ✓ Two small fish and a third one
- Only the two small fish she asked for
- One big fish instead of two small
- Three big fish from the front table
- *Açıklama:* "He put two small fish on the paper… He put a third fish on the paper."

**S2** (çoktan seçmeli · müşteri cevabı 9, doğru %44): He says the third fish is broken. Why does he say this?
- ✓ So she can take it and say yes
- The fish really is broken
- He wants to close the shop
- He does not like small fish
- *Açıklama:* "The fish was not broken. I was close and I saw it." Metin sebebi söylemez, kadının "İki dedim" cevabına bir kapı açar.

**S3** (doğru/yanlış · müşteri cevabı 9, doğru %67): The narrator also gets a third fish.
- True
- ✓ False
- *Açıklama:* "He gave me two and no third one."

**S4** (çoktan seçmeli · müşteri cevabı 9, doğru %56): Why does the narrator notice the extra fish at all?
- ✓ The narrator is close enough to see it
- The fish man says he is giving one away
- The paper tears under the extra weight
- The woman counts the fish out loud
- *Açıklama:* "The fish was not broken. I was close and I saw it." Sebep söylenmez; gören kişi anlatıcıdır.

# 928 · Ten Steps / Denize On Adım

| Alan | Değer |
|---|---|
| Slug | `the-measure-ten-steps` |
| Seviye | A1 |
| Kategori | Sports |
| Dizi | — |
| Kelime / cümle | 235 / 58 |
| Kartta yazan süre | 3 dk |
| Yolculuk | — |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Google Puck · kliplerde: Google Puck |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/the-measure-ten-steps.jpg |
| Eklenme / yayın | 2026-07-27 / — |
| Müşteri okuru (tümü) | başlatan 9, bitiren 7, oran %78 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `bca164aea7e141ffaaac2b41cebfdf64` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** The Sea Is Ice Cold
- **Açıklama (EN):** The sea is freezing, but Jonas has said he'll go in ten steps — not nine, ten. Lena stands on the stones, towel in hand, waiting.
- **Açıklama (TR):** Deniz buz gibi ama Jonas içine on adım gireceğini söyledi; dokuz değil, on. Lena elinde havluyla taşların üstünde bekliyor.
- **Özet:** The sea is cold and Jonas has said he will walk ten steps into it. His sister waits on the stones with the towel and counts with him.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

The sea was cold, and Jonas said ten steps.

Lena stood on the stones with the towel. It was early. Nobody else was on the beach.

"Ten," Jonas said. "Not nine."

"Okay."

"Hold the towel."

"I have it."

He put one foot in the water. Then the other foot.

"One," he said. "Two."

The water came to his knees. He stopped.

"Three," Lena said.

"I know."

"Is it cold?"

"No."

He walked. Four. Five. The water came higher.

At six he could not feel his feet. That was worse.

"Six," he said. His voice was small.

Seven. The water was high now. It moved up and down.

"You can come out," Lena said.

"Ten," he said.

Lena put the towel down. She walked to the edge of the water.

Eight. Nine. He put his hands under the water and pushed.

Ten.

He turned and walked to the stones. He was slow.

Lena picked the towel up and gave it to him. He sat down.

His hands were shaking. He did not look at them.

"Ten steps," Lena said.

"Yes. Ten."

"Your lips are blue."

"I know."

The sun came over the hill. The water went white in one line.

His feet were red and hot now.

He put the towel on his head. His hands stopped shaking.

Next week the sea would be colder. He knew that.

He had said ten. He had done ten.

## Metnin kayıtlı Türkçe çevirisi

Deniz soğuktu, Jonas on adım dedi.

Lena havluyla taşların üstünde duruyordu. Erkendi. Sahilde başka kimse yoktu.

"On," dedi Jonas. "Dokuz değil."

"Tamam."

"Havluyu tut."

"Tutuyorum."

Bir ayağını suya soktu. Sonra öbürünü.

"Bir," dedi. "İki."

Su dizlerine geldi. Durdu.

"Üç," dedi Lena.

"Biliyorum."

"Soğuk mu?"

"Değil."

Yürüdü. Dört. Beş. Su yükseldi.

Altıda ayaklarını hissetmiyordu. Bu daha kötüydü.

"Altı," dedi. Sesi küçüktü.

Yedi. Su artık yüksekti. Bir yukarı bir aşağı gidiyordu.

"Çıkabilirsin," dedi Lena.

"On," dedi.

Lena havluyu bıraktı. Suyun kenarına kadar yürüdü.

Sekiz. Dokuz. Ellerini suyun altına koydu ve itti.

On.

Döndü ve taşlara doğru yürüdü. Yavaştı.

Lena havluyu yerden aldı ve ona verdi. Oturdu.

Elleri titriyordu. Onlara bakmadı.

"On adım," dedi Lena.

"Evet. On."

"Dudakların mosmor."

"Biliyorum."

Güneş tepenin üstüne geldi. Su tek bir çizgi halinde beyazladı.

Ayakları şimdi kırmızı ve sıcaktı.

Havluyu kafasına koydu. Elleri titremeyi bıraktı.

Gelecek hafta deniz daha soğuk olacaktı. Onu da biliyordu.

On demişti. On yapmıştı.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | The sea was cold, and Jonas said ten steps. | Deniz soğuktu ve Jonas “on adım” dedi. |  |
| 2 | Lena stood on the stones with the towel. | Lena, havluyla birlikte taşların üzerinde duruyordu. |  |
| 3 | It was early. | Saat henüz erkendi. |  |
| 4 | Nobody else was on the beach. | Plajda başka kimse yoktu. |  |
| 5 | "Ten," Jonas said. | "On," dedi Jonas. |  |
| 6 | "Not nine." | "Dokuz değil." |  |
| 7 | "Okay." | "Tamam." |  |
| 8 | "Hold the towel." | "Havluyu tut." |  |
| 9 | "I have it." | "Bende var." |  |
| 10 | He put one foot in the water. |  | one → bir |
| 11 | Then the other foot. | Sonra diğer ayak. |  |
| 12 | "One," he said. |  | one → bir |
| 13 | "Two." |  |  |
| 14 | The water came to his knees. | Su dizlerine kadar gelmişti. |  |
| 15 | He stopped. | Durdu. |  |
| 16 | "Three," Lena said. | "Üç," dedi Lena. |  |
| 17 | "I know." | "Biliyorum." |  |
| 18 | "Is it cold?" | "Hava soğuk mu?" |  |
| 19 | "No." |  |  |
| 20 | He walked. |  |  |
| 21 | Four. |  |  |
| 22 | Five. |  |  |
| 23 | The water came higher. | Su seviyesi yükseldi. |  |
| 24 | At six he could not feel his feet. | Altı yaşındayken ayaklarını hissedemiyordu. |  |
| 25 | That was worse. | O daha da kötüydü. |  |
| 26 | "Six," he said. | "Altı," dedi. |  |
| 27 | His voice was small. | Sesi kısık çıkıyordu. |  |
| 28 | Seven. |  |  |
| 29 | The water was high now. |  |  |
| 30 | It moved up and down. | Yukarı aşağı hareket ediyordu. | moved → hareket etmek |
| 31 | "You can come out," Lena said. | "Dışarı çıkabilirsin," dedi Lena. |  |
| 32 | "Ten," he said. |  |  |
| 33 | Lena put the towel down. | Lena havluyu yere bıraktı. |  |
| 34 | She walked to the edge of the water. | Suyun kenarına doğru yürüdü. |  |
| 35 | Eight. |  |  |
| 36 | Nine. |  |  |
| 37 | He put his hands under the water and pushed. | Ellerini suyun altına soktu ve itti. |  |
| 38 | Ten. |  |  |
| 39 | He turned and walked to the stones. | Arkasını döndü ve taşların yanına doğru yürüdü. |  |
| 40 | He was slow. | Yavaştı. |  |
| 41 | Lena picked the towel up and gave it to him. | Lena havluyu yerden aldı ve ona uzattı. |  |
| 42 | He sat down. | Oturdu. |  |
| 43 | His hands were shaking. | Elleri titriyordu. | shaking → titremek |
| 44 | He did not look at them. | Onlara bakmadı. |  |
| 45 | "Ten steps," Lena said. | "On adım," dedi Lena. |  |
| 46 | "Yes. |  | yes → evet |
| 47 | Ten." |  |  |
| 48 | "Your lips are blue." | "Dudakların morarmış." |  |
| 49 | "I know." | "Biliyorum." |  |
| 50 | The sun came over the hill. | Güneş tepenin üzerinden doğdu. |  |
| 51 | The water went white in one line. | Su, tek bir çizgi halinde beyaza döndü. | one → bir |
| 52 | His feet were red and hot now. | Ayakları artık kızarmış ve sıcaktı. |  |
| 53 | He put the towel on his head. | Havluyu başına sardı. |  |
| 54 | His hands stopped shaking. | Ellerinin titremesi durdu. | shaking → titremek |
| 55 | Next week the sea would be colder. | Gelecek hafta deniz daha soğuk olacak. |  |
| 56 | He knew that. | Bunu biliyordu. |  |
| 57 | He had said ten. | O, on demişti. |  |
| 58 | He had done ten. | On tane yapmıştı. |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 5, doğru %100): What does Jonas say he will do?
- ✓ Walk ten steps into the water
- Swim out to the rocks and back
- Walk nine steps into the water
- Count to one hundred out loud
- *Açıklama:* "Ten," Jonas said. "Not nine."

**S2** (çoktan seçmeli · müşteri cevabı 5, doğru %20): At six steps he cannot feel his feet. Why does the text say "That was worse"?
- ✓ Losing feeling is worse than feeling pain
- He was walking too slowly to reach the tenth
- The water became much warmer near the shore
- He forgot which number he had to stop at
- *Açıklama:* Metin sebebi açıklamaz; soğuğun ilerlediğini bedenden gösterir.

**S3** (doğru/yanlış · müşteri cevabı 5, doğru %80): Lena tells him he can come out of the water.
- ✓ True
- False
- *Açıklama:* "You can come out," Lena said. — Jonas yalnız "Ten" der.

**S4** (tür 3 · henüz müşteri cevabı yok): "His hands were ______."
- ✓ shaking
- steady
- burning
- resting
- *Açıklama:* Zafer övgüyle değil bedenle ölçülür; Jonas ellerine bakmaz.

# 829 · Box Number Twelve / On İki Numaralı Kutu

| Alan | Değer |
|---|---|
| Slug | `new-in-town-s1e1-box-number-twelve` |
| Seviye | A1 |
| Kategori | Daily Life |
| Dizi | New in Town / Kasabaya Yeni Geldi · 1. sezon 1. bölüm |
| Kelime / cümle | 390 / 73 |
| Kartta yazan süre | 4 dk |
| Yolculuk | new-in-town 1. durak (ücretsiz) |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Google Umbriel · kliplerde: Google Umbriel |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/new-in-town-s1e1-box-number-twelve.jpg |
| Eklenme / yayın | 2026-07-27 / — |
| Müşteri okuru (tümü) | başlatan 8, bitiren 5, oran %62 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `f05f64dd31f8d2d99c20e97d508255c5` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** Eleven Boxes Had Names
- **Açıklama (EN):** Two days before the move, Maya's mother brought an old box up from the cellar. Maya didn't want it — but it comes along anyway. Now it stands in the corner of the new flat, behind the door, with a single word written on its side.
- **Açıklama (TR):** Taşınmadan iki gün önce Maya’nın annesi bodrumdan eski bir kutu çıkardı. Maya istemedi ama kutu yine geldi. Şimdi yeni dairenin köşesinde, kapının arkasında duruyor; yan yüzünde tek bir kelime yazıyor.
- **Özet:** Two days before the move, Maya's mother brought an old box up from the cellar. Maya said no. The box came anyway. Now it is in the corner of a new flat, behind the door, with one word on the side.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** Maya ekmek almaya çıkıyor. Kapı arkasından kapanıyor ve elindeki anahtar yanlış anahtar.
- **Bildirim kancası:** Kutunun üstünde: EV — Maya'nın on iki kutusu var. Birini kapının arkasına koydu.

## Metin (İngilizce, okura gösterilen)

*Two days before. Her mother's house.*

Her mother came up from the cellar with a box.

It was old. The tape was brown and dry. On the side there was one word: HOME.

"Take this one too," her mother said.

"I don't want it."

"I know."

Maya looked at the word on the box. She knew the writing. She did not say anything about it.

"Put it in the van," her mother said.

"Mama."

"Put it in the van, and open it when you want. Or don't open it." Her mother put the box on the table. "But it goes with you."

---

There were twelve boxes. Eleven had names.

KITCHEN. BOOKS. WINTER. SHOES. Maya read the words and moved the boxes, one by one. The new flat was big and empty. Her steps were loud.

Box number twelve was different. It was old, and the tape was old too. On the side, one word: HOME.

Maya looked at it for a long time. Then she put it in the corner, behind the door.

Her phone rang. It was her mother.

"How is the new flat?"

"Good. Big."

"Did you eat something?"

"Yes, Mama."

The pizza box on the floor was empty. It was true, almost.

"And the town? Is it nice?"

"I don't know it yet," Maya said. "It's fine."

"Did you open the old box?"

"Good night, Mama."

Maya sat on a box and listened to the new flat. The water in the pipes. The wind at the window. And music. Very quiet music, from the other side of the wall. Old songs. Somebody was there, with a radio.

She went to the window. Outside, the street was dark. But there were lights.

The street lamp at the bus stop. A small shop at the corner, with warm yellow light. And on the wall across the street — two green eyes. A grey cat sat there and looked at her.

"Hello," Maya said to the window. The cat did not move.

Three lights, Maya thought. A lamp, a shop, a cat.

She made her bed between the boxes. The music stopped on the other side of the wall. The flat was quiet again.

Tomorrow I will open the boxes, she thought.

Box number twelve waited in the corner, behind the door.

Not that one, Maya thought. Not yet.

## Metnin kayıtlı Türkçe çevirisi

*İki gün önce. Annesinin evi.*

Annesi bodrumdan bir koliyle çıktı.

Koli eskiydi. Bandı kahverengi ve kurumuştu. Yanında tek bir kelime yazıyordu: HOME — EV.

"Bunu da al," dedi annesi.

"İstemiyorum."

"Biliyorum."

Maya kolinin üstündeki kelimeye baktı. El yazısını tanıyordu. Bu konuda hiçbir şey söylemedi.

"Kamyona koy," dedi annesi.

"Anne."

"Kamyona koy ve istediğin zaman aç. Ya da hiç açma." Annesi koliyi masaya bıraktı. "Ama seninle gidiyor."

---

On iki koli vardı. On birinin adı vardı.

MUTFAK. KİTAPLAR. KIŞLIK. AYAKKABILAR. Maya kelimeleri okudu ve kolileri tek tek taşıdı. Yeni daire büyük ve boştu. Adımları yüksek çıkıyordu.

On iki numaralı koli farklıydı. Eskiydi ve bandı da eskiydi. Yanında tek bir kelime: HOME — EV.

Maya ona uzun uzun baktı. Sonra köşeye, kapının arkasına koydu.

Telefonu çaldı. Annesiydi.

"Yeni ev nasıl?"

"İyi. Büyük."

"Bir şey yedin mi?"

"Evet, anne."

Yerdeki pizza kutusu boştu. Doğruydu, sayılırdı.

"Peki şehir? Güzel mi?"

"Daha bilmiyorum," dedi Maya. "İdare eder."

"Eski koliyi açtın mı?"

"İyi geceler, anne."

Maya bir kolinin üstüne oturdu ve yeni daireyi dinledi. Borulardaki su. Penceredeki rüzgar. Ve müzik. Çok kısık bir müzik, duvarın öbür tarafından. Eski şarkılar. Orada biri vardı, radyosu olan biri.

Pencereye gitti. Dışarıda sokak karanlıktı. Ama ışıklar vardı.

Otobüs durağındaki sokak lambası. Köşede, sıcak sarı ışıklı küçük bir dükkan. Ve karşı duvarın üstünde — iki yeşil göz. Gri bir kedi orada oturmuş ona bakıyordu.

"Merhaba," dedi Maya cama. Kedi kımıldamadı.

Üç ışık, diye düşündü Maya. Bir lamba, bir dükkan, bir kedi.

Yatağını kolilerin arasına yaptı. Duvarın öbür tarafında müzik sustu. Daire yeniden sessizdi.

Yarın kolileri açarım, diye düşündü.

On iki numaralı koli köşede bekledi, kapının arkasında.

Onu değil, diye düşündü Maya. Daha değil.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | Two days before. | İki gün önce. |  |
| 2 | Her mother's house. | Annesinin evi. | her → onun |
| 3 | Her mother came up from the cellar with a box. | Annesi bodrumdan bir kutu ile yukarı çıktı. | her → onun; came → yukarı çıkmak; up → yukarı çıkmak |
| 4 | It was old. | Eskiydi. |  |
| 5 | The tape was brown and dry. | Bant kahverengi ve kuruydu. | tape → bant |
| 6 | On the side there was one word: HOME. | Yan tarafta tek bir kelime yazıyordu: EV. | there → (var) |
| 7 | "Take this one too," her mother said. | "Bunu da al," dedi annesi. | too → de/da; her → onun |
| 8 | "I don't want it." | "İstemiyorum." | don't → (olumsuz yardımcı fiil) |
| 9 | "I know." | "Biliyorum." |  |
| 10 | Maya looked at the word on the box. | Maya, kutunun üzerindeki kelimeye baktı. |  |
| 11 | She knew the writing. | O yazıyı tanıyordu. |  |
| 12 | She did not say anything about it. | Bu konuda hiçbir şey söylemedi. | did → (yardımcı fiil); anything → hiçbir şey |
| 13 | "Put it in the van," her mother said. | "Onu minibüse koy," dedi annesi. | her → onun |
| 14 | "Mama." |  |  |
| 15 | "Put it in the van, and open it when you want. | "Onu minibüse koy ve istediğin zaman aç." |  |
| 16 | Or don't open it." | Ya da açma." | don't → (olumsuz yardımcı fiil) |
| 17 | Her mother put the box on the table. | Annesi kutuyu masanın üzerine koydu. | her → onun |
| 18 | "But it goes with you." | "Ama o seninle birlikte gidiyor." | goes → birlikte gitmek; with → birlikte gitmek |
| 19 | There were twelve boxes. | On iki kutu vardı. | there → (var) |
| 20 | Eleven had names. | On birinin isimleri vardı. |  |
| 21 | KITCHEN. | MUTFAK. |  |
| 22 | BOOKS. | KİTAPLAR. |  |
| 23 | WINTER. | KIŞ. |  |
| 24 | SHOES. | AYAKKABILAR. |  |
| 25 | Maya read the words and moved the boxes, one by one. | Maya yazıları okudu ve kutuları tek tek yerinden kaldırdı. | moved → taşımak |
| 26 | The new flat was big and empty. | Yeni daire geniş ve boştu. |  |
| 27 | Her steps were loud. | Adımları gürültülüydü. | her → onun |
| 28 | Box number twelve was different. | On ikinci kutu farklıydı. |  |
| 29 | It was old, and the tape was old too. | Eskiydi ve kaset de eskiydi. | old → eski; too → de/da |
| 30 | On the side, one word: HOME. | Kenara tek bir kelime: EV. |  |
| 31 | Maya looked at it for a long time. | Maya ona uzun süre baktı. |  |
| 32 | Then she put it in the corner, behind the door. | Sonra onu köşeye, kapının arkasına koydu. |  |
| 33 | Her phone rang. | Telefonu çaldı. | her → onun |
| 34 | It was her mother. | O, annesiydi. | her → onun |
| 35 | "How is the new flat?" | "Yeni daire nasıl?" | flat → daire |
| 36 | "Good. | "Güzel. |  |
| 37 | Big." |  |  |
| 38 | "Did you eat something?" | "Bir şey yedin mi?" |  |
| 39 | "Yes, Mama." |  |  |
| 40 | The pizza box on the floor was empty. | Yerdeki pizza kutusu boştu. |  |
| 41 | It was true, almost. | Neredeyse doğruydu. |  |
| 42 | "And the town? | "Peki ya kasaba?" |  |
| 43 | Is it nice?" | "Güzel mi?" |  |
| 44 | "I don't know it yet," Maya said. | "Henüz bilmiyorum," dedi Maya. | yet → henüz |
| 45 | "It's fine." | "Sorun yok." |  |
| 46 | "Did you open the old box?" | "Eski kutuyu açtın mı?" |  |
| 47 | "Good night, Mama." |  |  |
| 48 | Maya sat on a box and listened to the new flat. | Maya bir kutunun üzerine oturdu ve yeni dairenin seslerini dinledi. | flat → daire |
| 49 | The water in the pipes. | Borulardaki su. |  |
| 50 | The wind at the window. | Pencerenin önündeki rüzgâr. |  |
| 51 | And music. | Ve müzik. |  |
| 52 | Very quiet music, from the other side of the wall. | Duvarın öbür tarafından gelen, çok sessiz bir müzik. |  |
| 53 | Old songs. | Eski şarkılar. |  |
| 54 | Somebody was there, with a radio. | Orada, elinde bir telsiz olan biri vardı. |  |
| 55 | She went to the window. | Pencereye doğru gitti. |  |
| 56 | Outside, the street was dark. | Dışarıda sokak karanlıktı. |  |
| 57 | But there were lights. | Ama ışıklar vardı. |  |
| 58 | The street lamp at the bus stop. | Otobüs durağındaki sokak lambası. |  |
| 59 | A small shop at the corner, with warm yellow light. | Köşede, sıcak sarı ışıkla aydınlatılmış küçük bir dükkan. |  |
| 60 | And on the wall across the street — two green eyes. | Ve caddenin karşısındaki duvarda — iki yeşil göz. | across → karşısında |
| 61 | A grey cat sat there and looked at her. | Gri bir kedi orada oturmuş, ona bakıyordu. |  |
| 62 | "Hello," Maya said to the window. | "Merhaba," dedi Maya pencereye. |  |
| 63 | The cat did not move. | Kedi kıpırdamadı. | move → hareket etmek |
| 64 | Three lights, Maya thought. | “Üç ışık,” diye düşündü Maya. |  |
| 65 | A lamp, a shop, a cat. | Bir lamba, bir dükkan, bir kedi. |  |
| 66 | She made her bed between the boxes. | Kutuların arasına yatağını yaptı. | her → onun |
| 67 | The music stopped on the other side of the wall. | Duvarın öbür tarafında müzik kesildi. |  |
| 68 | The flat was quiet again. | Daire yine sessizleşmişti. | flat → daire |
| 69 | Tomorrow I will open the boxes, she thought. | “Yarın kutuları açacağım,” diye düşündü. |  |
| 70 | Box number twelve waited in the corner, behind the door. | On ikinci kutu, kapının arkasındaki köşede bekliyordu. |  |
| 71 | Not that one, Maya thought. | “O değil,” diye düşündü Maya. |  |
| 72 | Not yet. | Henüz değil. | yet → henüz |
| 73 | Not yet. | Henüz değil. | yet → henüz |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 4, doğru %75): What is different about box number twelve?
- ✓ It is old, and it says HOME on the side
- It is a very large box
- It is completely empty
- It came straight from the local shop
- *Açıklama:* Diğer on bir kutunun üzerinde normal etiketler varken, on ikinci kutu eski ve üzerinde yalnızca "HOME" yazıyor.

**S2** (çoktan seçmeli · müşteri cevabı 4, doğru %25): In the first scene, who wants the box to go with Maya?
- ✓ Her own mother is the one who wants this
- Maya herself is the one who wants it
- The driver of the van wants it along
- Nobody really wants the box to go
- *Açıklama:* Annesi kutuyu masaya koyup "But it goes with you" der; isteyen odur, Maya değil.

**S3** (çoktan seçmeli · müşteri cevabı 4, doğru %75): Maya says "It's fine" and then says good night. What do we understand?
- ✓ She does not want to talk about it
- She is happy in the brand new town
- She is genuinely angry with her mother
- She is simply going to sleep quite early
- *Açıklama:* Annesi kutuyu açıp açmadığını sorunca Maya konuyu kapatıp "Good night, Mama" der.

**S4** (tür 3 · henüz müşteri cevabı yok): The new flat was big and ______.
- ✓ empty
- cold
- quiet
- strange
- *Açıklama:* Vocabulary listesindeki kelime; cümle hikayeden.

# 830 · The Mailbox Key / Yanlış Anahtar

| Alan | Değer |
|---|---|
| Slug | `new-in-town-s1e2-the-wrong-key` |
| Seviye | A1 |
| Kategori | Daily Life |
| Dizi | New in Town / Kasabaya Yeni Geldi · 1. sezon 2. bölüm |
| Kelime / cümle | 432 / 82 |
| Kartta yazan süre | 4 dk |
| Yolculuk | new-in-town 2. durak (ücretsiz) |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Google Umbriel · kliplerde: Google Umbriel |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/new-in-town-s1e2-the-wrong-key.jpg |
| Eklenme / yayın | 2026-07-27 / — |
| Müşteri okuru (tümü) | başlatan 4, bitiren 4, oran %100 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `78d7502b7f65183f90084df41d1c5503` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** The Flat Key Is Inside
- **Açıklama (EN):** At a quarter past six, Ben turns on the radio and takes two cups from the cupboard. Then he puts one back. Two hours later, Maya's door closes behind her with the wrong key in her hand — and the man on the other side of the wall has already started talking before he's even reached the top of the stairs.
- **Açıklama (TR):** Altıyı çeyrek geçe Ben radyoyu açar ve dolaptan iki fincan çıkarır. Sonra birini geri koyar. İki saat sonra Maya’nın kapısı, elinde yanlış anahtarla arkasından kapanır ve duvarın öbür yanındaki adam daha merdivenleri çıkarken konuşmaya başlamıştır.
- **Özet:** At a quarter past six, Ben puts the radio on and takes two cups out of the cupboard. Then he puts one back. Two hours later Maya's door clicks shut behind her with the wrong key in her hand, and the man from the other side of the wall comes up the stairs, talking already.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** Köşedeki küçük dükkânda sessiz bir adam var. Bugün dört kelime söylüyor. Ertesi gün beş.
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

*The same morning, 6:15. Number six.*

Ben got up at a quarter past six, because he always did.

He put the radio on, very quiet. Old songs. Then he made tea.

He took two cups out of the cupboard. He looked at them for a moment. Then he put one cup back.

He drank his tea at the table and read yesterday's newspaper again. At seven he heard steps in flat number five. He smiled at the wall. That flat was empty for eleven months.

"Boxes," he said. "Somebody with boxes."

Then he got his shopping bag. He made a list of four things. He went out early, much too early for the shop.

---

The door closed behind her. Click.

Maya looked at the key in her hand. It was small and silver. The mailbox key.

The flat key was inside. On the kitchen table. Next to the bread list.

"No," Maya said to the door. "No, no, no."

She was in her slippers. It was eight in the morning. She knew nobody in this town.

Steps came up the stairs. A man with a shopping bag. He was maybe sixty, with a friendly red face.

"Good morning!" he said. "You are number five! You are the new neighbour. I am Ben, number six. You know what? I heard your boxes on Monday. Boxes here, boxes there. Moving is hard work. I moved here thirty years ago. My radio—"

"Sorry—" Maya said quietly. "I... my key is inside."

Ben stopped. He looked at her slippers. He looked at the small silver key in her hand.

"Ah," he said. "The wrong key. It happens to everybody."

"It's fine," Maya said. It was not fine.

"You know what? Mrs Rossi on the first floor has all the extra keys. She drinks her tea at eight. Perfect time. Come with me."

Maya came with him. Ben talked all the way down. About the building. About the postman years. About the radio songs in the morning. "You hear them? I can make it quiet!"

"No," Maya said. "It's... nice."

Mrs Rossi opened her door with a big cup of tea. Five minutes later, Maya had the extra key in her hand.

"Thank you," she said to Mrs Rossi.

At her door, Ben smiled. "Welcome to Garden Street, number five."

He went into his flat. The radio started again on the other side of the wall. Old songs, quiet and warm.

Maya stood alone in front of her open door.

"Thank you, Ben," she said. But she said it very quietly, and only to the wall.

## Metnin kayıtlı Türkçe çevirisi

*Aynı sabah, 06:15. Altı numara.*

Ben altıyı çeyrek geçe kalktı, çünkü hep kalkardı.

Radyoyu açtı, çok kısık. Eski şarkılar. Sonra çay yaptı.

Dolaptan iki fincan çıkardı. Bir an onlara baktı. Sonra bir fincanı geri koydu.

Çayını masada içti ve dünkü gazeteyi yeniden okudu. Yedide beş numaralı dairede ayak sesleri duydu. Duvara gülümsedi. O daire on bir aydır boştu.

"Koli," dedi. "Kolileri olan biri."

Sonra alışveriş poşetini aldı. Dört maddelik bir liste yazdı. Erken çıktı; dükkan için çok erken.

---

Kapı arkasından kapandı. Klik.

Maya elindeki anahtara baktı. Küçük ve gümüş rengiydi. Posta kutusu anahtarı.

Daire anahtarı içerideydi. Mutfak masasının üstünde. Ekmek listesinin yanında.

"Hayır," dedi Maya kapıya. "Hayır, hayır, hayır."

Terlikleriyle dışarıdaydı. Saat sabahın sekiziydi. Bu şehirde kimseyi tanımıyordu.

Merdivenlerden ayak sesleri geldi. Elinde alışveriş poşetiyle bir adam. Altmış yaşlarında, güler yüzlü, al yanaklıydı.

"Günaydın!" dedi. "Beş numarasınız! Yeni komşusunuz. Ben altı numara, adım da Ben. Biliyor musunuz? Pazartesi kolilerinizi duydum. Koli buraya, koli oraya. Taşınmak zor iştir. Ben buraya otuz yıl önce taşındım. Radyom—"

"Pardon—" dedi Maya sessizce. "Ben... anahtarım içeride kaldı."

Ben durdu. Terliklerine baktı. Elindeki küçük gümüş anahtara baktı.

"Ah," dedi. "Yanlış anahtar. Herkesin başına gelir."

"Önemli değil," dedi Maya. Önemliydi.

"Biliyor musunuz? Birinci kattaki Bayan Rossi'de bütün yedek anahtarlar var. Çayını sekizde içer. Mükemmel zaman. Gelin benimle."

Maya onunla gitti. Ben yol boyunca konuştu. Binayı anlattı. Postacılık yıllarını anlattı. Sabahki radyo şarkılarını anlattı. "Duyuyor musunuz? Kısabilirim!"

"Hayır," dedi Maya. "Güzel... geliyor."

Bayan Rossi kapıyı elinde koca bir çay fincanıyla açtı. Beş dakika sonra yedek anahtar Maya'nın elindeydi.

"Teşekkür ederim," dedi Bayan Rossi'ye.

Kapısının önünde Ben gülümsedi. "Garden Street'e hoş geldiniz, beş numara."

Dairesine girdi. Duvarın öbür tarafında radyo yeniden başladı. Eski şarkılar — kısık ve sıcak.

Maya açık kapısının önünde tek başına durdu.

"Teşekkür ederim, Ben," dedi. Ama çok sessiz söyledi ve sadece duvara.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | The same morning, 6:15. | Aynı sabah, saat 6:15. |  |
| 2 | Number six. |  |  |
| 3 | Ben got up at a quarter past six, because he always did. | Ben, her zamanki gibi saat altı çeyrek geçe kalktı. | at → -de (saat) |
| 4 | He put the radio on, very quiet. | Radyoyu açtı, sesi çok kısık bir şekilde. |  |
| 5 | Old songs. | Eski şarkılar. |  |
| 6 | Then he made tea. | Sonra çay yaptı. |  |
| 7 | He took two cups out of the cupboard. | Dolaptan iki fincan çıkardı. |  |
| 8 | He looked at them for a moment. | Bir anlığına onlara baktı. |  |
| 9 | Then he put one cup back. | Sonra bir fincanı geri koydu. |  |
| 10 | He drank his tea at the table and read yesterday's newspaper again. | Masada çayını içti ve dünkü gazeteyi bir kez daha okudu. |  |
| 11 | At seven he heard steps in flat number five. | Yedi yaşındayken beş numaralı daireden ayak sesleri duydu. | at → -de (saat); steps → adım; in → içinde; flat → daire; number → numara |
| 12 | He smiled at the wall. | Duvara doğru gülümsedi. | at → -e |
| 13 | That flat was empty for eleven months. | O daire on bir ay boyunca boştu. | flat → daire |
| 14 | "Boxes," he said. |  |  |
| 15 | "Somebody with boxes." | "Elinde kutular olan biri." |  |
| 16 | Then he got his shopping bag. | Sonra alışveriş çantasını aldı. | got → almak |
| 17 | He made a list of four things. | Dört maddelik bir liste hazırladı. |  |
| 18 | He went out early, much too early for the shop. | Erken çıktı; dükkân için çok ama çok erkendi. |  |
| 19 | The door closed behind her. | Kapı arkasında kapandı. |  |
| 20 | Click. | Tıkla. | click → tık sesi |
| 21 | Maya looked at the key in her hand. | Maya elindeki anahtara baktı. | her → onun |
| 22 | It was small and silver. | Küçük ve gümüş rengindeydi. |  |
| 23 | The mailbox key. | Posta kutusu anahtarı. |  |
| 24 | The flat key was inside. | Düz anahtar içerideydi. | flat → daire |
| 25 | On the kitchen table. | Mutfak masasının üzerinde. |  |
| 26 | Next to the bread list. | Ekmek listesinin yanında. |  |
| 27 | "No," Maya said to the door. | "Hayır," dedi Maya kapıya doğru. |  |
| 28 | "No, no, no." |  |  |
| 29 | She was in her slippers. | Terlikleriyle duruyordu. | her → onun |
| 30 | It was eight in the morning. | Saat sabah sekizdi. |  |
| 31 | She knew nobody in this town. | Bu kasabada kimseyi tanımıyordu. |  |
| 32 | Steps came up the stairs. | Merdivenlerden ayak sesleri duyuldu. |  |
| 33 | A man with a shopping bag. | Elinde alışveriş çantası olan bir adam. |  |
| 34 | He was maybe sixty, with a friendly red face. | Altmış yaşlarında bir adamdı; yüzü kızıl ve cana yakındı. |  |
| 35 | "Good morning!" he said. | "Günaydın!" dedi. |  |
| 36 | "You are number five! | "Sen beş numarasın! |  |
| 37 | You are the new neighbour. | Yeni komşu sizsiniz. |  |
| 38 | I am Ben, number six. |  |  |
| 39 | You know what? | Biliyor musun? |  |
| 40 | I heard your boxes on Monday. | Pazartesi günü kutularınızın sesini duydum. | on → -de (gün) |
| 41 | Boxes here, boxes there. | Burada kutular, orada kutular. |  |
| 42 | Moving is hard work. | Taşınmak zor bir iştir. |  |
| 43 | I moved here thirty years ago. | Buraya otuz yıl önce taşındım. |  |
| 44 | My radio—" |  |  |
| 45 | "Sorry—" Maya said quietly. | "Özür dilerim..." dedi Maya alçak sesle. |  |
| 46 | "I... | "Ben... |  |
| 47 | my key is inside." | "Anahtarım içeride." |  |
| 48 | Ben stopped. | Ben durdu. |  |
| 49 | He looked at her slippers. | Terliklerine baktı. | her → onun |
| 50 | He looked at the small silver key in her hand. | Elindeki küçük gümüş anahtara baktı. | her → onun |
| 51 | "Ah," he said. | "Ah," dedi. | ah → ah |
| 52 | "The wrong key. | "Yanlış anahtar. |  |
| 53 | It happens to everybody." | "Bu herkesin başına gelir." |  |
| 54 | "It's fine," Maya said. | "Sorun yok," dedi Maya. | it's → o |
| 55 | It was not fine. | Hiç de iyi değildi. |  |
| 56 | "You know what? | "Biliyor musun? |  |
| 57 | Mrs Rossi on the first floor has all the extra keys. | Birinci kattaki Bayan Rossi’de yedek anahtarların hepsi var. |  |
| 58 | She drinks her tea at eight. | Saat sekizde çayını içer. | her → onun |
| 59 | Perfect time. | Tam zamanı. |  |
| 60 | Come with me." | "Benimle gel." |  |
| 61 | Maya came with him. | Maya da onunla birlikte geldi. |  |
| 62 | Ben talked all the way down. | Ben yol boyunca durmadan konuştu. |  |
| 63 | About the building. | Bina hakkında. |  |
| 64 | About the postman years. | Postacı olarak geçirdiğim yıllar hakkında. |  |
| 65 | About the radio songs in the morning. |  |  |
| 66 | "You hear them? |  |  |
| 67 | I can make it quiet!" | "Orayı sessiz hale getirebilirim!" |  |
| 68 | "No," Maya said. | "Hayır," dedi Maya. |  |
| 69 | "It's... | "Bu... | it's → o |
| 70 | nice." |  |  |
| 71 | Mrs Rossi opened her door with a big cup of tea. | Bayan Rossi, elinde kocaman bir fincan çay ile kapısını açtı. | her → onun; of → dolusu |
| 72 | Five minutes later, Maya had the extra key in her hand. | Beş dakika sonra, Maya yedek anahtarı elinde tutuyordu. | her → onun |
| 73 | "Thank you," she said to Mrs Rossi. | "Teşekkür ederim," dedi Bayan Rossi'ye. |  |
| 74 | At her door, Ben smiled. |  | her → onun |
| 75 | "Welcome to Garden Street, number five." | "Garden Caddesi, 5 numaraya hoş geldiniz." | welcome → hoş geldin |
| 76 | He went into his flat. | Dairesine girdi. | flat → daire |
| 77 | The radio started again on the other side of the wall. | Duvarın diğer tarafında radyo yeniden çalışmaya başladı. |  |
| 78 | Old songs, quiet and warm. | Eski şarkılar, sakin ve sıcak. |  |
| 79 | Maya stood alone in front of her open door. | Maya, açık kapısının önünde tek başına duruyordu. | her → onun |
| 80 | "Thank you, Ben," she said. |  |  |
| 81 | But she said it very quietly, and only to the wall. | Ama bunu çok sessizce söyledi ve sadece duvara doğru. |  |
| 82 | But she said it very quietly, and only to the wall. | Ama bunu çok sessizce söyledi ve sadece duvara doğru. |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 4, doğru %100): Why can't Maya open her door?
- ✓ She has the mailbox key, not the flat key
- The door itself is completely broken
- Ben is holding onto her spare key
- She has lost every one of her keys
- *Açıklama:* Maya'nın elindeki küçük gümüş anahtar posta kutusu anahtarı; daire anahtarı mutfak masasında kalmıştır.

**S2** (çoktan seçmeli · müşteri cevabı 4, doğru %100): In the first scene, Ben takes two cups and puts one back. What does this tell us?
- ✓ It shows that Ben lives there alone
- It shows that one cup is dirty
- It shows that he does not like tea
- It shows he is waiting for Maya
- *Açıklama:* Ben iki fincan çıkarıp birini geri koyar; bu, onun tek başına yaşadığını gösterir.

**S3** (çoktan seçmeli · müşteri cevabı 4, doğru %50): Maya says "It's fine." What is true?
- ✓ It is not fine, but asking for help is hard for her
- It really is completely fine, exactly as she says it seems
- She secretly still has another spare key at home
- She simply just wants to go back to her own bed
- *Açıklama:* Maya "It's fine" dese de aslında iyi değildir; yardım istemek onun için zordur.

**S4** (tür 3 · henüz müşteri cevabı yok): He took two ______ out of the cupboard.
- ✓ cups
- mugs
- bowls
- plates
- *Açıklama:* Vocabulary listesindeki kelime; cümle hikayeden.

# 929 · Eleven Minutes / Ağır Çantayla Yokuş

| Alan | Değer |
|---|---|
| Slug | `the-measure-eleven-minutes` |
| Seviye | A1 |
| Kategori | Sports |
| Dizi | — |
| Kelime / cümle | 256 / 43 |
| Kartta yazan süre | 3 dk |
| Yolculuk | — |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Google Charon · kliplerde: Google Charon |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/the-measure-eleven-minutes.jpg |
| Eklenme / yayın | 2026-07-27 / — |
| Müşteri okuru (tümü) | başlatan 3, bitiren 2, oran %67 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `3fb14c1a6de5a782b26cf5f6326251b9` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** The Bag Was Heavy
- **Açıklama (EN):** The board says eleven minutes. According to the woman waiting beneath it, it has said that for a long while now. Marta decides to walk up the hill instead, heavy bag and all.
- **Açıklama (TR):** Tabelada “on bir dakika” yazıyor; altında bekleyen kadına göre tabela çoktandır aynı şeyi söylüyor. Marta ağır çantasıyla yokuşu yürüyerek çıkmaya karar verir.
- **Özet:** The board says eleven minutes. The woman under the board says it has said that for a long time. Marta decides to walk up the hill with a heavy bag.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

Her bag was heavy and the bus was not coming.

The board at the stop said eleven minutes. A woman sat under the board with a shopping bag.

"Eleven," the woman said. "It has said that for a long time."

"I know this one," Marta said. "It comes."

"Then sit down."

"You will not get there faster."

"I will."

Marta looked up the road. The shop was at the top of the hill. She could walk it before the bus came.

She looked at the board again. Eleven minutes.

"I will walk," she said.

"With that bag?"

"It is not heavy."

The bag was heavy. She put it on her other arm. She started up the hill.

The first street was flat. The second street was not. Her coat was too warm. She could not open it, because of the bag.

At the third street she moved the bag again. Her hand was red where the handle was.

She counted the streets. Four more. Then three.

The bus passed her at the school. The woman with the bag was not at the window.

Then it stopped at the school gate. It stopped again at the lights.

Marta did not stop. Her legs were hot and her ears were cold.

She got to the shop. The bus was still at the corner.

She put the bag on the ground at the door. Her hand had a red line on it.

The bus came and opened its doors. Nobody got out.

She had walked it in eleven minutes.

## Metnin kayıtlı Türkçe çevirisi

Çantası ağırdı ve otobüs gelmiyordu.

Duraktaki tabelada on bir dakika yazıyordu. Tabelanın altında bir kadın, elinde file, oturuyordu.

"On bir," dedi kadın. "Uzun zamandır böyle yazıyor."

"Ben bunu bilirim," dedi Marta. "Gelir."

"O zaman otur."

"Yürüyerek daha çabuk varamazsın."

"Varırım."

Marta yolun yukarısına baktı. Dükkan tepenin başındaydı. Otobüs gelmeden yürüyebilirdi.

Tabelaya bir daha baktı. On bir dakika.

"Yürüyeceğim," dedi.

"O çantayla mı?"

"Ağır değil."

Çanta ağırdı. Çantayı öbür koluna aldı. Tepeye doğru yürümeye başladı.

İlk sokak düzdü. İkinci sokak değildi. Montu fazla sıcaktı. Çanta yüzünden açamıyordu.

Üçüncü sokakta çantayı yine değiştirdi. Sapın olduğu yerde eli kızarmıştı.

Sokakları saydı. Dört tane daha. Sonra üç.

Otobüs onu okulun önünde geçti. Fileli kadın pencerede değildi.

Sonra okul kapısında durdu. Işıklarda bir daha durdu.

Marta durmadı. Bacakları sıcaktı, kulakları soğuktu.

Dükkana vardı. Otobüs hâlâ köşedeydi.

Çantayı kapının önünde yere koydu. Elinde kırmızı bir çizgi vardı.

Otobüs geldi ve kapılarını açtı. Kimse inmedi.

Yolu on bir dakikada yürümüştü.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | Her bag was heavy and the bus was not coming. | Çantası ağırdı ve otobüs gelmiyordu. |  |
| 2 | The board at the stop said eleven minutes. | Durağındaki panoda on bir dakika yazıyordu. | board → tabela; stop → durak |
| 3 | A woman sat under the board with a shopping bag. | Bir kadın, elinde bir alışveriş çantasıyla panonun altında oturuyordu. | board → tabela |
| 4 | "Eleven," the woman said. | "On bir," dedi kadın. |  |
| 5 | "It has said that for a long time." | "Bunu uzun zamandır söylüyor." |  |
| 6 | "I know this one," Marta said. | "Bunu biliyorum," dedi Marta. |  |
| 7 | "It comes." | "Geliyor." |  |
| 8 | "Then sit down." | "Öyleyse otur." |  |
| 9 | "You will not get there faster." | "Oraya daha hızlı varamazsın." | get → varmak |
| 10 | "I will." | "Yapacağım." |  |
| 11 | Marta looked up the road. | Marta yolun ilerisine doğru baktı. |  |
| 12 | The shop was at the top of the hill. | Dükkan tepenin zirvesindeydi. |  |
| 13 | She could walk it before the bus came. | Otobüs gelmeden önce o yolu yürüyebilirdi. | before → önce |
| 14 | She looked at the board again. | Tahtaya tekrar baktı. | board → tabela |
| 15 | Eleven minutes. | On bir dakika. |  |
| 16 | "I will walk," she said. | "Yürüyeceğim," dedi. |  |
| 17 | "With that bag?" | "O çanta ile mi?" |  |
| 18 | "It is not heavy." | "Ağır değil." |  |
| 19 | The bag was heavy. | Çanta ağırdı. |  |
| 20 | She put it on her other arm. | Onu diğer koluna taktı. |  |
| 21 | She started up the hill. | Tepeye doğru yürümeye başladı. |  |
| 22 | The first street was flat. |  |  |
| 23 | The second street was not. |  |  |
| 24 | Her coat was too warm. |  | warm → sıcak |
| 25 | She could not open it, because of the bag. |  | open → açmak |
| 26 | At the third street she moved the bag again. |  | moved → yerini değiştirmek |
| 27 | Her hand was red where the handle was. |  | where → (…olduğu) yerde |
| 28 | She counted the streets. |  |  |
| 29 | Four more. |  |  |
| 30 | Then three. |  |  |
| 31 | The bus passed her at the school. |  |  |
| 32 | The woman with the bag was not at the window. |  |  |
| 33 | Then it stopped at the school gate. | Sonra okul kapısında durdu. |  |
| 34 | It stopped again at the lights. | Trafik ışıklarında yine durdu. | lights → trafik ışığı |
| 35 | Marta did not stop. | Marta durmadı. |  |
| 36 | Her legs were hot and her ears were cold. | Bacakları sıcaktı, kulakları ise soğuktu. |  |
| 37 | She got to the shop. |  | got → varmak |
| 38 | The bus was still at the corner. |  |  |
| 39 | She put the bag on the ground at the door. |  | ground → yer |
| 40 | Her hand had a red line on it. |  |  |
| 41 | The bus came and opened its doors. |  | opened → açmak |
| 42 | Nobody got out. |  |  |
| 43 | She had walked it in eleven minutes. |  |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 2, doğru %100): Why does Marta decide to walk?
- The bus fare is simply too expensive today
- ✓ The board says eleven; she thinks she can win
- She wants to leave the bag at the bus stop
- The bus route does not stop near her shop
- *Açıklama:* "She could walk it before the bus came."

**S2** (çoktan seçmeli · müşteri cevabı 2, doğru %50): The woman says "You will not get there faster." Marta answers "I will." What does this show?
- She will actually just sit down and wait
- ✓ She has turned the eleven minutes into a race
- She is quite angry with the older woman
- She is waiting for a completely different bus
- *Açıklama:* Cevap oturmaya değil, yürümeye verilmiş; ölçü bir bahse dönüşüyor.

**S3** (doğru/yanlış · müşteri cevabı 2, doğru %100): Marta reaches the shop before the bus does.
- ✓ True
- False
- *Açıklama:* "She got to the shop. The bus was still at the corner."

**S4** (tür 3 · henüz müşteri cevabı yok): "Her hand was red where the ______ was."
- ✓ handle
- strap
- corner
- zipper
- *Açıklama:* Yükün bedeli söylenmez; elde bıraktığı izle gösterilir.

# 1124 · Ketchup Had No Tomatoes / Domatessiz Ketçap

| Alan | Değer |
|---|---|
| Slug | `wasnt-always-ketchup-had-no-tomatoes` |
| Seviye | A1 |
| Kategori | Culture |
| Dizi | — |
| Kelime / cümle | 221 / 36 |
| Kartta yazan süre | 3 dk |
| Yolculuk | — |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Christopher (ElevenLabs, İngiliz) · kliplerde: Christopher (ElevenLabs, İngiliz) |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/cover-wasnt-always-ketchup-had-no-tomatoes-0112.jpg |
| Eklenme / yayın | 2026-11-30 / 2026-12-03 |
| Müşteri okuru (tümü) | başlatan 2, bitiren 2, oran %100 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `8c25ed45ac1eaa51156800d402c7abb9` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** A Sauce Made From Fish
- **Açıklama (EN):** The sauce in the red bottle in your kitchen tastes of tomatoes. The first ketchup had no tomatoes at all: it was a dark sauce made from salted fish in China, and sailors carried it aboard their ships.
- **Açıklama (TR):** Mutfaktaki kırmızı şişedeki sos domates tadında. İlk ketçapta ise hiç domates yoktu: Çin'de tuzlu balıklardan yapılan koyu bir sostu ve denizciler onu gemilerine alırdı.
- **Özet:** The red bottle in the kitchen tastes of tomatoes. The first ketchup did not. It came out of jars of salted fish, and it travelled the world before a single tomato went into it.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

Almost every kitchen has a red bottle. The sauce inside is thick and sweet. It tastes of tomatoes. The first ketchup was not like this. It had no tomatoes at all.

**A sauce made from fish**

Three hundred years ago, cooks in China made a sauce. They put small fish into big jars. They added a lot of salt. Then they closed the jars and waited. After some months, the fish turned into sauce. It was dark, salty and strong. Their word for it sounded like ketchup. Sailors bought it for their ships. The sauce stayed good for many months. On a long trip by ship, this was very important.

**Cooks in England try again**

Sailors took the sauce home to England. English cooks wanted to make it too. So they used other things. Some cooks used mushrooms. Some used nuts. Some used beans. Every kitchen made a different ketchup. For a hundred years, English ketchup was mushroom sauce.

**The tomato wins**

Later, cooks in America tried tomatoes. Tomatoes were cheap and soft and red. They made a thick bright sauce. It looked good on the table. People liked it. Shops sold more and more. The mushroom ketchup slowly went away.

The red bottle in the kitchen is quite new. The name ketchup is old. The tomatoes in it are new.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | Almost every kitchen has a red bottle. |  |  |
| 2 | The sauce inside is thick and sweet. |  | inside → içeride |
| 3 | It tastes of tomatoes. |  | tastes → tadında olmak |
| 4 | The first ketchup was not like this. |  | ketchup → ketçap |
| 5 | It had no tomatoes at all. |  | no → hiç |
| 6 | A sauce made from fish |  |  |
| 7 | Three hundred years ago, cooks in China made a sauce. |  |  |
| 8 | They put small fish into big jars. |  |  |
| 9 | They added a lot of salt. |  |  |
| 10 | Then they closed the jars and waited. |  |  |
| 11 | After some months, the fish turned into sauce. |  |  |
| 12 | It was dark, salty and strong. |  |  |
| 13 | Their word for it sounded like ketchup. |  |  |
| 14 | Sailors bought it for their ships. |  |  |
| 15 | The sauce stayed good for many months. |  |  |
| 16 | On a long trip by ship, this was very important. |  | by → ile |
| 17 | Cooks in England try again |  |  |
| 18 | Sailors took the sauce home to England. |  |  |
| 19 | English cooks wanted to make it too. |  | english → İngiliz |
| 20 | So they used other things. |  |  |
| 21 | Some cooks used mushrooms. |  |  |
| 22 | Some used nuts. |  | nuts → kuruyemiş |
| 23 | Some used beans. |  |  |
| 24 | Every kitchen made a different ketchup. |  | ketchup → ketçap |
| 25 | For a hundred years, English ketchup was mushroom sauce. |  | english → İngiliz; ketchup → ketçap |
| 26 | The tomato wins |  | wins → kazanmak |
| 27 | Later, cooks in America tried tomatoes. |  | cooks → aşçı |
| 28 | Tomatoes were cheap and soft and red. |  |  |
| 29 | They made a thick bright sauce. |  |  |
| 30 | It looked good on the table. |  | looked → görünmek |
| 31 | People liked it. |  |  |
| 32 | Shops sold more and more. |  |  |
| 33 | The mushroom ketchup slowly went away. |  | ketchup → ketçap |
| 34 | The red bottle in the kitchen is quite new. |  |  |
| 35 | The name ketchup is old. |  | ketchup → ketçap |
| 36 | The tomatoes in it are new. |  |  |

## Quiz

**S1** (çoktan seçmeli · henüz müşteri cevabı yok): What was the first ketchup made from?
- Tomatoes and sugar
- ✓ Small fish and salt
- Mushrooms and nuts
- Beans and water
- *Açıklama:* Metin: "They put small fish into big jars. They added a lot of salt."

**S2** (çoktan seçmeli · henüz müşteri cevabı yok): Why did sailors like the sauce?
- It was sweet
- It was cheap in England
- ✓ It stayed good for a long time
- It was red
- *Açıklama:* "The sauce stayed good for many months. On a long trip by ship, this was very important."

**S3** (doğru/yanlış · henüz müşteri cevabı yok): English cooks made ketchup only with tomatoes.
- True
- ✓ False
- *Açıklama:* "So they used other things. Some cooks used mushrooms."

**S4** (çoktan seçmeli · henüz müşteri cevabı yok): They put small fish into big ______.
- ✓ jars
- ships
- bottles
- fields
- *Açıklama:* "They put small fish into big jars."

**S5** (çoktan seçmeli · henüz müşteri cevabı yok): Why is the word *ketchup* older than tomato ketchup?
- ✓ Because the word came from an old fish sauce
- Because tomatoes are very old
- Because English cooks made the word
- Because shops sold it first
- *Açıklama:* Ad balıklı sostan geliyor; domates çok sonra girdi — "The name ketchup is old. The tomatoes in it are new."

# 1215 · Snow Monkeys / Kaplıcadaki Maymunlar

| Alan | Değer |
|---|---|
| Slug | `snow-monkeys` |
| Seviye | A1 |
| Kategori | Nature |
| Dizi | — |
| Kelime / cümle | 264 / 37 |
| Kartta yazan süre | 3 dk |
| Yolculuk | — |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Amsdell (ElevenLabs) · kliplerde: Amsdell (ElevenLabs) |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/cover-snow-monkeys-0112.jpg |
| Eklenme / yayın | 2026-11-30 / 2026-12-03 |
| Müşteri okuru (tümü) | başlatan 2, bitiren 2, oran %100 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `2f1863d17d038c7387b6f7f820d21322` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** It Began in 1963
- **Açıklama (EN):** In the mountains of Japan, monkeys sit in a hot pool as snow falls on their heads. It all began on a cold day in 1963, with a single young monkey.
- **Açıklama (TR):** Japonya dağlarında maymunlar, kar başlarına yağarken sıcak bir havuzda oturur. Her şey 1963'te soğuk bir günde tek bir genç maymunla başladı.
- **Özet:** In the mountains of Japan, monkeys sit in a hot pool while snow falls on their heads. It started with one young monkey, one cold day, in 1963.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

High in the mountains of Japan, it is winter. Snow covers the trees and the rocks. In the middle of the snow there is a pool of hot water. Twenty monkeys are sitting in the pool. Their faces are red. Their fur is wet. Snow falls on their heads and melts. They do not move. They look like old men in a bath. These monkeys did not do it until one cold day in 1963.

### The first one in

Hot water comes out of the ground in these mountains. People built a small hotel there. It had a hot pool outside for the guests. The monkeys lived in the forest around it. They came close to the hotel for food. But they stayed out of the water. One winter day, a young female walked to the edge of the pool. She looked at the warm water, and she got in. She sat there. She did not get out.

### The others watch

The other monkeys watched her from the snow. A few more got in. Then more. The mothers took their babies in. A few winters later, the whole group used the hot water. They sat in it every cold day. Nobody taught them. They learned from one monkey, and then from each other.

### A pool of their own

The hotel guests did not want to share a bath with monkeys. So people built a second pool, only for the monkeys. It is a little way up the valley. The monkeys use it every winter. In summer the air is warm, so they do not go in. They stay in the forest until the snow comes back.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | High in the mountains of Japan, it is winter. | Japonya’nın yüksek dağlarında kış mevsimidir. |  |
| 2 | Snow covers the trees and the rocks. | Kar, ağaçları ve kayaları kaplıyor. |  |
| 3 | In the middle of the snow there is a pool of hot water. | Karın ortasında bir sıcak su birikintisi var. |  |
| 4 | Twenty monkeys are sitting in the pool. |  |  |
| 5 | Their faces are red. | Yüzleri kızarmış. |  |
| 6 | Their fur is wet. |  |  |
| 7 | Snow falls on their heads and melts. | Kar başlarına yağıyor ve eriyor. |  |
| 8 | They do not move. |  |  |
| 9 | They look like old men in a bath. | Sanki banyoda duran yaşlı adamlara benziyorlar. | look → görünmek |
| 10 | These monkeys did not do it until one cold day in 1963. | Bu maymunlar da 1963'teki soğuk bir güne kadar bunu yapmıyordu. |  |
| 11 | The first one in |  |  |
| 12 | Hot water comes out of the ground in these mountains. | Bu dağlarda yer altından sıcak su fışkırıyor. |  |
| 13 | People built a small hotel there. | İnsanlar orada küçük bir otel inşa ettiler. |  |
| 14 | It had a hot pool outside for the guests. |  |  |
| 15 | The monkeys lived in the forest around it. |  |  |
| 16 | They came close to the hotel for food. |  | close → yakın |
| 17 | But they stayed out of the water. |  |  |
| 18 | One winter day, a young female walked to the edge of the pool. | Bir kış günü, genç bir kadın havuzun kenarına doğru yürüdü. |  |
| 19 | She looked at the warm water, and she got in. | Sıcak suya baktı ve içine girdi. |  |
| 20 | She sat there. |  |  |
| 21 | She did not get out. |  |  |
| 22 | The others watch |  |  |
| 23 | The other monkeys watched her from the snow. | Diğer maymunlar karın üzerinden onu izliyorlardı. |  |
| 24 | A few more got in. | Birkaç maymun daha suya girdi. | got → içeri girmek; in → içeri girmek |
| 25 | Then more. |  |  |
| 26 | The mothers took their babies in. |  |  |
| 27 | A few winters later, the whole group used the hot water. | Birkaç kış sonra, tüm grup sıcak suyu kullandı. |  |
| 28 | They sat in it every cold day. |  |  |
| 29 | Nobody taught them. | Kimse onlara öğretmemişti. |  |
| 30 | They learned from one monkey, and then from each other. | Önce bir maymundan, sonra da birbirlerinden öğrendiler. |  |
| 31 | A pool of their own |  |  |
| 32 | The hotel guests did not want to share a bath with monkeys. | Otel misafirleri maymunlarla banyoyu paylaşmak istemediler. |  |
| 33 | So people built a second pool, only for the monkeys. |  |  |
| 34 | It is a little way up the valley. | Vadinin biraz yukarısında yer alıyor. |  |
| 35 | The monkeys use it every winter. |  |  |
| 36 | In summer the air is warm, so they do not go in. |  |  |
| 37 | They stay in the forest until the snow comes back. |  |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 2, doğru %50): Where does the hot water come from?
- From the hotel kitchen
- ✓ From the ground
- From the sea
- From melted snow
- *Açıklama:* "Hot water comes out of the ground in these mountains."

**S2** (çoktan seçmeli · müşteri cevabı 2, doğru %50): Who was the first monkey in the pool?
- An old male
- A baby
- ✓ A young female
- The biggest monkey
- *Açıklama:* "a young female walked to the edge of the pool... she got in."

**S3** (çoktan seçmeli · müşteri cevabı 2, doğru %100): How did the other monkeys learn to use the pool?
- People taught them
- ✓ They watched the first monkey and then each other
- They fell in
- They were carried in by the hotel guests
- *Açıklama:* "Nobody taught them. They learned from one monkey, and then from each other."

**S4** (çoktan seçmeli · müşteri cevabı 2, doğru %100): Why did people build a second pool?
- The first pool was too small
- ✓ The hotel guests did not want to bathe with monkeys
- The monkeys asked for it
- The first pool got cold
- *Açıklama:* "The hotel guests did not want to share a bath with monkeys. So people built a second pool, only for the monkeys."

**S5** (doğru/yanlış · müşteri cevabı 2, doğru %100): The monkeys use the hot pool in summer too.
- True
- ✓ False
- *Açıklama:* "In summer the air is warm, so they do not go in."

# 831 · Milk and Bread / Süt ve Ekmek

| Alan | Değer |
|---|---|
| Slug | `new-in-town-s1e3-milk-and-bread` |
| Seviye | A1 |
| Kategori | Daily Life |
| Dizi | New in Town / Kasabaya Yeni Geldi · 1. sezon 3. bölüm |
| Kelime / cümle | 427 / 75 |
| Kartta yazan süre | 4 dk |
| Yolculuk | new-in-town 3. durak |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Google Umbriel · kliplerde: Google Umbriel |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/new-in-town-s1e3-milk-and-bread.jpg |
| Eklenme / yayın | 2026-07-27 / — |
| Müşteri okuru (tümü) | başlatan 1, bitiren 1, oran %100 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `b2a8fa3e4a6491aec3c5b7be0e954bbb` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** The Shopkeeper's Notebook
- **Açıklama (EN):** At twenty to six in the morning, before the shop opens, Mr Costa reads yesterday's page in his notebook. On Wednesday, milk and bread are already waiting on the counter before Maya even arrives — and at the door she tells him her name, so he opens a new page just for her.
- **Açıklama (TR):** Sabah altıya yirmi kala, dükkân açılmadan önce Bay Costa defterindeki dünün sayfasını okur. Çarşamba günü Maya gelmeden tezgâhta süt ve ekmek durur — ve kapıda Maya ona adını söyler, o da bunun için yeni bir sayfa açar.
- **Özet:** At twenty to six in the morning, before the shop opens, Mr Costa writes tomorrow's list from last night's page. On Wednesday there is milk and bread on the counter before Maya comes in — and at the door she gives him her name, and he opens a new page for it.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** Gri kedi yine kapıda. Maya "Sen benim kedim değilsin" diyor. Kedi hâlâ aynı fikirde değil.
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

*Wednesday, 5:40 in the morning. The back of the shop.*

Mr Costa opened the shop at six, but he came at half past five.

First the bread. Then the oranges. Then the notebook.

The notebook was small and old. He put it on the box of oranges. It was the same box every morning. Then he read yesterday's page.

*Mrs Rossi — tea, biscuits. Ben, number six — four things, always four. New girl, number five — milk, bread, eggs. Then milk and bread.*

He looked at the last line for a moment.

"Rain today," he said, to the oranges.

Then he took one bottle of milk and one bread. He put them on the counter, next to the till. He wrote nothing in the notebook. He did not have a name for that page yet.

---

The small shop smelled like bread and oranges.

Maya took a basket. Milk, bread, eggs, tea. The man behind the counter was maybe sixty. He had grey hair and slow, careful hands.

"Good evening," Maya said.

"Good evening. Bag?"

"No, thank you."

"Good, good."

That was all. Maya paid and went home. But the light of the shop stayed warm behind her. She walked in that light all the way down the street.

On Tuesday she came again. Milk and bread.

"No eggs today?" the man asked.

Maya looked up. He remembered.

"No... just milk and bread. Thank you."

"Good, good."

On Wednesday it rained. Maya ran into the shop with wet hair. On the counter, next to the till, stood one bottle of milk and one bread.

"For me?" Maya asked.

"You come at six," the man said. "It is six."

Maya paid. Her face was warm. At the door, she stopped.

"My name is Maya," she said. "Number five, Garden Street."

The man took the small notebook from under the counter. He opened a new page. He wrote slowly, with his careful hands.

"Maya," he said. "Milk and bread. I am Mr Costa."

"Thank you, Mr Costa."

"New page for new people," he said. "Good, good."

Outside, the rain was small and soft now. On the step of the shop sat the grey cat from the wall. It looked at Maya's bag. It looked at Maya.

"This is my milk," Maya told the cat.

The cat followed her. It followed her down the street, past the bus stop, to the door of number five. Then it sat down and waited.

"You don't live here," Maya said.

The cat looked at her with green eyes and did not agree.

## Metnin kayıtlı Türkçe çevirisi

*Çarşamba, sabah 05:40. Dükkanın arka tarafı.*

Mr Costa dükkanı altıda açıyordu ama beş buçukta geliyordu.

Önce ekmek. Sonra portakallar. Sonra defter.

Defter küçük ve eskiydi. Onu portakal kasasının üstüne koydu. Her sabah aynı kasaydı. Sonra dünkü sayfayı okudu.

*Mrs Rossi — çay, bisküvi. Ben, altı numara — dört şey, her zaman dört. Yeni kız, beş numara — süt, ekmek, yumurta. Sonra süt ve ekmek.*

Son satıra bir an baktı.

"Bugün yağmur var," dedi portakallara.

Sonra bir şişe süt ve bir ekmek aldı. Onları kasanın yanına, tezgaha koydu. Deftere hiçbir şey yazmadı. O sayfa için henüz bir adı yoktu.

---

Küçük dükkan ekmek ve portakal kokuyordu.

Maya bir sepet aldı. Süt, ekmek, yumurta, çay. Tezgahın arkasındaki adam altmış yaşlarındaydı. Kır saçlı, yavaş ve özenli elleri vardı.

"İyi akşamlar," dedi Maya.

"İyi akşamlar. Poşet?"

"Hayır, teşekkürler."

"İyi, iyi."

Hepsi buydu. Maya ödedi ve eve gitti. Ama dükkanın ışığı arkasında sıcacık kaldı. Sokağın sonuna kadar o ışığın içinde yürüdü.

Salı günü yine geldi. Süt ve ekmek.

"Bugün yumurta yok mu?" diye sordu adam.

Maya başını kaldırdı. Hatırlamıştı.

"Yok... sadece süt ve ekmek. Teşekkürler."

"İyi, iyi."

Çarşamba günü yağmur yağdı. Maya ıslak saçlarla dükkana koştu. Tezgahın üstünde, kasanın yanında bir şişe süt ve bir ekmek duruyordu.

"Benim için mi?" diye sordu Maya.

"Altıda geliyorsunuz," dedi adam. "Saat altı."

Maya ödedi. Yüzü sıcacıktı. Kapıda durdu.

"Adım Maya," dedi. "Beş numara, Garden Street."

Adam tezgahın altından küçük defteri çıkardı. Yeni bir sayfa açtı. Özenli elleriyle, yavaş yavaş yazdı.

"Maya," dedi. "Süt ve ekmek. Ben Mr Costa."

"Teşekkürler, Mr Costa."

"Yeni insanlara yeni sayfa," dedi. "İyi, iyi."

Dışarıda yağmur artık ince ve yumuşaktı. Dükkanın basamağında duvardaki gri kedi oturuyordu. Maya'nın poşetine baktı. Maya'ya baktı.

"Bu benim sütüm," dedi Maya kediye.

Kedi peşinden geldi. Sokaktan aşağı peşinden geldi;, otobüs durağını geçip beş numaranın kapısına kadar. Sonra oturdu ve bekledi.

"Sen burada oturmuyorsun," dedi Maya.

Kedi yeşil gözleriyle ona baktı ve aynı fikirde olmadı.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | Wednesday, 5:40 in the morning. |  |  |
| 2 | The back of the shop. |  |  |
| 3 | Mr Costa opened the shop at six, but he came at half past five. |  | at → saatinde; at → saatinde |
| 4 | First the bread. |  |  |
| 5 | Then the oranges. |  |  |
| 6 | Then the notebook. |  |  |
| 7 | The notebook was small and old. |  |  |
| 8 | He put it on the box of oranges. |  |  |
| 9 | It was the same box every morning. |  |  |
| 10 | Then he read yesterday's page. |  |  |
| 11 | Mrs Rossi — tea, biscuits. |  |  |
| 12 | Ben, number six — four things, always four. |  |  |
| 13 | New girl, number five — milk, bread, eggs. |  |  |
| 14 | Then milk and bread. |  |  |
| 15 | He looked at the last line for a moment. |  | line → satır |
| 16 | "Rain today," he said, to the oranges. |  |  |
| 17 | Then he took one bottle of milk and one bread. |  |  |
| 18 | He put them on the counter, next to the till. |  |  |
| 19 | He wrote nothing in the notebook. |  |  |
| 20 | He did not have a name for that page yet. |  | did → (yardımcı fiil); yet → henüz |
| 21 | The small shop smelled like bread and oranges. |  |  |
| 22 | Maya took a basket. |  |  |
| 23 | Milk, bread, eggs, tea. |  |  |
| 24 | The man behind the counter was maybe sixty. |  |  |
| 25 | He had grey hair and slow, careful hands. |  | slow → yavaş |
| 26 | "Good evening," Maya said. |  |  |
| 27 | "Good evening. |  |  |
| 28 | Bag?" |  |  |
| 29 | "No, thank you." |  |  |
| 30 | "Good, good." |  |  |
| 31 | That was all. | Hepsi bu kadar. |  |
| 32 | Maya paid and went home. |  |  |
| 33 | But the light of the shop stayed warm behind her. |  |  |
| 34 | She walked in that light all the way down the street. |  |  |
| 35 | On Tuesday she came again. |  | on → günü |
| 36 | Milk and bread. |  |  |
| 37 | "No eggs today?" the man asked. |  |  |
| 38 | Maya looked up. |  |  |
| 39 | He remembered. |  |  |
| 40 | "No... |  |  |
| 41 | just milk and bread. |  | just → sadece |
| 42 | Thank you." |  |  |
| 43 | "Good, good." |  |  |
| 44 | On Wednesday it rained. |  | on → günü |
| 45 | Maya ran into the shop with wet hair. |  | ran → koşarak girmek; into → koşarak girmek |
| 46 | On the counter, next to the till, stood one bottle of milk and one bread. |  |  |
| 47 | "For me?" |  |  |
| 48 | Maya asked. |  |  |
| 49 | "You come at six," the man said. |  | at → saatinde |
| 50 | "It is six." |  |  |
| 51 | Maya paid. |  |  |
| 52 | Her face was warm. |  | her → onun |
| 53 | At the door, she stopped. |  |  |
| 54 | "My name is Maya," she said. |  |  |
| 55 | "Number five, Garden Street." |  |  |
| 56 | The man took the small notebook from under the counter. |  |  |
| 57 | He opened a new page. |  |  |
| 58 | He wrote slowly, with his careful hands. |  |  |
| 59 | "Maya," he said. |  |  |
| 60 | "Milk and bread. |  |  |
| 61 | I am Mr Costa." |  |  |
| 62 | "Thank you, Mr Costa." |  |  |
| 63 | "New page for new people," he said. |  |  |
| 64 | "Good, good." |  |  |
| 65 | Outside, the rain was small and soft now. |  |  |
| 66 | On the step of the shop sat the grey cat from the wall. |  | step → basamak |
| 67 | It looked at Maya's bag. |  |  |
| 68 | It looked at Maya. |  |  |
| 69 | "This is my milk," Maya told the cat. |  |  |
| 70 | The cat followed her. |  |  |
| 71 | It followed her down the street, past the bus stop, to the door of number five. |  | past → yanından |
| 72 | Then it sat down and waited. |  |  |
| 73 | "You don't live here," Maya said. |  | don't → olumsuz yardımcı |
| 74 | The cat looked at her with green eyes and did not agree. |  | did → olumsuz yardımcı |
| 75 | The cat looked at her with green eyes and did not agree. |  | did → olumsuz yardımcı |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 2, doğru %100): What waits on the counter on Wednesday?
- ✓ Maya's milk and bread
- The small notebook
- A new empty basket
- A hot cup of tea
- *Açıklama:* Yagmurlu carsamba: Maya iceri girdiginde tezgahin ustunde bir sise sut ve bir ekmek duruyor — "You come at six. It is six."

**S2** (çoktan seçmeli · müşteri cevabı 2, doğru %50): In the first scene, why does Mr Costa write nothing in the notebook?
- ✓ He does not know Maya's name yet
- He has forgotten yesterday's list
- The page in the notebook is full
- His pen is broken this morning
- *Açıklama:* Metin: "He did not have a name for that page yet" — sayfayi acacak isim henuz yok.

**S3** (çoktan seçmeli · müşteri cevabı 2, doğru %50): Mr Costa says very few words. What shows that he is warm?
- ✓ He remembers and opens a new page
- He smiles warmly at her all the time
- He talks about the weather with her
- He gives Maya her milk for nothing
- *Açıklama:* Sicaklik jestlerde: yumurtayi ve gelis saatini hatirlar, sonra Maya adini soyleyince deftere yeni bir sayfa acar.

**S4** (tür 3 · henüz müşteri cevabı yok): "New ______ for new people," he said.
- ✓ page
- shop
- milk
- name
- *Açıklama:* Vocabulary listesindeki kelime; cümle hikayeden.

# 832 · The Cat at the Door / Kapıdaki Kedi

| Alan | Değer |
|---|---|
| Slug | `new-in-town-s1e4-the-cat-at-the-door` |
| Seviye | A1 |
| Kategori | Daily Life |
| Dizi | New in Town / Kasabaya Yeni Geldi · 1. sezon 4. bölüm |
| Kelime / cümle | 435 / 70 |
| Kartta yazan süre | 4 dk |
| Yolculuk | new-in-town 4. durak |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Google Umbriel · kliplerde: Google Umbriel |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/new-in-town-s1e4-the-cat-at-the-door.jpg |
| Eklenme / yayın | 2026-07-27 / — |
| Müşteri okuru (tümü) | başlatan 1, bitiren 1, oran %100 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `05a9954e2c5ed3eaab54b5b00f3f6a7c` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** Nobody Gives It a Name
- **Açıklama (EN):** For two winters now, a grey cat nobody has named keeps turning up on Maya's step. Maya, for her part, is determined to say, 'You are not my cat.'
- **Açıklama (TR):** İki kıştır kimsenin ad koymadığı gri kedi yine Maya’nın basamağında. Maya ise “Sen benim kedim değilsin” demekte kararlı.
- **Özet:** Two winters ago a grey cat came down Garden Street in the snow, and three people fed it in the same week, and not one of them gave it a name. This morning it is on Maya's step again. Maya says "You are not my cat" — and then she buys two cans of cat food.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** Sokakta iki tane 7 numaralı otobüs var. Yalnız biri merkeze gidiyor.
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

*Two winters ago. Garden Street, in the snow.*

The cat came down the street in January, and it was very thin.

Mrs Rossi saw it first. She put out some fish on a saucer, by her door. "Poor thing," she said.

Then Ben saw it. He put out milk in a small bowl. He talked to it for ten minutes. The cat listened and did not answer.

Then Mr Costa saw it, at the shop door in the evening. He put out food on a piece of paper.

"You have a home?" he asked the cat.

The cat ate the food and looked up the dark street.

Mr Costa went inside and opened his notebook. He did not write the cat down. The cat was not a customer, and it had no name.

Three people fed it that week. Nobody said a name out loud. And the cat stayed.

---

In the morning, the cat was at the door.

It sat on the step of number five and looked up.

"Good morning," Maya said. "You are not my cat."

The cat did not agree. It did not leave.

Maya walked to the shop. The cat walked with her. At the shop door it sat down and waited. It knew the rules.

Inside, Maya took milk and bread. Then she stood in front of the cat food for a long time. Small cans with pictures of happy cats.

She took one can. Then two.

At the counter, Mr Costa looked at the cans. He looked at Maya.

"The grey cat," Maya said. "It waits at my door. It's not my cat."

"Good, good," said Mr Costa.

He opened his small notebook. He found her page and wrote slowly.

"Maya," he read. "Milk, bread, cat."

"It's NOT my cat," Maya said again.

"Good, good," said Mr Costa.

At home, Maya put the food on an old plate. She put the plate on the step, outside.

"Outside," she told the cat. "You live outside."

The cat ate everything. Then it washed its face and sat next to the empty plate, like a small grey king.

In the evening, Maya asked Ben about the cat.

"That cat? Nobody's cat," Ben said. "It came two winters ago. You know what? Everybody feeds it. Mrs Rossi, Mr Costa, me. Everybody feeds it — but nobody gives it a name."

"Why not?"

"A name is a big thing," Ben said. "A name means: you are mine."

That night, Maya looked out of the window. The cat sat on the wall, in its place.

"Good night, cat," she said. Just cat. For now.

## Metnin kayıtlı Türkçe çevirisi

*İki kış önce. Garden Street, karda.*

Kedi ocak ayında sokağa geldi ve çok zayıftı.

Onu ilk Bayan Rossi gördü. Kapısının yanına, bir tabağa biraz balık koydu. "Yavrucak," dedi.

Sonra Ben gördü. Küçük bir kaseye süt koydu. Onunla on dakika konuştu. Kedi dinledi ve cevap vermedi.

Sonra Mr Costa gördü, akşam dükkanın kapısında. Bir kağıdın üstüne mama koydu.

"Evin var mı?" diye sordu kediye.

Kedi mamayı yedi ve karanlık sokağa doğru baktı.

Mr Costa içeri girip defterini açtı. Kediyi yazmadı. Kedi müşteri değildi ve adı yoktu.

O hafta üç kişi onu besledi. Kimse yüksek sesle bir isim söylemedi. Ve kedi kaldı.

---

Sabah, kedi kapıdaydı.

Beş numaranın basamağında oturmuş, yukarı bakıyordu.

"Günaydın," dedi Maya. "Sen benim kedim değilsin."

Kedi aynı fikirde değildi. Gitmedi de.

Maya dükkana yürüdü. Kedi onunla yürüdü. Dükkanın kapısında oturdu ve bekledi. Kuralları biliyordu.

İçeride Maya süt ve ekmek aldı. Sonra kedi mamalarının önünde uzun süre durdu. Üstünde mutlu kedi resimleri olan küçük konserveler.

Bir tane aldı. Sonra iki.

Kasada Mr Costa konservelere baktı. Maya'ya baktı.

"Gri kedi," dedi Maya. "Kapımda bekliyor. Benim kedim değil."

"İyi, iyi," dedi Mr Costa.

Küçük defterini açtı. Sayfasını buldu ve yavaşça yazdı.

"Maya," diye okudu. "Süt, ekmek, kedi."

"Benim kedim DEĞİL," dedi Maya yeniden.

"İyi, iyi," dedi Mr Costa.

Evde Maya mamayı eski bir tabağa koydu. Tabağı basamağa, dışarıya koydu.

"Dışarısı," dedi kediye. "Sen dışarıda yaşıyorsun."

Kedi her şeyi yedi. Sonra yüzünü yıkadı ve boş tabağın yanına oturdu; küçük, gri bir kral gibi.

Akşam Maya kediyi Ben'e sordu.

"O kedi mi? Kimsenin kedisi," dedi Ben. "İki kış önce geldi. Biliyor musun? Herkes besliyor. Bayan Rossi, Mr Costa, ben. Herkes besliyor — ama kimse isim vermiyor."

"Neden?"

"İsim büyük şeydir," dedi Ben. "İsim demek: sen benimsin demek."

O gece Maya pencereden baktı. Kedi duvarın üstünde, kendi yerinde oturuyordu.

"İyi geceler, kedi," dedi. Sadece kedi. Şimdilik.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | Two winters ago. |  |  |
| 2 | Garden Street, in the snow. |  |  |
| 3 | The cat came down the street in January, and it was very thin. |  | thin → zayıf |
| 4 | Mrs Rossi saw it first. |  |  |
| 5 | She put out some fish on a saucer, by her door. |  | put → dışarı koymak; out → dışarı koymak; by → yanında; her → (bayan) onun |
| 6 | "Poor thing," she said. |  | poor → zavallı |
| 7 | Then Ben saw it. |  |  |
| 8 | He put out milk in a small bowl. |  | put → dışarı koymak; out → dışarı koymak |
| 9 | He talked to it for ten minutes. |  | for → boyunca |
| 10 | The cat listened and did not answer. |  |  |
| 11 | Then Mr Costa saw it, at the shop door in the evening. |  |  |
| 12 | He put out food on a piece of paper. |  | put → dışarı koymak; out → dışarı koymak |
| 13 | "You have a home?" he asked the cat. |  |  |
| 14 | The cat ate the food and looked up the dark street. |  | looked → bakmak; up → yukarısına |
| 15 | Mr Costa went inside and opened his notebook. |  |  |
| 16 | He did not write the cat down. |  |  |
| 17 | The cat was not a customer, and it had no name. |  | no → hiç |
| 18 | Three people fed it that week. |  |  |
| 19 | Nobody said a name out loud. |  | out → yüksek sesle; loud → yüksek sesle |
| 20 | And the cat stayed. |  |  |
| 21 | In the morning, the cat was at the door. |  |  |
| 22 | It sat on the step of number five and looked up. |  | step → basamak; looked → yukarı bakmak; up → yukarı bakmak |
| 23 | "Good morning," Maya said. |  |  |
| 24 | "You are not my cat." |  |  |
| 25 | The cat did not agree. |  |  |
| 26 | It did not leave. |  |  |
| 27 | Maya walked to the shop. |  |  |
| 28 | The cat walked with her. |  |  |
| 29 | At the shop door it sat down and waited. |  |  |
| 30 | It knew the rules. |  |  |
| 31 | Inside, Maya took milk and bread. |  |  |
| 32 | Then she stood in front of the cat food for a long time. |  |  |
| 33 | Small cans with pictures of happy cats. |  |  |
| 34 | She took one can. |  | can → kutu |
| 35 | Then two. |  |  |
| 36 | At the counter, Mr Costa looked at the cans. |  |  |
| 37 | He looked at Maya. |  |  |
| 38 | "The grey cat," Maya said. |  |  |
| 39 | "It waits at my door. |  |  |
| 40 | It's not my cat." |  | it's → o (-dir) |
| 41 | "Good, good," said Mr Costa. |  |  |
| 42 | He opened his small notebook. |  |  |
| 43 | He found her page and wrote slowly. |  | her → onun (kadın) |
| 44 | "Maya," he read. |  |  |
| 45 | "Milk, bread, cat." |  |  |
| 46 | "It's NOT my cat," Maya said again. |  | it's → o (-dir) |
| 47 | "Good, good," said Mr Costa. |  |  |
| 48 | At home, Maya put the food on an old plate. |  |  |
| 49 | She put the plate on the step, outside. |  | step → basamak |
| 50 | "Outside," she told the cat. |  | outside → dışarıda |
| 51 | "You live outside." |  |  |
| 52 | The cat ate everything. |  |  |
| 53 | Then it washed its face and sat next to the empty plate, like a small grey king. |  |  |
| 54 | In the evening, Maya asked Ben about the cat. |  |  |
| 55 | "That cat? |  |  |
| 56 | Nobody's cat," Ben said. |  |  |
| 57 | "It came two winters ago. |  |  |
| 58 | You know what? | Biliyor musun? |  |
| 59 | Everybody feeds it. |  |  |
| 60 | Mrs Rossi, Mr Costa, me. |  | me → ben |
| 61 | Everybody feeds it — but nobody gives it a name." |  |  |
| 62 | "Why not?" |  |  |
| 63 | "A name is a big thing," Ben said. |  |  |
| 64 | "A name means: you are mine." |  | mine → benimki |
| 65 | That night, Maya looked out of the window. |  |  |
| 66 | The cat sat on the wall, in its place. |  |  |
| 67 | "Good night, cat," she said. |  |  |
| 68 | Just cat. |  |  |
| 69 | For now. |  |  |
| 70 | For now. |  |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 1, doğru %100): What does Maya buy at the shop?
- ✓ Milk, bread, and cat food
- Only milk and bread for herself
- A plate and a bowl for the cat
- Oranges, tea and a notebook
- *Açıklama:* Mr Costa defterine "Maya. Milk, bread, cat" diye yaziyor; Maya raftan iki kutu kedi mamasi aliyor.

**S2** (çoktan seçmeli · müşteri cevabı 1, doğru %0): In the first scene, how many people feed the cat in one week?
- ✓ Three
- One
- Two
- Nobody
- *Açıklama:* Mrs Rossi, Ben ve Mr Costa besliyor: "Three people fed it that week."

**S3** (çoktan seçmeli · müşteri cevabı 1, doğru %100): Maya says two times: "It's not my cat." What do her actions say?
- ✓ She is starting to care about the cat
- She wants Mr Costa to take the cat away
- She is a little afraid of all cats
- She does not really like the cat
- *Açıklama:* Sozleriyle reddederken iki kutu mama alip tabagi kapiya koyuyor ve aksam "Good night, cat" diyor.

**S4** (tür 3 · henüz müşteri cevabı yok): "A ______ means: you are mine."
- ✓ name
- plate
- saucer
- notebook
- *Açıklama:* E10'da Maya bu cümleyi tekrar edecek — kediye isim verdiği gün.

# 833 · Bus Number 7 / 7 Numaralı Otobüs

| Alan | Değer |
|---|---|
| Slug | `new-in-town-s1e5-bus-number-7` |
| Seviye | A1 |
| Kategori | Daily Life |
| Dizi | New in Town / Kasabaya Yeni Geldi · 1. sezon 5. bölüm |
| Kelime / cümle | 487 / 79 |
| Kartta yazan süre | 4 dk |
| Yolculuk | new-in-town 5. durak |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Google Umbriel · kliplerde: Google Umbriel |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/new-in-town-s1e5-bus-number-7.jpg |
| Eklenme / yayın | 2026-07-27 / — |
| Müşteri okuru (tümü) | başlatan 1, bitiren 1, oran %100 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `cea8da6ce43a3f777d02bf43d75d4db6` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** There Are Two Number 7s
- **Açıklama (EN):** At twenty past eight, Ben stands outside Maya's door with a note explaining that there are two different number 7 buses. He doesn't knock — it's early, and she might still be asleep. He goes back inside with the note still in his hand — and at ten to the hour, Maya is on a bus, looking at cows.
- **Açıklama (TR):** Sekizi yirmi geçe Ben, iki tane 7 numara olduğunu anlatan bir notla Maya’nın kapısında durur. Kapıyı çalmaz, çünkü saat erken ve kız uyuyor olabilir. Notu elinde içeri döner — ve ona on kala Maya bir otobüste, ineklere bakıyordur.
- **Özet:** At twenty past eight Ben stands at Maya's door with a note about the two number 7s. He does not knock, because it is early and she may be asleep. He goes back inside with the note in his hand — and at ten to ten Maya is on a bus, looking at cows.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** Altı posta kutusunun beşinde isim yazıyor. Maya'nın elinde beyaz bir kart ve bir kalem var.
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

*The same morning, 8:20. The landing.*

Ben wrote the note at eight o'clock, on the back of his shopping list.

*Number 7 from OUR side goes out of town. Number 7 from the OTHER side goes to the centre. Ben, number six.*

He read it twice. Then he went out to the landing and stood in front of number five.

The flat was quiet. Maybe she was asleep. Maybe she was in the shower. He lifted his hand to knock. Then he did not knock. Eight in the morning is early for a new neighbour. And a man who talks a lot knows when he is too much.

He looked at the gap under her door. The note would go under it easily.

"She has a paper," he said to himself. "She has the times. She is a young woman, not a child."

He put the note in his pocket and went back inside, and the radio came on, quiet.

---

Maya stood at the bus stop with a paper in her hand. The bus stop was under the street lamp.

City office, 10 o'clock. New town, new papers. Her first time in the centre.

The bus came. Number 7. Maya got on and sat by the window.

The bus went past the shop. Past the school. Past houses and more houses. Then past fields.

Fields?

Maya looked at the paper. She looked out of the window. There were cows.

"Excuse me," she said to the woman next to her. "Is this the bus to the centre?"

"Oh no, dear," the woman said. "This 7 goes out. You want the 7 from the other side of the street."

Two number 7s. One street. Maya closed her eyes.

"It's fine," she said. It was 9:40, and she was late.

"It happens to everybody," the woman said. "Get off with me at the big tree. We cross the road together, and the other 7 comes at ten."

They crossed at the big tree, in the middle of nowhere. The woman had two heavy bags. Maya carried one. They stood under the tree and waited.

"New here?" the woman asked.

"Three weeks. Garden Street."

"Ah, Garden Street! Then you know Ben. Everybody knows Ben."

Maya smiled. "He talks a lot."

"He does," the woman laughed. "Good man. He talks for two, because his flat is quiet for one."

The other 7 came at ten. The woman rode with her all the way and showed her the door of the city office.

"There, dear. You are only twenty minutes late, dear. In this town, twenty minutes is on time."

The office was easy. The papers were easy. The way home was easy — one bus, right side of the street.

That evening, Maya told the cat everything.

"The town is big," she said. "But it is one street, and then another street. And streets have ends."

The cat agreed, this time.

## Metnin kayıtlı Türkçe çevirisi

*Aynı sabah, 08:20. Merdiven boşluğu.*

Ben notu sekizde yazdı; alışveriş listesinin arkasına.

*BİZİM taraftaki 7 numara şehir dışına gider. KARŞI taraftaki 7 numara merkeze gider. Ben, altı numara.*

İki kez okudu. Sonra merdiven boşluğuna çıktı ve beş numaranın önünde durdu.

Daire sessizdi. Belki uyuyordu. Belki duştaydı. Elini kaldırdı, çalacaktı. Sonra çalmadı. Sabahın sekizi yeni bir komşu için erkendir. Ve çok konuşan bir adam, ne zaman fazla olduğunu bilir.

Kapısının altındaki boşluğa baktı. Not oradan kolayca geçerdi.

"Kağıdı var," dedi kendi kendine. "Saatler elinde. Genç bir kadın, çocuk değil."

Notu cebine koydu ve içeri döndü; radyo kısık sesle açıldı.

---

Maya elinde bir kağıtla otobüs durağında duruyordu. Durak sokak lambasının altındaydı.

Belediye, saat 10. Yeni şehir, yeni evraklar. Merkeze ilk gidişi.

Otobüs geldi. 7 numara. Maya bindi ve cam kenarına oturdu.

Otobüs dükkanı geçti. Okulu geçti. Evleri, daha çok evi geçti. Sonra tarlaları.

Tarlalar mı?

Maya kağıda baktı. Camdan dışarı baktı. İnekler vardı.

"Affedersiniz," dedi yanındaki kadına. "Bu otobüs merkeze mi gidiyor?"

"Yok canım," dedi kadın. "Bu 7 dışarı gider. Sizin istediğiniz, sokağın karşı tarafındaki 7."

İki tane 7 numara. Tek sokak. Maya gözlerini kapadı.

"Önemli değil," dedi. Saat 9:40'tı ve geç kalmıştı.

"Herkesin başına gelir," dedi kadın. "Büyük ağaçta benimle inin. Birlikte karşıya geçeriz, öbür 7 onda gelir."

Büyük ağaçta karşıya geçtiler; hiçliğin ortasında. Kadının iki ağır poşeti vardı. Maya birini taşıdı. Ağacın altında durup beklediler.

"Yeni misiniz?" diye sordu kadın.

"Üç hafta. Garden Street."

"Aa, Garden Street! O zaman Ben'i tanıyorsunuz. Herkes Ben'i tanır."

Maya gülümsedi. "Çok konuşuyor."

"Konuşur," diye güldü kadın. "İyi adamdır. İki kişilik konuşur, çünkü evi tek kişilik sessiz."

Öbür 7 onda geldi. Kadın onunla sonuna kadar gitti ve belediyenin kapısını gösterdi.

"İşte orası. Sadece yirmi dakika geç kaldınız, canım. Bu şehirde yirmi dakika, tam zamanında demektir."

Belediye kolaydı. Evraklar kolaydı. Eve dönüş kolaydı: tek otobüs, sokağın doğru tarafı.

O akşam Maya kediye her şeyi anlattı.

"Şehir büyük," dedi. "Ama bir sokak, sonra bir sokak daha. Ve sokakların sonu var."

Kedi bu kez aynı fikirdeydi.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | The same morning, 8:20. |  |  |
| 2 | The landing. |  | landing → sahanlık |
| 3 | Ben wrote the note at eight o'clock, on the back of his shopping list. |  | at → saat -de |
| 4 | Number 7 from OUR side goes out of town. |  |  |
| 5 | Number 7 from the OTHER side goes to the centre. |  |  |
| 6 | Ben, number six. |  |  |
| 7 | He read it twice. |  |  |
| 8 | Then he went out to the landing and stood in front of number five. |  | landing → sahanlık |
| 9 | The flat was quiet. |  | flat → daire |
| 10 | Maybe she was asleep. |  |  |
| 11 | Maybe she was in the shower. |  |  |
| 12 | He lifted his hand to knock. |  | knock → kapı çalmak |
| 13 | Then he did not knock. |  | knock → kapı çalmak |
| 14 | Eight in the morning is early for a new neighbour. |  |  |
| 15 | And a man who talks a lot knows when he is too much. |  | too → fazla |
| 16 | He looked at the gap under her door. |  | her → onun |
| 17 | The note would go under it easily. |  | would → -ecekti; go → gitmek; under → altında |
| 18 | "She has a paper," he said to himself. |  |  |
| 19 | "She has the times. |  | times → sefer saati |
| 20 | She is a young woman, not a child." |  |  |
| 21 | He put the note in his pocket and went back inside, and the radio came on, quiet. |  |  |
| 22 | Maya stood at the bus stop with a paper in her hand. |  | her → onun |
| 23 | The bus stop was under the street lamp. |  |  |
| 24 | City office, 10 o'clock. |  |  |
| 25 | New town, new papers. |  | papers → belge |
| 26 | Her first time in the centre. |  | her → onun; time → kez |
| 27 | The bus came. |  |  |
| 28 | Number 7. |  |  |
| 29 | Maya got on and sat by the window. |  | by → yanında |
| 30 | The bus went past the shop. |  | past → yanından |
| 31 | Past the school. |  | past → yanından |
| 32 | Past houses and more houses. |  | past → yanından |
| 33 | Then past fields. |  | past → yanından |
| 34 | Fields? |  |  |
| 35 | Maya looked at the paper. |  |  |
| 36 | She looked out of the window. |  |  |
| 37 | There were cows. |  | there → var |
| 38 | "Excuse me," she said to the woman next to her. |  | excuse → affedersiniz; me → affedersiniz |
| 39 | "Is this the bus to the centre?" |  |  |
| 40 | "Oh no, dear," the woman said. |  |  |
| 41 | "This 7 goes out. |  |  |
| 42 | You want the 7 from the other side of the street." |  |  |
| 43 | Two number 7s. |  | s → çoğul eki |
| 44 | One street. |  |  |
| 45 | Maya closed her eyes. |  | her → onun |
| 46 | "It's fine," she said. |  |  |
| 47 | It was 9:40, and she was late. |  |  |
| 48 | "It happens to everybody," the woman said. |  |  |
| 49 | "Get off with me at the big tree. |  |  |
| 50 | We cross the road together, and the other 7 comes at ten." |  | at → saat ...de |
| 51 | They crossed at the big tree, in the middle of nowhere. |  |  |
| 52 | The woman had two heavy bags. |  |  |
| 53 | Maya carried one. |  |  |
| 54 | They stood under the tree and waited. |  |  |
| 55 | "New here?" the woman asked. |  |  |
| 56 | "Three weeks. |  |  |
| 57 | Garden Street." |  | garden → Garden Street; street → Garden Street |
| 58 | "Ah, Garden Street! |  |  |
| 59 | Then you know Ben. |  | then → öyleyse |
| 60 | Everybody knows Ben." |  |  |
| 61 | Maya smiled. |  |  |
| 62 | "He talks a lot." |  |  |
| 63 | "He does," the woman laughed. |  |  |
| 64 | "Good man. |  |  |
| 65 | He talks for two, because his flat is quiet for one." |  | flat → daire |
| 66 | The other 7 came at ten. |  | at → saat ...de |
| 67 | The woman rode with her all the way and showed her the door of the city office. |  |  |
| 68 | "There, dear. |  |  |
| 69 | You are only twenty minutes late, dear. |  |  |
| 70 | In this town, twenty minutes is on time." |  |  |
| 71 | The office was easy. |  |  |
| 72 | The papers were easy. |  | papers → evrak |
| 73 | The way home was easy — one bus, right side of the street. |  | right → sağ |
| 74 | That evening, Maya told the cat everything. |  |  |
| 75 | "The town is big," she said. |  |  |
| 76 | "But it is one street, and then another street. |  |  |
| 77 | And streets have ends." |  |  |
| 78 | The cat agreed, this time. |  |  |
| 79 | The cat agreed, this time. |  |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 1, doğru %100): Why is Maya on the wrong bus?
- ✓ Two number 7s run here; she took the wrong one
- The bus driver made a mistake with the route
- She read the times on her own paper wrongly
- The bus was late so she took another one
- *Açıklama:* Yanindaki kadin acikliyor: "This 7 goes out. You want the 7 from the other side of the street" — ayni durakta iki tane 7 vardir.

**S2** (çoktan seçmeli · müşteri cevabı 1, doğru %0): In the first scene, why does Ben not push the note under her door?
- ✓ He decides he would be too much for her
- The gap under her own door is far too small
- He hears her talking on the telephone
- He loses the note out on the landing
- *Açıklama:* "a man who talks a lot knows when he is too much" — Ben kendi kendine "She is a young woman, not a child" der ve notu cebine koyar.

**S3** (çoktan seçmeli · müşteri cevabı 1, doğru %0): The woman says Ben "talks for two, because his flat is quiet for one." What does she mean?
- ✓ Ben lives alone, and talking fills the quiet
- Ben talks in his sleep almost every night
- Ben has a very loud radio in his kitchen
- Ben works at two different jobs in town
- *Açıklama:* Cumle Ben'in tek kisilik evine gonderme yapar: konusmasi bosluğu doldurma bicimidir, bir kusur degil.

**S4** (tür 3 · henüz müşteri cevabı yok): "In this town, twenty minutes is on ______."
- ✓ time
- foot
- hand
- board
- *Açıklama:* Kasabanın ölçüsü: geç kalmak burada başka bir şey demek.

# 834 · A Name on the Mailbox / Posta Kutusundaki İsim

| Alan | Değer |
|---|---|
| Slug | `new-in-town-s1e6-a-name-on-the-mailbox` |
| Seviye | A1 |
| Kategori | Daily Life |
| Dizi | New in Town / Kasabaya Yeni Geldi · 1. sezon 6. bölüm |
| Kelime / cümle | 410 / 68 |
| Kartta yazan süre | 4 dk |
| Yolculuk | new-in-town 6. durak |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Google Umbriel · kliplerde: Google Umbriel |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/new-in-town-s1e6-a-name-on-the-mailbox.jpg?v=20260904 |
| Eklenme / yayın | 2026-07-27 / — |
| Müşteri okuru (tümü) | başlatan 1, bitiren 1, oran %100 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `1529c94fbd1192cc02bfd48d6cafda88` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** She Writes Her Own Name
- **Açıklama (EN):** Years ago, someone packed a box in a cellar and wrote a single word on its side in tall, narrow letters. Today, Maya writes her own name on a small white card and slides it into the empty window of mailbox number five. Then she looks over at the old box in the corner — and notices the two handwritings don't match.
- **Açıklama (TR):** Yıllar önce bir bodrumda biri bir kutu paketledi ve yanına ince uzun harflerle tek bir kelime yazdı. Bugün Maya küçük beyaz bir karta kendi adını yazıp beş numaralı posta kutusunun boş penceresine iter. Sonra köşedeki eski kutuya bakar ve iki el yazısının aynı olmadığını görür.
- **Özet:** Years ago, in a cellar, somebody packed a box and wrote one word on the side in tall thin letters. Today Maya writes her own name on a small white card and pushes it into the empty window of mailbox number five. Then she looks at the old box in the corner and sees that the two hands are not the same.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** Yağmur başlıyor. Maya evden uzakta ve montsuz. Sonra büyük siyah bir şemsiye geliyor.
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

*Years before. A cellar.*

The box was full: a blanket, three books, a brown radio, one photograph.

The hands that packed it were slow. They put the photograph on the top, face up. Then they took it out again. They put it under the books, face down.

Then the tape. Old tape, from the shelf. The new tape was in the kitchen, and the kitchen was full of people that day.

Then the pen.

The hand wrote one word on the side of the box, in tall thin letters: HOME.

It was not a label. There were no other words on it — no *kitchen*, no *books*, no *winter*. Just the one.

The box went under the stairs, and the light went off, and for a long time nobody moved it.

---

There were six mailboxes in the hall.

ROSSI. BEN COLE. ADAMS. WEBER. KAYA. And one empty window: number five.

Maya stood in front of it with a small white card and a pen.

It was only a name on a card. But her hand waited.

A name on a mailbox means: I live here. Letters can come here. I am not a guest.

Maya wrote slowly: MAYA. Her letters were small and round. She pushed the card into the little window. It fit perfectly.

The front door opened. Ben came in with his shopping bag.

"Oh!" he said. He came close and read the card like a newspaper. "MAYA. Number five. You know what? Now you exist."

"Ben, I lived here before the card."

"Not for the postman," Ben said. "Thirty years I carried letters. No name, no person. A name on the box, and the whole world can find you." He smiled and went up the stairs. "Welcome again, number five!"

Maya looked at the card. Six boxes, six names. Hers was the newest and the whitest.

Upstairs, in the flat, she made tea. The evening sun came in. And then she saw it.

Box number twelve, in the corner, behind the door. The word on its side: HOME.

Maya went closer with her cup.

The letters of HOME were tall and thin. Her letters were small and round. It was not her writing.

She knew whose writing it was. She did not say the name, not even quietly.

She touched the old tape with one finger.

"Not yet," she said.

The box waited. It was good at waiting. It had waited for years.

## Metnin kayıtlı Türkçe çevirisi

*Yıllar önce. Bir bodrum.*

Koli doluydu: bir battaniye, üç kitap, kahverengi bir radyo, bir fotoğraf.

Koliyi paketleyen eller yavaştı. Fotoğrafı en üste, yüzü yukarı bakacak şekilde koydular. Sonra yeniden çıkardılar. Kitapların altına, yüzü aşağı bakacak şekilde koydular.

Sonra bant. Eski bant, raftan. Yeni bant mutfaktaydı ve o gün mutfak insan doluydu.

Sonra kalem.

El, kolinin yanına uzun ince harflerle tek bir kelime yazdı: HOME — EV.

Bu bir etiket değildi. Üstünde başka kelime yoktu: *mutfak* yok, *kitaplar* yok, *kışlık* yok. Yalnızca o.

Koli merdivenlerin altına gitti, ışık söndü ve uzun süre kimse onu yerinden oynatmadı.

---

Girişte altı posta kutusu vardı.

ROSSI. BEN COLE. ADAMS. WEBER. KAYA. Ve bir boş pencere: beş numara.

Maya, elinde küçük beyaz bir kart ve kalemle önünde duruyordu.

Sadece bir karta yazılmış bir isimdi. Ama eli bekledi.

Posta kutusundaki isim şu demek: Ben burada yaşıyorum. Mektuplar buraya gelebilir. Ben misafir değilim.

Maya yavaşça yazdı: MAYA. Harfleri küçük ve yuvarlaktı. Kartı küçük pencereye itti. Tam oturdu.

Dış kapı açıldı. Ben, alışveriş poşetiyle girdi.

"Oo!" dedi. Yaklaştı ve kartı gazete okur gibi okudu. "MAYA. Beş numara. Biliyor musun? Artık varsın."

"Ben, ben karttan önce de burada yaşıyordum."

"Postacı için değil," dedi Ben. "Otuz yıl mektup taşıdım. İsim yok, insan yok. Kutuda bir isim olsun, bütün dünya seni bulur." Gülümsedi ve merdivenleri çıktı. "Yeniden hoş geldin, beş numara!"

Maya karta baktı. Altı kutu, altı isim. Onunki en yenisi ve en beyazıydı.

Yukarıda, dairede, çay yaptı. Akşam güneşi içeri girdi. Ve sonra onu gördü.

On iki numaralı koli, köşede, kapının arkasında. Yanındaki kelime: HOME — EV.

Maya fincanıyla yaklaştı.

HOME'un harfleri uzun ve inceydi. Onun harfleri küçük ve yuvarlaktı. Bu onun yazısı değildi.

Kimin yazısı olduğunu biliyordu. İsmi söylemedi; sessizce bile.

Eski banda tek parmağıyla dokundu.

"Daha değil," dedi.

Koli bekledi. Beklemekte iyiydi. Yıllardır bekliyordu.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | Years before. |  |  |
| 2 | A cellar. |  |  |
| 3 | The box was full: a blanket, three books, a brown radio, one photograph. |  |  |
| 4 | The hands that packed it were slow. |  |  |
| 5 | They put the photograph on the top, face up. |  | top → üst |
| 6 | Then they took it out again. |  |  |
| 7 | They put it under the books, face down. |  |  |
| 8 | Then the tape. |  | tape → bant |
| 9 | Old tape, from the shelf. |  |  |
| 10 | The new tape was in the kitchen, and the kitchen was full of people that day. |  | tape → bant |
| 11 | Then the pen. |  |  |
| 12 | The hand wrote one word on the side of the box, in tall thin letters: HOME. |  | letters → harf |
| 13 | It was not a label. |  |  |
| 14 | There were no other words on it — no kitchen, no books, no winter. |  | no → hiç; no → hiç; no → hiç; no → hiç |
| 15 | Just the one. |  |  |
| 16 | The box went under the stairs, and the light went off, and for a long time nobody moved it. |  | off → sönmek; moved → yerinden oynatmak |
| 17 | There were six mailboxes in the hall. |  |  |
| 18 | ROSSI. |  | rossi → Rossi |
| 19 | BEN COLE. |  | ben → Ben; cole → Cole |
| 20 | ADAMS. |  | adams → Adams |
| 21 | WEBER. |  | weber → Weber |
| 22 | KAYA. |  | kaya → Kaya |
| 23 | And one empty window: number five. |  |  |
| 24 | Maya stood in front of it with a small white card and a pen. |  |  |
| 25 | It was only a name on a card. |  |  |
| 26 | But her hand waited. |  | her → onun |
| 27 | A name on a mailbox means: I live here. |  |  |
| 28 | Letters can come here. |  |  |
| 29 | I am not a guest. |  |  |
| 30 | Maya wrote slowly: MAYA. |  | maya → Maya |
| 31 | Her letters were small and round. |  | her → onun; letters → harf |
| 32 | She pushed the card into the little window. |  |  |
| 33 | It fit perfectly. |  |  |
| 34 | The front door opened. |  |  |
| 35 | Ben came in with his shopping bag. |  |  |
| 36 | "Oh!" he said. |  |  |
| 37 | He came close and read the card like a newspaper. |  | close → yakın |
| 38 | "MAYA. |  | maya → Maya |
| 39 | Number five. |  |  |
| 40 | You know what? | Biliyor musun? |  |
| 41 | Now you exist." |  |  |
| 42 | "Ben, I lived here before the card." |  |  |
| 43 | "Not for the postman," Ben said. |  |  |
| 44 | "Thirty years I carried letters. |  |  |
| 45 | No name, no person. |  | no → hiç; no → hiç |
| 46 | A name on the box, and the whole world can find you." |  |  |
| 47 | He smiled and went up the stairs. |  |  |
| 48 | "Welcome again, number five!" |  | welcome → hoş geldin |
| 49 | Maya looked at the card. |  |  |
| 50 | Six boxes, six names. |  |  |
| 51 | Hers was the newest and the whitest. |  |  |
| 52 | Upstairs, in the flat, she made tea. |  | flat → daire |
| 53 | The evening sun came in. |  |  |
| 54 | And then she saw it. |  |  |
| 55 | Box number twelve, in the corner, behind the door. |  |  |
| 56 | The word on its side: HOME. |  |  |
| 57 | Maya went closer with her cup. |  | closer → daha yakın; her → onun |
| 58 | The letters of HOME were tall and thin. |  |  |
| 59 | Her letters were small and round. |  | her → onun; letters → harf |
| 60 | It was not her writing. |  | her → onun |
| 61 | She knew whose writing it was. |  |  |
| 62 | She did not say the name, not even quietly. |  |  |
| 63 | She touched the old tape with one finger. |  | tape → bant |
| 64 | "Not yet," she said. |  | yet → henüz |
| 65 | The box waited. |  |  |
| 66 | It was good at waiting. |  |  |
| 67 | It had waited for years. |  |  |
| 68 | It had waited for years. |  |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 1, doğru %100): Why is the name card a big moment for Maya?
- She likes writing names
- ✓ It means: I live here, not a guest
- The local postman had asked for it
- Ben personally told her to do it
- *Açıklama:* Kart, 'burada yaşıyorum, misafir değilim' anlamına gelir; posta artık ona ulaşabilir.

**S2** (çoktan seçmeli · müşteri cevabı 1, doğru %0): In the first scene, what happens to the photograph?
- It stays on the top, face up
- ✓ It goes under the books, hidden
- It is simply left in the cellar
- It goes inside the old radio box
- *Açıklama:* Fotoğraf önce yüzü yukarı en üste konur, sonra tekrar çıkarılıp kitapların altına yüzü aşağı dönük saklanır.

**S3** (çoktan seçmeli · müşteri cevabı 1, doğru %0): Who wrote HOME on box number twelve?
- Maya, when she packed it
- ✓ Somebody else, not Maya
- Ben, her neighbour
- The man at the shop
- *Açıklama:* Metinde: "Her letters were small and round. It was not her writing."

**S4** (tür 3 · henüz müşteri cevabı yok): "I am not a ______."
- ✓ guest
- thief
- ghost
- stranger
- *Açıklama:* Vocabulary listesindeki kelime; cümle hikayeden.

# 835 · Rain and an Umbrella / İkinci Şemsiye

| Alan | Değer |
|---|---|
| Slug | `new-in-town-s1e7-rain-and-an-umbrella` |
| Seviye | A1 |
| Kategori | Daily Life |
| Dizi | New in Town / Kasabaya Yeni Geldi · 1. sezon 7. bölüm |
| Kelime / cümle | 434 / 71 |
| Kartta yazan süre | 4 dk |
| Yolculuk | new-in-town 7. durak |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Google Umbriel · kliplerde: Google Umbriel |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/new-in-town-s1e7-rain-and-an-umbrella.jpg |
| Eklenme / yayın | 2026-07-27 / — |
| Müşteri okuru (tümü) | başlatan 1, bitiren 1, oran %100 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `0bc548cb598485d702d103b911b38aa0` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** —
- **Açıklama (EN):** Nine years ago, Ben bought two umbrellas on the same day, from the same shop: one for himself, one for someone else. Ever since, a second umbrella has always been waiting behind his door. Today, the rain catches Maya at the bus stop without her coat.
- **Açıklama (TR):** Dokuz yıl önce Ben aynı gün, aynı dükkândan iki şemsiye aldı: biri kendine, biri bir başkasına. O günden beri kapısının arkasında hep ikinci bir şemsiye bekliyor. Bugün yağmur Maya’yı durakta paltosuz yakalar.
- **Özet:** Nine years ago Ben bought two black umbrellas in the same shop, on the same day: one for himself and one for somebody else. He has been carrying the second one ever since. Today the rain catches Maya at the bus stop with no coat — and tomorrow she stands at his door and sees one chair.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** Her sabah duvarın arkasından eski şarkılar gelirdi. Pazartesi sessiz. Salı da sessiz.
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

*Nine years ago. The same building.*

Ben bought two umbrellas on the same day, in the shop by the station.

"Two?" the girl at the till said.

"Two," Ben said. "One for me. One for somebody else."

"Your wife?"

"No," Ben said. "Just somebody else. There is always somebody with no umbrella."

He walked home in the rain under the first one, and he put the second one behind his door, and it stayed there.

Some years it came out. A boy from the school, once. Mrs Rossi's sister. A man at the bus stop who never brought it back. That was fine. That is the point.

But the second umbrella always came home again. Or a new second umbrella took its place. Ben did not think about this very much. He only knew that a man with one umbrella is poor.

---

The rain started fast and cold.

Maya stood at the bus stop with bread in her bag and no coat. The water ran down her neck.

"Number five!" a voice called.

Ben came down the street under a big black umbrella. He walked like the rain was nothing.

"Come, come. You know what? I smelled this rain at lunch. My knee is better than the radio weather man."

They walked home together, close under the big umbrella. Ben talked about rain, about the postman years — "letters must stay dry, people can get wet" — and about soup.

At her door, he put the umbrella in her hand.

"No," Maya said. "It's yours. You need—"

"I have two," Ben said. "A man with one umbrella is poor. Take it, take it. Umbrellas like walking."

The next day the sun came back. Maya stood in front of Ben's door with the umbrella and a small bag of biscuits from Mr Costa's shop.

She knocked.

The door opened a little. Behind Ben, Maya saw the flat for one second. Very clean. Very quiet. One chair by the radio. One cup on the table.

One chair.

"The umbrella," Maya said. "And... these. Now we are even."

Ben looked at the biscuits. Then he laughed — a big, warm laugh.

"Even? Neighbours are never even, Maya. That is the good part." He took one biscuit and gave back the bag. "The umbrella stays with you. Give it to the next wet person. That is how umbrellas work."

The door closed. Behind it, the radio played its old songs.

Maya stood in the hall with the umbrella, the biscuits, and something new and warm in her chest.

Never even, she thought. What a strange, nice rule.

## Metnin kayıtlı Türkçe çevirisi

*Dokuz yıl önce. Aynı bina.*

Ben iki şemsiyeyi aynı gün aldı; istasyonun yanındaki dükkandan.

"İki mi?" dedi kasadaki kız.

"İki," dedi Ben. "Biri bana. Biri bir başkasına."

"Eşinize mi?"

"Hayır," dedi Ben. "Sadece bir başkasına. Şemsiyesi olmayan biri her zaman vardır."

Birincisinin altında yağmurda eve yürüdü, ikincisini kapısının arkasına koydu ve şemsiye orada kaldı.

Bazı yıllar dışarı çıktı. Bir kez okuldan bir çocuk. Bayan Rossi'nin ablası. Otobüs durağında bir adam; onu hiç geri getirmedi. Sorun değildi. Mesele buydu.

Ama ikinci şemsiye her zaman yine eve döndü. Ya da yeni bir ikinci şemsiye yerini aldı. Ben bunu pek düşünmedi. Sadece şunu biliyordu: tek şemsiyeli adam fakirdir.

---

Yağmur hızlı ve soğuk başladı.

Maya, çantasında ekmekle, paltosuz, otobüs durağında duruyordu. Su boynundan aşağı aktı.

"Beş numara!" diye bir ses seslendi.

Ben, büyük siyah bir şemsiyenin altında sokaktan geliyordu. Yağmur hiçbir şeymiş gibi yürüyordu.

"Gel, gel. Biliyor musun? Bu yağmuru öğlen kokladım. Benim dizim, radyodaki hava durumu adamından iyidir."

Büyük şemsiyenin altında, yan yana eve yürüdüler. Ben yağmuru anlattı, postacılık yıllarını anlattı — "mektuplar kuru kalmalı, insanlar ıslanabilir" — ve çorbayı anlattı.

Kapısında şemsiyeyi Maya'nın eline verdi.

"Hayır," dedi Maya. "Sizin. Size lazım—"

"Bende iki tane var," dedi Ben. "Tek şemsiyeli adam fakirdir. Al, al. Şemsiyeler yürümeyi sever."

Ertesi gün güneş geri geldi. Maya, elinde şemsiye ve Mr Costa'nın dükkanından küçük bir paket bisküviyle Ben'in kapısının önünde durdu.

Kapıyı çaldı.

Kapı biraz açıldı. Ben'in arkasında, Maya daireyi bir saniye gördü. Çok temiz. Çok sessiz. Radyonun yanında bir sandalye. Masada bir fincan.

Bir sandalye.

"Şemsiye," dedi Maya. "Ve... bunlar. Artık ödeştik."

Ben bisküvilere baktı. Sonra güldü — büyük, sıcak bir gülüş.

"Ödeşmek mi? Komşular asla ödeşmez, Maya. İşin güzel yanı bu." Bir bisküvi aldı ve paketi geri verdi. "Şemsiye sende kalıyor. Bir sonraki ıslak insana ver. Şemsiyeler böyle çalışır."

Kapı kapandı. Arkasında radyo eski şarkılarını çaldı.

Maya koridorda kaldı: şemsiyeyle, bisküvilerle ve göğsünde yeni, sıcak bir şeyle.

Asla ödeşmemek, diye düşündü. Ne garip, ne güzel bir kural.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | Nine years ago. |  |  |
| 2 | The same building. |  |  |
| 3 | Ben bought two umbrellas on the same day, in the shop by the station. |  | on → ...de; by → yanında |
| 4 | "Two?" the girl at the till said. |  |  |
| 5 | "Two," Ben said. |  |  |
| 6 | "One for me. |  |  |
| 7 | One for somebody else." |  |  |
| 8 | "Your wife?" |  |  |
| 9 | "No," Ben said. |  |  |
| 10 | "Just somebody else. |  | just → sadece |
| 11 | There is always somebody with no umbrella." |  | no → hiç |
| 12 | He walked home in the rain under the first one, and he put the second one behind his door, and it stayed there. |  |  |
| 13 | Some years it came out. |  |  |
| 14 | A boy from the school, once. |  |  |
| 15 | Mrs Rossi's sister. |  |  |
| 16 | A man at the bus stop who never brought it back. |  |  |
| 17 | That was fine. |  |  |
| 18 | That is the point. |  | point → asıl mesele |
| 19 | But the second umbrella always came home again. |  |  |
| 20 | Or a new second umbrella took its place. |  |  |
| 21 | Ben did not think about this very much. |  |  |
| 22 | He only knew that a man with one umbrella is poor. |  |  |
| 23 | The rain started fast and cold. |  |  |
| 24 | Maya stood at the bus stop with bread in her bag and no coat. |  | her → onun; no → hiç |
| 25 | The water ran down her neck. |  | ran → aşağı akmak; down → aşağı akmak; her → onun |
| 26 | "Number five!" a voice called. |  | called → seslenmek |
| 27 | Ben came down the street under a big black umbrella. |  |  |
| 28 | He walked like the rain was nothing. |  |  |
| 29 | "Come, come. |  |  |
| 30 | You know what? | Biliyor musun? |  |
| 31 | I smelled this rain at lunch. |  | smelled → kokusunu almak |
| 32 | My knee is better than the radio weather man." |  |  |
| 33 | They walked home together, close under the big umbrella. |  | close → yakın |
| 34 | Ben talked about rain, about the postman years — "letters must stay dry, people can get wet" — and about soup. |  | get → olmak |
| 35 | At her door, he put the umbrella in her hand. |  | her → onun; her → onun |
| 36 | "No," Maya said. | "Hayır," dedi Maya. |  |
| 37 | "It's yours. |  |  |
| 38 | You need—" |  |  |
| 39 | "I have two," Ben said. |  |  |
| 40 | "A man with one umbrella is poor. |  |  |
| 41 | Take it, take it. |  |  |
| 42 | Umbrellas like walking." |  | like → sevmek |
| 43 | The next day the sun came back. |  |  |
| 44 | Maya stood in front of Ben's door with the umbrella and a small bag of biscuits from Mr Costa's shop. |  |  |
| 45 | She knocked. |  | knocked → kapıyı çalmak |
| 46 | The door opened a little. |  |  |
| 47 | Behind Ben, Maya saw the flat for one second. |  | flat → daire |
| 48 | Very clean. |  |  |
| 49 | Very quiet. |  |  |
| 50 | One chair by the radio. |  | by → yanında |
| 51 | One cup on the table. |  |  |
| 52 | One chair. |  |  |
| 53 | "The umbrella," Maya said. |  |  |
| 54 | "And... |  |  |
| 55 | these. |  |  |
| 56 | Now we are even." |  | even → başa baş |
| 57 | Ben looked at the biscuits. |  |  |
| 58 | Then he laughed — a big, warm laugh. |  | warm → sıcak |
| 59 | "Even? |  |  |
| 60 | Neighbours are never even, Maya. |  | even → başa baş |
| 61 | That is the good part." |  |  |
| 62 | He took one biscuit and gave back the bag. |  |  |
| 63 | "The umbrella stays with you. |  |  |
| 64 | Give it to the next wet person. |  |  |
| 65 | That is how umbrellas work." |  | work → çalışmak |
| 66 | The door closed. |  | closed → kapanmak |
| 67 | Behind it, the radio played its old songs. |  | played → çalmak |
| 68 | Maya stood in the hall with the umbrella, the biscuits, and something new and warm in her chest. |  | hall → hol; warm → sıcak; her → onun |
| 69 | Never even, she thought. |  |  |
| 70 | What a strange, nice rule. |  |  |
| 71 | What a strange, nice rule. |  |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 1, doğru %0): What does Ben say about the umbrella?
- ✓ Keep it and give it to the next wet person
- It is broken and must be repaired soon
- Bring it back to him tomorrow morning
- It was a present from an old friend
- *Açıklama:* Ben şemsiyeyi geri almaz: "The umbrella stays with you. Give it to the next wet person."

**S2** (çoktan seçmeli · müşteri cevabı 1, doğru %100): In the first scene, why does Ben buy two umbrellas?
- ✓ There is always somebody with no umbrella
- One of them is for his wife, who is at home
- They were cheap at the shop by the station
- He often loses his umbrellas in the rain
- *Açıklama:* Ben ikinci şemsiyeyi başkası için alır: "There is always somebody with no umbrella."

**S3** (çoktan seçmeli · müşteri cevabı 1, doğru %100): Maya sees one chair and one cup. What does this tell us?
- ✓ Ben lives alone in a quiet flat
- Ben is too poor to buy new chairs
- Ben does not like furniture much
- Ben is moving to a smaller house
- *Açıklama:* Tek sandalye ve tek fincan Ben'in yalnız yaşadığını gösterir: "One chair by the radio. One cup on the table."

**S4** (tür 3 · henüz müşteri cevabı yok): "Letters must stay ______, people can get wet."
- ✓ dry
- clean
- warm
- cold
- *Açıklama:* Vocabulary listesindeki kelime; cümle hikayeden.

# 836 · The Neighbour's Radio / Komşunun Radyosu

| Alan | Değer |
|---|---|
| Slug | `new-in-town-s1e8-the-neighbours-radio` |
| Seviye | A1 |
| Kategori | Daily Life |
| Dizi | New in Town / Kasabaya Yeni Geldi · 1. sezon 8. bölüm |
| Kelime / cümle | 444 / 74 |
| Kartta yazan süre | 4 dk |
| Yolculuk | new-in-town 8. durak |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Google Umbriel · kliplerde: Google Umbriel |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/new-in-town-s1e8-the-neighbours-radio.jpg |
| Eklenme / yayın | 2026-07-27 / — |
| Müşteri okuru (tümü) | başlatan 1, bitiren 1, oran %100 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `64128501a31bfba15023211b26906937` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** The Morning Songs Stop
- **Açıklama (EN):** On Monday morning, Ben gets up but doesn't turn on the radio — his arms are heavy, and the kitchen feels too far away. He goes back to bed and says, 'Tomorrow will be better.' Two mornings later, Maya stands at his door with bread and a lemon in her hand, her heart pounding.
- **Açıklama (TR):** Pazartesi sabahı Ben kalkar ama radyoyu açmaz: kolları ağır, mutfak çok uzak. Yatağa döner ve “Yarın daha iyi olur” der. İki sabah sonra Maya elinde ekmek ve limonla, kalbi küt küt atarak onun kapısında durur.
- **Özet:** On Monday at a quarter past six Ben gets up, and does not put the radio on, because his arms are heavy and the kitchen is far. He goes back to bed and says: tomorrow will be better. Two mornings later Maya is standing at his door with bread, lemons and a loud heart.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** Altı hafta önce pazar yeri yalnızca gürültüydü. Bugün o gürültünün isimleri var.
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

*Monday, 6:15. Number six.*

Ben got up at a quarter past six, because he always did.

He stood by the bed for a moment. His head was hot and his arms were heavy. The kitchen was six steps away and it looked further.

He did not put the radio on. His hand was on the button, and then it was not.

"Tomorrow," he said. "Tomorrow it will be better."

He drank some water from the tap. He never did that. Then he went back to bed with his socks on, and he never did that either.

At eight o'clock he heard steps in flat number five. Her kettle. Her door.

Ben lay in the quiet and listened to his neighbour making tea. He did not knock on her wall. A man does not knock on a wall for a cold.

---

On Monday morning, the wall was quiet.

No radio. No old songs. Maya drank her tea and listened. Nothing.

Maybe he sleeps late, she thought.

On Tuesday morning the wall was still quiet. The quiet was loud now. It filled the whole kitchen.

Maya thought about it at work. She thought about it on the bus. One chair. One cup. A man who talks for two.

In the evening she bought bread and lemons at Mr Costa's.

"For Ben," she said. "His radio is quiet."

Mr Costa stopped. He put one orange in the bag, free.

"Good, good," he said. But his eyes said: go quickly.

Maya stood in front of Ben's door. Her heart was loud. She knocked.

Steps. Slow steps. The door opened.

Ben stood there in a thick sweater, with a red nose and tired eyes.

"Number five," he said. His voice was small; half of his voice was gone. "A cold. It's nothing."

"It's not nothing," Maya said. "You sound like a quiet radio."

Ben laughed, and the laugh became a cough.

Maya came in. She made tea with lemon. She put the bread and the orange on the table. She turned the radio on, and the old songs came back, quiet and warm.

Ben sat in his one chair and drank his tea. For the first time, he was the quiet one.

"You know what?" he said finally. "The flat is very quiet without the radio."

"I know," Maya said. "I hear your songs through the wall. Every morning."

Ben looked at her. "They don't wake you?"

"They tell me you are there," Maya said. "It's a good wall."

Ben was quiet for a moment. His eyes were shiny; maybe from the cold.

The next morning, the songs came through the wall again.

A little louder than before.

## Metnin kayıtlı Türkçe çevirisi

*Pazartesi, 06:15. Altı numara.*

Ben altıyı çeyrek geçe kalktı, çünkü hep kalkardı.

Bir an yatağın yanında durdu. Başı sıcaktı ve kolları ağırdı. Mutfak altı adım ötedeydi ve daha uzak görünüyordu.

Radyoyu açmadı. Eli düğmenin üstündeydi, sonra değildi.

"Yarın," dedi. "Yarın daha iyi olur."

Musluktan biraz su içti. Bunu hiç yapmazdı. Sonra çoraplarıyla yatağa döndü; onu da hiç yapmazdı.

Sekizde beş numaralı dairede ayak sesleri duydu. Onun çaydanlığı. Onun kapısı.

Ben sessizlikte yattı ve komşusunun çay yapmasını dinledi. Duvara vurmadı. Bir adam soğuk algınlığı için duvara vurmaz.

---

Pazartesi sabahı duvar sessizdi.

Radyo yok. Eski şarkılar yok. Maya çayını içti ve dinledi. Hiçbir şey.

Belki geç uyuyordur, diye düşündü.

Salı sabahı duvar hâlâ sessizdi. Sessizlik artık yüksek sesliydi. Bütün mutfağı dolduruyordu.

Maya işte onu düşündü. Otobüste onu düşündü. Bir sandalye. Bir fincan. İki kişilik konuşan bir adam.

Akşam Mr Costa'dan ekmek ve limon aldı.

"Ben için," dedi. "Radyosu sessiz."

Mr Costa durdu. Poşete bir portakal koydu, ücretsiz.

"İyi, iyi," dedi. Ama gözleri şöyle dedi: çabuk git.

Maya, Ben'in kapısının önünde durdu. Kalbi yüksek sesle atıyordu. Kapıyı çaldı.

Ayak sesleri. Yavaş ayak sesleri. Kapı açıldı.

Ben kalın bir kazakla, kırmızı burnu ve yorgun gözleriyle duruyordu.

"Beş numara," dedi. Sesi küçüktü; sesinin yarısı gitmişti. "Soğuk algınlığı. Bir şey değil."

"Bir şey değil değil," dedi Maya. "Kısık radyo gibisiniz."

Ben güldü ve gülüş öksürüğe döndü.

Maya içeri girdi. Limonlu çay yaptı. Ekmeği ve portakalı masaya koydu. Radyoyu açtı ve eski şarkılar geri geldi, kısık ve sıcak.

Ben tek sandalyesine oturdu ve çayını içti. İlk kez, sessiz olan oydu.

"Biliyor musun?" dedi sonunda. "Radyo olmayınca ev çok sessiz."

"Biliyorum," dedi Maya. "Şarkılarınızı duvardan duyuyorum. Her sabah."

Ben ona baktı. "Uyandırmıyorlar mı?"

"Bana orada olduğunuzu söylüyorlar," dedi Maya. "İyi bir duvar."

Ben bir an sessiz kaldı. Gözleri parlıyordu; belki soğuk algınlığından.

Ertesi sabah şarkılar yine duvardan geldi.

Öncekinden biraz daha yüksek sesle.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | Monday, 6:15. |  |  |
| 2 | Number six. |  |  |
| 3 | Ben got up at a quarter past six, because he always did. | Ben, her zamanki gibi saat altı çeyrek geçe kalktı. | at → -de (saat) |
| 4 | He stood by the bed for a moment. |  | by → yanında |
| 5 | His head was hot and his arms were heavy. |  |  |
| 6 | The kitchen was six steps away and it looked further. |  | looked → görünmek |
| 7 | He did not put the radio on. |  |  |
| 8 | His hand was on the button, and then it was not. |  |  |
| 9 | "Tomorrow," he said. |  |  |
| 10 | "Tomorrow it will be better." |  |  |
| 11 | He drank some water from the tap. |  | some → biraz |
| 12 | He never did that. |  |  |
| 13 | Then he went back to bed with his socks on, and he never did that either. |  |  |
| 14 | At eight o'clock he heard steps in flat number five. |  | steps → adım; in → içinde; flat → daire |
| 15 | Her kettle. |  | her → (kadın) onun |
| 16 | Her door. |  | her → (kadın) onun |
| 17 | Ben lay in the quiet and listened to his neighbour making tea. |  | lay → uzanmak; quiet → sessizlik |
| 18 | He did not knock on her wall. |  | her → (kadın) onun |
| 19 | A man does not knock on a wall for a cold. |  | cold → nezle |
| 20 | On Monday morning, the wall was quiet. |  |  |
| 21 | No radio. |  | no → hiç |
| 22 | No old songs. |  | no → hiç |
| 23 | Maya drank her tea and listened. |  | her → (kadın) onun |
| 24 | Nothing. | Hiçbir şey. |  |
| 25 | Maybe he sleeps late, she thought. |  |  |
| 26 | On Tuesday morning the wall was still quiet. |  |  |
| 27 | The quiet was loud now. |  | quiet → sessizlik |
| 28 | It filled the whole kitchen. |  |  |
| 29 | Maya thought about it at work. |  |  |
| 30 | She thought about it on the bus. |  |  |
| 31 | One chair. |  |  |
| 32 | One cup. |  |  |
| 33 | A man who talks for two. |  |  |
| 34 | In the evening she bought bread and lemons at Mr Costa's. |  |  |
| 35 | "For Ben," she said. |  |  |
| 36 | "His radio is quiet." |  |  |
| 37 | Mr Costa stopped. |  |  |
| 38 | He put one orange in the bag, free. |  |  |
| 39 | "Good, good," he said. |  |  |
| 40 | But his eyes said: go quickly. |  |  |
| 41 | Maya stood in front of Ben's door. |  |  |
| 42 | Her heart was loud. |  | her → (kadın) onun |
| 43 | She knocked. |  | knocked → kapıyı çalmak |
| 44 | Steps. |  |  |
| 45 | Slow steps. |  |  |
| 46 | The door opened. |  | opened → açılmak |
| 47 | Ben stood there in a thick sweater, with a red nose and tired eyes. |  |  |
| 48 | "Number five," he said. |  |  |
| 49 | His voice was small; half of his voice was gone. |  |  |
| 50 | "A cold. |  | cold → nezle |
| 51 | It's nothing." |  |  |
| 52 | "It's not nothing," Maya said. |  |  |
| 53 | "You sound like a quiet radio." |  | sound → kulağa gelmek |
| 54 | Ben laughed, and the laugh became a cough. |  |  |
| 55 | Maya came in. |  |  |
| 56 | She made tea with lemon. |  |  |
| 57 | She put the bread and the orange on the table. |  |  |
| 58 | She turned the radio on, and the old songs came back, quiet and warm. |  |  |
| 59 | Ben sat in his one chair and drank his tea. |  |  |
| 60 | For the first time, he was the quiet one. |  |  |
| 61 | "You know what?" he said finally. |  |  |
| 62 | "The flat is very quiet without the radio." |  |  |
| 63 | "I know," Maya said. |  |  |
| 64 | "I hear your songs through the wall. |  |  |
| 65 | Every morning." |  |  |
| 66 | Ben looked at her. |  |  |
| 67 | "They don't wake you?" |  | wake → uyandırmak |
| 68 | "They tell me you are there," Maya said. |  |  |
| 69 | "It's a good wall." |  | it's → o |
| 70 | Ben was quiet for a moment. |  |  |
| 71 | His eyes were shiny; maybe from the cold. |  |  |
| 72 | The next morning, the songs came through the wall again. |  |  |
| 73 | A little louder than before. |  |  |
| 74 | A little louder than before. |  |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 1, doğru %100): How does Maya know something is wrong?
- ✓ The radio behind the wall is quiet for days
- Ben calls her on the telephone one evening
- She sees Ben waiting down at the bus stop
- Mr Costa tells her about it in his shop
- *Açıklama:* Pazartesi duvar sessizdir, sali yine sessizdir: "The quiet was loud now. It filled the whole kitchen."

**S2** (çoktan seçmeli · müşteri cevabı 1, doğru %0): In the first scene, why does Ben not knock on the wall?
- ✓ A man does not knock on a wall for a cold
- He does not want to wake Maya up so early
- He cannot reach the wall from his own bed
- He does not know that she is at home
- *Açıklama:* Anlatici gerekcesini tek cumlede verir: "A man does not knock on a wall for a cold."

**S3** (çoktan seçmeli · müşteri cevabı 1, doğru %0): Maya says: "They tell me you are there. It's a good wall." Why is this a big sentence?
- ✓ She is telling Ben that he is not alone
- She wants a much thicker wall between them
- She wants a radio of her very own as well
- She does not like his old songs at all
- *Açıklama:* Sarkilarin rahatsiz edip etmedigi sorulunca Maya sikayet degil bir sey soyler: duvarin arkasindaki hayatin varligini duymak ona iyi gelmektedir.

**S4** (tür 3 · henüz müşteri cevabı yok): He put one orange in the bag, ______.
- ✓ free
- cold
- warm
- last
- *Açıklama:* Mr Costa'nın kelimesiz sıcaklığı.

# 837 · Saturday Market / Cumartesi Pazarı

| Alan | Değer |
|---|---|
| Slug | `new-in-town-s1e9-saturday-market` |
| Seviye | A1 |
| Kategori | Daily Life |
| Dizi | New in Town / Kasabaya Yeni Geldi · 1. sezon 9. bölüm |
| Kelime / cümle | 384 / 51 |
| Kartta yazan süre | 4 dk |
| Yolculuk | new-in-town 9. durak |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Google Umbriel · kliplerde: Google Umbriel |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/new-in-town-s1e9-saturday-market.jpg |
| Eklenme / yayın | 2026-07-27 / — |
| Müşteri okuru (tümü) | başlatan 1, bitiren 1, oran %100 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `107aa569d3f8ef7f6ce75c0b625bc7ca` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** This Time She Has a List
- **Açıklama (EN):** Six weeks ago, Maya walked as far as the edge of the Saturday market, stood there for four minutes, and went home with an empty bag. Today she has a list in her hand — and the faces in the crowd finally have names.
- **Açıklama (TR):** Altı hafta önce Maya cumartesi pazarının kıyısına kadar yürüdü, dört dakika durdu ve boş çantayla eve döndü. Bugün elinde bir liste var ve kalabalıktaki yüzlerin artık adları var.
- **Özet:** Six weeks ago Maya walked to the edge of the Saturday market, stood there for four minutes, and went home with an empty bag. Today she has a list, and the noise has names — and she buys two pots of small yellow flowers that are not on any list.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** Bu gece kapalı iki şey açılıyor: bir kapı ve üstünde tek kelime yazan eski bir kutu.
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

*Six weeks ago. Her first Saturday.*

Maya came to the square at ten and stopped at the edge of the market.

It was very full. Bags, voices, a man shouting about fish. Two women stood in front of the bread and talked for a long time. Nobody was in a hurry. Everybody knew somebody.

She had no list. She had a bag and eleven pounds.

Maya stood there for four minutes. Then she walked back up the hill with her empty bag. She bought bread at Mr Costa's shop instead. In that shop there was one man, one counter and no crowd.

At home she said to herself: next Saturday.

She said it again the Saturday after that.

---

The Saturday market filled the square.

Bread, fish, apples, cheese, flowers. People everywhere, bags everywhere, voices everywhere.

Today Maya had a list and a bag.

"Number five!" Ben stood at the cheese stand. "This is Maya, from Garden Street," he told the cheese man, the fish woman, and two old ladies. "Number five!"

"Hello, Maya," said the cheese man, like they were old friends.

Mrs Rossi waved from the flower stand with a big cup of tea; the market had tea for her too, everywhere.

At the fruit stand, Maya found oranges. The orange man said: "You are the one from Mr Costa's street! He says: milk, bread, cat."

Maya laughed. "The cat is not my cat."

"Of course," the orange man said, and gave her one extra orange.

The grey cat sat under the fish stand, working.

Maya bought everything on her list. Then she stopped at the flower stand. Small yellow flowers, in little pots. They were not on the list.

For the window, she thought. A flat with flowers in the window is not a guest's flat.

She bought two pots.

On the way home, the cat came out from under the fish stand. It did not walk behind Maya today.

It walked next to her.

Bag, flowers, cat — down Garden Street, past the bus stop, home.

The market noise was far behind them now. It was a good noise, Maya thought. It was noise with names.

At the door of number five, the cat sat down and looked up.

"Not yet," Maya said. But she said it slowly this time.

## Metnin kayıtlı Türkçe çevirisi

*Altı hafta önce. İlk cumartesisi.*

Maya meydana onda geldi ve pazarın kenarında durdu.

Çok kalabalıktı. Poşetler, sesler, balık için bağıran bir adam. İki kadın ekmeğin önünde durup uzun uzun konuştu. Kimsenin acelesi yoktu. Herkes birini tanıyordu.

Listesi yoktu. Bir çantası ve on bir sterlini vardı.

Maya orada dört dakika durdu. Sonra boş çantasıyla tepeye geri yürüdü. Ekmeği Mr Costa'nın dükkanından aldı. O dükkanda bir adam, bir tezgah vardı ve kalabalık yoktu.

Evde kendine dedi: gelecek cumartesi.

Ondan sonraki cumartesi de aynısını dedi.

---

Cumartesi pazarı meydanı doldurdu.

Ekmek, balık, elma, peynir, çiçekler. Her yerde insanlar, her yerde poşetler, her yerde sesler.

Bugün Maya'nın bir listesi ve bir çantası vardı.

"Beş numara!" Ben peynir tezgahındaydı. "Bu Maya, Garden Street'ten," dedi peynirciye, balıkçı kadına ve iki yaşlı hanıma. "Beş numara!"

"Merhaba Maya," dedi peynirci; sanki eski dostlarmış gibi.

Bayan Rossi çiçek tezgahından el salladı, elinde koca bir çay fincanıyla; pazarda ona her yerde çay vardı.

Meyve tezgahında Maya portakalları buldu. Portakalcı dedi ki: "Sen Mr Costa'nın sokağındansın! O diyor ki: süt, ekmek, kedi."

Maya güldü. "Kedi benim kedim değil."

"Tabii tabii," dedi portakalcı ve bir portakal fazla verdi.

Gri kedi balık tezgahının altında oturuyordu; mesaideydi.

Maya listedeki her şeyi aldı. Sonra çiçek tezgahında durdu. Küçük saksılarda, küçük sarı çiçekler. Listede yoktular.

Pencere için, diye düşündü. Penceresinde çiçek olan ev, misafir evi değildir.

İki saksı aldı.

Dönüş yolunda kedi balık tezgahının altından çıktı. Bugün Maya'nın arkasından yürümedi.

Yanında yürüdü.

Çanta, çiçekler, kedi — Garden Street'ten aşağı, otobüs durağını geçip eve.

Pazarın gürültüsü artık çok gerideydi. İyi bir gürültü, diye düşündü Maya. İsimleri olan bir gürültü.

Beş numaranın kapısında kedi oturdu ve yukarı baktı.

"Daha değil," dedi Maya. Ama bu kez yavaş söyledi.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | Six weeks ago. |  |  |
| 2 | Her first Saturday. |  | her → onun |
| 3 | Maya came to the square at ten and stopped at the edge of the market. |  | came → gelmek; to → …-e/a; square → meydan |
| 4 | It was very full. |  |  |
| 5 | Bags, voices, a man shouting about fish. |  |  |
| 6 | Two women stood in front of the bread and talked for a long time. |  |  |
| 7 | Nobody was in a hurry. |  |  |
| 8 | Everybody knew somebody. |  |  |
| 9 | She had no list. |  | no → hiç |
| 10 | She had a bag and eleven pounds. |  |  |
| 11 | Maya stood there for four minutes. |  |  |
| 12 | Then she walked back up the hill with her empty bag. |  | her → onun |
| 13 | She bought bread at Mr Costa's shop instead. |  |  |
| 14 | In that shop there was one man, one counter and no crowd. |  | no → hiç |
| 15 | At home she said to herself: next Saturday. |  |  |
| 16 | She said it again the Saturday after that. |  |  |
| 17 | The Saturday market filled the square. |  | square → meydan |
| 18 | Bread, fish, apples, cheese, flowers. |  |  |
| 19 | People everywhere, bags everywhere, voices everywhere. |  |  |
| 20 | Today Maya had a list and a bag. |  |  |
| 21 | "Number five!" |  |  |
| 22 | Ben stood at the cheese stand. |  |  |
| 23 | "This is Maya, from Garden Street," he told the cheese man, the fish woman, and two old ladies. |  |  |
| 24 | "Number five!" |  |  |
| 25 | "Hello, Maya," said the cheese man, like they were old friends. |  |  |
| 26 | Mrs Rossi waved from the flower stand with a big cup of tea; the market had tea for her too, everywhere. |  | stand → tezgâh; too → de/da |
| 27 | At the fruit stand, Maya found oranges. |  |  |
| 28 | The orange man said: "You are the one from Mr Costa's street! |  |  |
| 29 | He says: milk, bread, cat." |  |  |
| 30 | Maya laughed. |  |  |
| 31 | "The cat is not my cat." |  |  |
| 32 | "Of course," the orange man said, and gave her one extra orange. |  | orange → portakal |
| 33 | The grey cat sat under the fish stand, working. |  |  |
| 34 | Maya bought everything on her list. |  |  |
| 35 | Then she stopped at the flower stand. |  |  |
| 36 | Small yellow flowers, in little pots. |  | pots → saksı |
| 37 | They were not on the list. |  |  |
| 38 | For the window, she thought. |  |  |
| 39 | A flat with flowers in the window is not a guest's flat. |  | flat → daire; flat → daire |
| 40 | She bought two pots. |  | pots → saksı |
| 41 | On the way home, the cat came out from under the fish stand. |  |  |
| 42 | It did not walk behind Maya today. |  |  |
| 43 | It walked next to her. |  |  |
| 44 | Bag, flowers, cat — down Garden Street, past the bus stop, home. |  | past → yanından; home → eve |
| 45 | The market noise was far behind them now. |  |  |
| 46 | It was a good noise, Maya thought. |  |  |
| 47 | It was noise with names. |  |  |
| 48 | At the door of number five, the cat sat down and looked up. |  | looked → yukarı bakmak; up → yukarı bakmak |
| 49 | "Not yet," Maya said. |  | yet → henüz |
| 50 | But she said it slowly this time. |  |  |
| 51 | But she said it slowly this time. |  |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 1, doğru %0): What is different about the market today?
- ✓ The noise has names now for Maya
- Everything is a good deal cheaper
- There are no people in it today
- It is much smaller than before
- *Açıklama:* Kapanışta metin bunu söyler: "It was a good noise... It was noise with names" — Maya artık satıcıları ve komşuları tanıyor.

**S2** (çoktan seçmeli · müşteri cevabı 1, doğru %100): In the first scene, what does Maya do at the market?
- ✓ She stands at the edge and leaves
- She talks to the fish man for a while
- She looks for the grey cat first
- She buys bread and cheese there
- *Açıklama:* İlk sahnede pazara hiç girmez: "Maya stood there for four minutes. Then she walked back up the hill with her empty bag."

**S3** (çoktan seçmeli · müşteri cevabı 1, doğru %0): The flowers are not on the list. Why does she buy them?
- ✓ A flat with flowers is a home
- Mrs Rossi asked her to buy them
- They were very cheap that day
- They are a small gift for Ben
- *Açıklama:* Maya'nın kendi düşüncesi: "A flat with flowers in the window is not a guest's flat" — çiçekler orayı geçici bir yer olmaktan çıkarır.

**S4** (tür 3 · henüz müşteri cevabı yok): It was a good noise. It was noise with ______.
- ✓ names
- faces
- prices
- colours
- *Açıklama:* Bölümün duygusal işi tek kelimede: isimler.

# 1126 · England Rented Its Pineapples / Sofrada Yenmeyen Meyve

| Alan | Değer |
|---|---|
| Slug | `wasnt-always-england-rented-its-pineapples` |
| Seviye | A1 |
| Kategori | Culture |
| Dizi | — |
| Kelime / cümle | 219 / 28 |
| Kartta yazan süre | 3 dk |
| Yolculuk | — |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Christopher (ElevenLabs, İngiliz) · kliplerde: Christopher (ElevenLabs, İngiliz) |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/cover-wasnt-always-england-rented-its-pineapples-0112.jpg |
| Eklenme / yayın | 2026-11-30 / 2026-12-03 |
| Müşteri okuru (tümü) | başlatan 1, bitiren 1, oran %100 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `46ad99134e954fa434bade8e291771e0` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** Nobody Ate It
- **Açıklama (EN):** Today, pineapples are cheap in every big shop. Three hundred years ago in England, families paid for one not to eat but to put on the table: they rented it for an evening and returned it the next morning.
- **Açıklama (TR):** Bugün ananas her büyük markette var ve ucuz. Üç yüz yıl önce İngiltere'de ise aileler ananası yemek için değil, sofraya koymak için para öderdi: bir akşamlığına kiralar, ertesi sabah geri verirdi.
- **Özet:** Today a pineapple is cheap enough to cut up for breakfast. In England three hundred years ago, families paid for one, put it on the table for a party, and gave it back the next morning.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

Today a pineapple sits in every big shop. It is cheap, and people cut it and eat it. In England, three hundred years ago, a pineapple was something else. Families paid for one and put it on the table.

**A fruit from far away**

Pineapples grew in hot countries, far from England. Ships brought them over the sea. Most of the fruit went bad on the way. Only a few came to England still good. So rich people built glass houses with fires under the floor. Inside, gardeners grew pineapples in the cold English weather. One fruit took two or three years to grow.

**One evening only**

Visitors saw the pineapple and thought: this family is rich. But most families could not buy one. So shops began to rent them. A family paid some money for one evening. The fruit stood in the middle of the table all night. The next morning it went back to the shop. Then another family took the same pineapple. One fruit went from house to house for weeks. Nobody ate it.

**After the glass houses**

Later, ships got faster. Farms in hot countries got bigger. Pineapples came to England in large numbers, and the price fell.

Now the fruit is cheap enough to eat. For a long time, eating it was too expensive.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | Today a pineapple sits in every big shop. |  | pineapple → ananas |
| 2 | It is cheap, and people cut it and eat it. |  |  |
| 3 | In England, three hundred years ago, a pineapple was something else. |  | pineapple → ananas |
| 4 | Families paid for one and put it on the table. |  |  |
| 5 | A fruit from far away |  |  |
| 6 | Pineapples grew in hot countries, far from England. |  | pineapples → ananas |
| 7 | Ships brought them over the sea. |  |  |
| 8 | Most of the fruit went bad on the way. |  |  |
| 9 | Only a few came to England still good. |  |  |
| 10 | So rich people built glass houses with fires under the floor. |  |  |
| 11 | Inside, gardeners grew pineapples in the cold English weather. |  | inside → içeride; pineapples → ananas; english → İngiliz |
| 12 | One fruit took two or three years to grow. |  |  |
| 13 | One evening only |  |  |
| 14 | Visitors saw the pineapple and thought: this family is rich. |  | pineapple → ananas |
| 15 | But most families could not buy one. |  |  |
| 16 | So shops began to rent them. |  |  |
| 17 | A family paid some money for one evening. |  |  |
| 18 | The fruit stood in the middle of the table all night. |  |  |
| 19 | The next morning it went back to the shop. |  |  |
| 20 | Then another family took the same pineapple. |  | pineapple → ananas |
| 21 | One fruit went from house to house for weeks. |  | house → ev |
| 22 | Nobody ate it. |  |  |
| 23 | After the glass houses |  |  |
| 24 | Later, ships got faster. |  |  |
| 25 | Farms in hot countries got bigger. |  |  |
| 26 | Pineapples came to England in large numbers, and the price fell. |  | pineapples → ananas; came → gelmek; to → ...a/e |
| 27 | Now the fruit is cheap enough to eat. |  |  |
| 28 | For a long time, eating it was too expensive. |  |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 2, doğru %50): Why did rich people build glass houses with fires under the floor?
- To keep the fruit cold
- ✓ To grow pineapples in England
- To sell glass
- To dry the fruit
- *Açıklama:* "Inside, gardeners grew pineapples in the cold English weather."

**S2** (çoktan seçmeli · müşteri cevabı 2, doğru %50): What did a family do with a rented pineapple in the morning?
- They ate it
- They cut it for the visitors
- ✓ They took it back to the shop
- They planted it
- *Açıklama:* "The next morning it went back to the shop."

**S3** (doğru/yanlış · müşteri cevabı 2, doğru %50): Most of the pineapples on the ships arrived in England still good.
- True
- ✓ False
- *Açıklama:* "Most of the fruit went bad on the way. Only a few came to England still good."

**S4** (çoktan seçmeli · müşteri cevabı 2, doğru %50): So shops began to ______ them.
- ✓ rent
- eat
- grow
- cut
- *Açıklama:* "So shops began to rent them."

**S5** (çoktan seçmeli · müşteri cevabı 2, doğru %50): Why did families put a pineapple on the table?
- Because it was the family's dinner
- Because it kept the room warm
- ✓ Because it showed visitors that the family was rich
- Because the shop asked them to
- *Açıklama:* "Visitors saw the pineapple and thought: this family is rich."

# 1151 · The Same Blue Shoes / Ayakkabıdaki Taş

| Alan | Değer |
|---|---|
| Slug | `lost-and-found-the-same-blue-shoes` |
| Seviye | A1 |
| Kategori | Mystery |
| Dizi | — |
| Kelime / cümle | 302 / 43 |
| Kartta yazan süre | 4 dk |
| Yolculuk | — |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Jessa (ElevenLabs) · kliplerde: Jessa (ElevenLabs) |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/cover-lost-and-found-the-same-blue-shoes-0112.jpg |
| Eklenme / yayın | 2026-11-30 / 2026-12-03 |
| Müşteri okuru (tümü) | başlatan 1, bitiren 0, oran %0 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `8606dc7d59407571ef3b9780a36e990e` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** Too Big One Tuesday
- **Açıklama (EN):** Every Tuesday Sami goes swimming and leaves his shoes under the bench. One Tuesday they're too big for him, the next Tuesday they fit just right, and the Tuesday after that they're too big again. Sami comes up with a small plan.
- **Açıklama (TR):** Sami her salı yüzmeye gidiyor ve ayakkabılarını bankın altına koyuyor. Bir salı ayakkabılar ona büyük geliyor, sonraki salı tam oluyor, ondan sonraki salı yine büyük. Sami küçük bir plan yapıyor.
- **Özet:** One Tuesday after swimming, Sami's shoes are too big. The next week they fit. The week after, they are too big again. Somebody in the changing room has the same blue shoes — and Sami wants to know who.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

Sami went swimming every Tuesday. He put his shoes under the bench. After the swim, he put them on again.

One Tuesday his shoes were too big.

"They are the wrong shoes," he told his mother in the car.

"They are blue. They are your size."

"They are not my size today."

The next Tuesday, the shoes were his again. The Tuesday after that, they were too big again. They were loose. His feet moved inside them when he walked.

So he made a plan. He put a small white stone in his left shoe. Then he went to swim.

After the swim, the shoes had no stone in them.

Sami sat down and waited. Boys came and went. The room got quiet. Then a tall boy came out with wet hair. He picked up the last pair of shoes under the bench. He put them on. He stood up and stopped.

"There is a stone in my shoe," the boy said.

"That is my stone," Sami said.

The boy looked down. Sami looked down too. Two pairs of blue shoes, one big and one small.

"Some weeks I take yours," the boy said.

"Some weeks I take yours," Sami said.

The tall boy laughed. His name was Ivan. He came at the same time, from a different school. He always changed his clothes by the same bench.

"My mother says my shoes are getting small," Ivan said.

"My mother says my shoes are getting big," Sami said.

They swapped the shoes back. Then they sat on the bench for a while. Their bags were on their knees.

The next Tuesday, Sami came early. He put his shoes under the bench, on the left side. Then he moved them a little to the right. Now there was space for Ivan's shoes too.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | Sami went swimming every Tuesday. | Sami her Salı günü yüzmeye giderdi. |  |
| 2 | He put his shoes under the bench. |  |  |
| 3 | After the swim, he put them on again. |  |  |
| 4 | One Tuesday his shoes were too big. |  | too → fazla |
| 5 | "They are the wrong shoes," he told his mother in the car. | "Bu ayakkabılar yanlış," dedi annesine arabada. |  |
| 6 | "They are blue. |  |  |
| 7 | They are your size." |  |  |
| 8 | "They are not my size today." |  |  |
| 9 | The next Tuesday, the shoes were his again. |  |  |
| 10 | The Tuesday after that, they were too big again. |  |  |
| 11 | They were loose. |  |  |
| 12 | His feet moved inside them when he walked. |  |  |
| 13 | So he made a plan. |  |  |
| 14 | He put a small white stone in his left shoe. |  |  |
| 15 | Then he went to swim. |  |  |
| 16 | After the swim, the shoes had no stone in them. | Yüzmeden sonra ayakkabılarda hiç taş kalmamıştı. | no → hiç |
| 17 | Sami sat down and waited. |  |  |
| 18 | Boys came and went. |  |  |
| 19 | The room got quiet. |  | got → olmak |
| 20 | Then a tall boy came out with wet hair. | Sonra ıslak saçlı, uzun boylu bir çocuk dışarı çıktı. | came → dışarı çıkmak; out → dışarı çıkmak; with → ile |
| 21 | He picked up the last pair of shoes under the bench. |  |  |
| 22 | He put them on. |  |  |
| 23 | He stood up and stopped. |  |  |
| 24 | "There is a stone in my shoe," the boy said. |  |  |
| 25 | "That is my stone," Sami said. |  |  |
| 26 | The boy looked down. |  |  |
| 27 | Sami looked down too. |  |  |
| 28 | Two pairs of blue shoes, one big and one small. |  |  |
| 29 | "Some weeks I take yours," the boy said. |  |  |
| 30 | "Some weeks I take yours," Sami said. |  |  |
| 31 | The tall boy laughed. |  |  |
| 32 | His name was Ivan. |  |  |
| 33 | He came at the same time, from a different school. |  |  |
| 34 | He always changed his clothes by the same bench. |  | by → yanında |
| 35 | "My mother says my shoes are getting small," Ivan said. |  |  |
| 36 | "My mother says my shoes are getting big," Sami said. |  |  |
| 37 | They swapped the shoes back. |  |  |
| 38 | Then they sat on the bench for a while. |  |  |
| 39 | Their bags were on their knees. |  |  |
| 40 | The next Tuesday, Sami came early. |  |  |
| 41 | He put his shoes under the bench, on the left side. |  |  |
| 42 | Then he moved them a little to the right. |  | moved → hareket etmek; right → sağ |
| 43 | Now there was space for Ivan's shoes too. |  |  |

## Quiz

**S1** (çoktan seçmeli · henüz müşteri cevabı yok): What was Sami's plan?
- To hide his shoes
- ✓ To put a stone in one shoe
- To wait outside the pool
- To buy new shoes
- *Açıklama:* "He put a small white stone in his left shoe."

**S2** (çoktan seçmeli · henüz müşteri cevabı yok): How did Sami know the tall boy had his shoes?
- The boy told him
- The shoes were wet
- ✓ The boy said there was a stone in his shoe
- The boy had a different bag
- *Açıklama:* "There is a stone in my shoe," the boy said. / "That is my stone," Sami said.

**S3** (doğru/yanlış · henüz müşteri cevabı yok): Sami and Ivan went to the same school.
- True
- ✓ False
- *Açıklama:* "He came at the same time, from a different school."

**S4** (çoktan seçmeli · henüz müşteri cevabı yok): He put his shoes under the ______.
- ✓ bench
- stone
- pair
- size
- *Açıklama:* "He put his shoes under the bench."

**S5** (çoktan seçmeli · henüz müşteri cevabı yok): Why did Sami leave some space under the bench?
- Because his bag was big
- ✓ So Ivan could put his shoes next to his
- Because the floor was wet
- So nobody could take his shoes
- *Açıklama:* Ayakkabılar artık karışmıyor; Sami yer bırakarak Ivan'ı bekliyor — arkadaşlık kuruluyor.

# 1153 · Wilma Rudolph Could Not Walk / Yürüyemez Dediler

| Alan | Değer |
|---|---|
| Slug | `spotlight-wilma-rudolph-could-not-walk` |
| Seviye | A1 |
| Kategori | Famous People |
| Dizi | — |
| Kelime / cümle | 237 / 30 |
| Kartta yazan süre | 3 dk |
| Yolculuk | — |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Jessa (ElevenLabs) · kliplerde: Jessa (ElevenLabs) |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/cover-spotlight-wilma-rudolph-could-not-walk-0112.jpg |
| Eklenme / yayın | 2026-11-30 / 2026-12-03 |
| Müşteri okuru (tümü) | başlatan 1, bitiren 1, oran %100 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `487b4f3e8d926baf8d7a8229c25ad41d` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** Three Races in Rome, 1960
- **Açıklama (EN):** Doctors told Wilma Rudolph's family she would never walk. Years later, she ran in Rome and came home with three gold medals.
- **Açıklama (TR):** Doktorlar Wilma Rudolph'un ailesine onun hiç yürüyemeyeceğini söyledi. Yıllar sonra Roma'da koştu ve eve üç altın madalyayla döndü.
- **Özet:** Doctors told Wilma Rudolph's family that she would never walk. Years later she ran in Rome, and came home with three gold medals.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

In 1960, the fastest woman in the world ran in Rome. Her name was Wilma Rudolph. As a child, she could not walk.

**A metal brace and a lot of brothers and sisters**

Rudolph was born very small and often ill. When she was four, she got an illness called polio. It made her left leg weak. Doctors told her family she would never walk. She wore a metal brace on her leg for years. Her family was very big. She was one of twenty-two children. Every day, her brothers and sisters rubbed her leg. They took turns. They did it for years.

**The day the brace came off**

Rudolph walked without the brace when she was still a child. Then she started to run. She played basketball at school first. A running coach saw her at a school game. She began to train, and she ran fast in her first races.

**Rome, 1960**

At the Olympic Games in Rome, she ran in three races. She won all three. She came home with three gold medals. Her town gave her a welcome party. In her town, black and white people never had a big party together. Rudolph asked for one thing: everybody could come, black and white together. That was the first party like that in the town.

In Rome she ran the hundred metres in eleven seconds. Eight years before that, she still wore the brace.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | In 1960, the fastest woman in the world ran in Rome. |  |  |
| 2 | Her name was Wilma Rudolph. |  |  |
| 3 | As a child, she could not walk. |  | as → olarak |
| 4 | A metal brace and a lot of brothers and sisters |  |  |
| 5 | Rudolph was born very small and often ill. |  |  |
| 6 | When she was four, she got an illness called polio. |  |  |
| 7 | It made her left leg weak. | Bu, sol bacağını güçsüzleştirdi. |  |
| 8 | Doctors told her family she would never walk. |  |  |
| 9 | She wore a metal brace on her leg for years. |  |  |
| 10 | Her family was very big. |  |  |
| 11 | She was one of twenty-two children. |  |  |
| 12 | Every day, her brothers and sisters rubbed her leg. |  |  |
| 13 | They took turns. |  |  |
| 14 | They did it for years. |  |  |
| 15 | The day the brace came off |  |  |
| 16 | Rudolph walked without the brace when she was still a child. |  |  |
| 17 | Then she started to run. |  |  |
| 18 | She played basketball at school first. |  |  |
| 19 | A running coach saw her at a school game. |  |  |
| 20 | She began to train, and she ran fast in her first races. |  |  |
| 21 | Rome, 1960 |  |  |
| 22 | At the Olympic Games in Rome, she ran in three races. |  |  |
| 23 | She won all three. |  |  |
| 24 | She came home with three gold medals. |  |  |
| 25 | Her town gave her a welcome party. |  | welcome → hoş geldin |
| 26 | In her town, black and white people never had a big party together. |  |  |
| 27 | Rudolph asked for one thing: everybody could come, black and white together. |  | asked → istemek |
| 28 | That was the first party like that in the town. |  |  |
| 29 | In Rome she ran the hundred metres in eleven seconds. |  |  |
| 30 | Eight years before that, she still wore the brace. |  |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 1, doğru %100): What did doctors tell Rudolph's family?
- She would be a runner
- ✓ She would never walk
- She must play basketball
- She must go to Rome
- *Açıklama:* "Doctors told her family she would never walk."

**S2** (çoktan seçmeli · müşteri cevabı 1, doğru %100): What did her brothers and sisters do every day?
- They carried her to school
- They played basketball with her
- ✓ They rubbed her leg
- They made her brace
- *Açıklama:* "Every day, her brothers and sisters rubbed her leg. They took turns."

**S3** (doğru/yanlış · müşteri cevabı 1, doğru %100): Rudolph won three races at the Rome Games.
- ✓ True
- False
- *Açıklama:* "At the Olympic Games in Rome, she ran in three races. She won all three."

**S4** (çoktan seçmeli · müşteri cevabı 1, doğru %100): She wore a metal ______ on her leg for years.
- ✓ brace
- shoe
- medal
- box
- *Açıklama:* "She wore a metal brace on her leg for years."

**S5** (çoktan seçmeli · müşteri cevabı 1, doğru %100): Why was the welcome party in her town important?
- It was very big
- ✓ Black and white people came together
- It was in Rome
- The doctors came to it
- *Açıklama:* "In her town, black and white people never had a big party together. Rudolph asked for one thing: everybody could come, black and white together. That was the first party like that in the town."

# 1154 · Rosa Parks Was Not Tired / Otobüsteki Koltuk

| Alan | Değer |
|---|---|
| Slug | `spotlight-rosa-parks-was-not-tired` |
| Seviye | A1 |
| Kategori | Famous People |
| Dizi | — |
| Kelime / cümle | 252 / 34 |
| Kartta yazan süre | 3 dk |
| Yolculuk | — |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Jessa (ElevenLabs) · kliplerde: Jessa (ElevenLabs) |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/cover-spotlight-rosa-parks-was-not-tired-0112.jpg |
| Eklenme / yayın | 2026-11-30 / 2026-12-03 |
| Müşteri okuru (tümü) | başlatan 1, bitiren 1, oran %100 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `d4268871b0da201da2cf12f6d9a3ae0e` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** December 1955, After Work
- **Açıklama (EN):** In the story most people tell, Rosa Parks keeps her seat because she's too tired from work to stand. Years later, Parks wrote that this wasn't the real reason.
- **Açıklama (TR):** Anlatılan hikâyede Rosa Parks işten yorgun olduğu için yerinden kalkmaz. Parks yıllar sonra sebebin bu olmadığını yazdı.
- **Özet:** The story says Rosa Parks stayed in her seat because she was tired after work. Parks wrote later that this was not the reason.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

Many people tell the story like this. A woman finished work and got on a bus. She was too tired to stand up. The woman was Rosa Parks. Years later, she wrote that this was not the reason.

**One seat on a city bus**

In her city, the front seats on a bus were for white people. Black people paid the same money and sat at the back. When the front filled up, they had to give their seats away. Parks knew the rule well. She worked for a group. It wrote down stories like this one. Years before, she once got off a bus because of the same rule.

**December, after work**

One evening in December 1955, the bus filled up. The driver told Parks to stand. She stayed in her seat. The police came and took her away. She went home that night. Later, a judge told her to pay money for it.

**A year of walking**

Then the black families of the city stopped using the buses. This was their answer. They walked to work. They shared cars. Some walked for hours every day. This went on for more than a year. The buses ran almost empty. The bus company lost a lot of money. In the end, the court said the rule was wrong.

Parks was forty-two that evening. That day, she worked for many hours. But in her own words, the tiredness was not the reason. She did not want to give her seat away any more.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | Many people tell the story like this. |  |  |
| 2 | A woman finished work and got on a bus. |  |  |
| 3 | She was too tired to stand up. |  |  |
| 4 | The woman was Rosa Parks. |  |  |
| 5 | Years later, she wrote that this was not the reason. |  |  |
| 6 | One seat on a city bus |  |  |
| 7 | In her city, the front seats on a bus were for white people. |  |  |
| 8 | Black people paid the same money and sat at the back. |  |  |
| 9 | When the front filled up, they had to give their seats away. |  | away → vermek |
| 10 | Parks knew the rule well. |  | parks → Parks |
| 11 | She worked for a group. |  |  |
| 12 | It wrote down stories like this one. |  |  |
| 13 | Years before, she once got off a bus because of the same rule. |  |  |
| 14 | December, after work |  |  |
| 15 | One evening in December 1955, the bus filled up. |  |  |
| 16 | The driver told Parks to stand. |  |  |
| 17 | She stayed in her seat. |  |  |
| 18 | The police came and took her away. |  |  |
| 19 | She went home that night. |  |  |
| 20 | Later, a judge told her to pay money for it. |  |  |
| 21 | A year of walking |  |  |
| 22 | Then the black families of the city stopped using the buses. |  |  |
| 23 | This was their answer. |  |  |
| 24 | They walked to work. |  |  |
| 25 | They shared cars. |  |  |
| 26 | Some walked for hours every day. |  |  |
| 27 | This went on for more than a year. |  | went → sürmek; on → sürmek |
| 28 | The buses ran almost empty. |  |  |
| 29 | The bus company lost a lot of money. |  |  |
| 30 | In the end, the court said the rule was wrong. |  |  |
| 31 | Parks was forty-two that evening. |  | parks → Parks |
| 32 | That day, she worked for many hours. |  |  |
| 33 | But in her own words, the tiredness was not the reason. |  | tiredness → yorgunluk |
| 34 | She did not want to give her seat away any more. |  |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 1, doğru %100): What did the rule on the bus say?
- Everybody paid a different price
- ✓ Black people had to give their seats away
- Only drivers could sit at the front
- Nobody could stand on the bus
- *Açıklama:* "When the front filled up, they had to give their seats away."

**S2** (çoktan seçmeli · müşteri cevabı 1, doğru %0): What did the black families of the city do after that evening?
- They wrote letters to the driver
- They bought their own bus
- ✓ They stopped using the buses
- They paid less money
- *Açıklama:* "Then the black families of the city stopped using the buses. This was their answer. They walked to work."

**S3** (doğru/yanlış · müşteri cevabı 1, doğru %0): Parks did not know the bus rule well.
- True
- ✓ False
- *Açıklama:* "Parks knew the rule well. She worked for a group. It wrote down stories like this one."

**S4** (çoktan seçmeli · müşteri cevabı 1, doğru %100): Black people paid the same ______ and sat at the back.
- ✓ money
- bus
- rule
- seat
- *Açıklama:* "Black people paid the same money and sat at the back."

**S5** (çoktan seçmeli · müşteri cevabı 1, doğru %0): Why does the text say tiredness was not the reason?
- Because she did not work that day
- Because she was young
- ✓ Because she wrote later that tiredness was not the reason
- Because the bus was empty
- *Açıklama:* "Years later, she wrote that this was not the reason… in her own words, the tiredness was not the reason."

# 1251 · The Ferry Simit / Martıların Simidi

| Alan | Değer |
|---|---|
| Slug | `the-ferry-simit` |
| Seviye | A1 |
| Kategori | Culture |
| Dizi | — |
| Kelime / cümle | 240 / 32 |
| Kartta yazan süre | 2 dk |
| Yolculuk | — |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Jessa (ElevenLabs) · kliplerde: Jessa (ElevenLabs) |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/cover-the-ferry-simit-0112.jpg |
| Eklenme / yayın | 2026-11-30 / 2026-12-10 |
| Müşteri okuru (tümü) | başlatan 1, bitiren 1, oran %100 (az veri) |
| Yazar | Daily English Originals |
| Metin md5 | `36fa8c9eb5d305f08df31b38cc6a53cf` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** The Seagull Comes Down
- **Açıklama (EN):** On the back deck of a ferry in Istanbul, a man breaks off a piece of his simit and holds it up in the air. A seagull swoops down and snatches it from his hand. The gulls know exactly which ferry to follow.
- **Açıklama (TR):** İstanbul'da vapurun arkasında genç bir kadın simidini ısırmak üzere. Yirmi martı o simidi izliyor. Kim daha hızlı?
- **Özet:** On the ferries of Istanbul, people buy a ring of bread and a glass of tea. Then they break the bread and throw a piece into the air. The seagulls know this. They follow the boat.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

A young woman stands at the back of a ferry in Istanbul. In one hand she has a glass of tea. In the other hand she has her breakfast: a warm ring of bread with sesame. She does not know it yet, but twenty birds are watching that bread.

It is her first week in the city. The ferry left Europe at nine. In twenty minutes it will be in Asia. The gulls fly behind the boat, very near. They do not look at the sea. They look at her hand.

She lifts the simit to her mouth. She is too slow. A big gull comes down, fast and quiet. Now half of her breakfast is in the sky.

"Hey!" she says.

An old man next to her laughs. "First time?" he asks.

"Yes."

"They know this boat," he says. "They know nine o'clock too."

He takes a simit from his bag, breaks it, and gives her half. She holds it with two hands now. Then the old man breaks off a small piece and holds it up high. A gull takes it from his fingers. It does not touch his hand.

"Why do you give them your bread?" she asks.

"I don't give it," he says. "I pay them. Then they leave my breakfast alone."

The ferry arrives in Asia. Her tea is cold. Tomorrow she will buy two simits: one for breakfast, and one to pay the birds.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | A young woman stands at the back of a ferry in Istanbul. |  |  |
| 2 | In one hand she has a glass of tea. |  |  |
| 3 | In the other hand she has her breakfast: a warm ring of bread with sesame. |  |  |
| 4 | She does not know it yet, but twenty birds are watching that bread. |  |  |
| 5 | It is her first week in the city. |  |  |
| 6 | The ferry left Europe at nine. |  |  |
| 7 | In twenty minutes it will be in Asia. |  |  |
| 8 | The gulls fly behind the boat, very near. |  |  |
| 9 | They do not look at the sea. |  |  |
| 10 | They look at her hand. |  |  |
| 11 | She lifts the simit to her mouth. |  |  |
| 12 | She is too slow. |  |  |
| 13 | A big gull comes down, fast and quiet. |  |  |
| 14 | Now half of her breakfast is in the sky. |  |  |
| 15 | "Hey!" she says. |  |  |
| 16 | An old man next to her laughs. |  |  |
| 17 | "First time?" he asks. |  |  |
| 18 | "Yes." |  | yes → evet |
| 19 | "They know this boat," he says. |  |  |
| 20 | "They know nine o'clock too." |  |  |
| 21 | He takes a simit from his bag, breaks it, and gives her half. |  |  |
| 22 | She holds it with two hands now. |  |  |
| 23 | Then the old man breaks off a small piece and holds it up high. |  |  |
| 24 | A gull takes it from his fingers. |  |  |
| 25 | It does not touch his hand. |  |  |
| 26 | "Why do you give them your bread?" she asks. |  |  |
| 27 | "I don't give it," he says. |  |  |
| 28 | "I pay them. |  |  |
| 29 | Then they leave my breakfast alone." |  |  |
| 30 | The ferry arrives in Asia. |  |  |
| 31 | Her tea is cold. |  |  |
| 32 | Tomorrow she will buy two simits: one for breakfast, and one to pay the birds. |  |  |

## Quiz

**S1** (çoktan seçmeli · müşteri cevabı 1, doğru %100): Where does the ferry go?
- From Asia to Africa
- From Istanbul to Ankara
- ✓ From Europe to Asia
- From a village to the city
- *Açıklama:* "The ferry left Europe at nine. In twenty minutes it will be in Asia."

**S2** (çoktan seçmeli · müşteri cevabı 1, doğru %100): What is the woman's breakfast?
- ✓ A warm ring of bread with sesame
- A piece of fish
- A cake with cream
- Olives and cheese
- *Açıklama:* "In the other hand she has her breakfast: a warm ring of bread with sesame."

**S3** (doğru/yanlış · müşteri cevabı 1, doğru %100): The gull takes the woman's tea.
- True
- ✓ False
- *Açıklama:* "Now half of her breakfast is in the sky."

**S4** (çoktan seçmeli · müşteri cevabı 1, doğru %100): "She does not know it yet, but twenty ______ are watching that bread."
- people
- ✓ birds
- boats
- men
- *Açıklama:* "She does not know it yet, but twenty birds are watching that bread."

**S5** (çoktan seçmeli · müşteri cevabı 1, doğru %100): Why does the old man give bread to the gulls?
- Because he is not hungry
- Because the bread is old
- Because the woman asked him
- ✓ Because then they leave his breakfast alone
- *Açıklama:* "I pay them. Then they leave my breakfast alone."

# 838 · Home / Yuva

| Alan | Değer |
|---|---|
| Slug | `new-in-town-s1e10-home` |
| Seviye | A1 |
| Kategori | Daily Life |
| Dizi | New in Town / Kasabaya Yeni Geldi · 1. sezon 10. bölüm |
| Kelime / cümle | 445 / 63 |
| Kartta yazan süre | 4 dk |
| Yolculuk | new-in-town 10. durak |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Google Umbriel · kliplerde: Google Umbriel |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/new-in-town-s1e10-home.jpg |
| Eklenme / yayın | 2026-07-27 / — |
| Müşteri okuru (tümü) | başlatan 0, bitiren 0, oran — |
| Yazar | Daily English Originals |
| Metin md5 | `98d327621e3f7b37172c51c82bf28b1c` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** The Cat Comes In
- **Açıklama (EN):** Seven years ago, in a garden, her father was teaching Maya to ride a bike. Tonight the wind blows in off the sea, and a grey cat comes inside for one night only. And the time has finally come for the old box waiting in the corner, too.
- **Açıklama (TR):** Yedi yıl önce bir bahçede babası Maya’ya bisiklet sürmeyi öğretiyordu. Bu gece rüzgâr denizden gelir ve gri bir kedi bir geceliğine içeri girer. Köşede bekleyen eski kutunun da vakti gelmiştir.
- **Özet:** Seven years ago somebody took a photograph in a garden: a small girl on a bicycle, and a man behind her, holding the saddle and laughing. Tonight the wind comes from the sea, a grey cat comes in for one night only, and a box with one old word on the side goes onto the kitchen table.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** Howard her sabah 8.15'te aynı sandalyeye oturur. Bu sabah sandalye boş.
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

*Seven years ago. The garden.*

The bicycle was too big for her, and that was the point: she would grow.

Her father held the saddle and ran three steps and let go. Maya went four metres. She stopped with both feet on the ground and shouted at him.

"Again!"

"Again," he said.

Somebody took a photograph from the kitchen door. In the photograph he is laughing. He is not looking at the camera. His hand is still in the air behind the bicycle.

Through the kitchen window you can see a small brown radio on the windowsill, playing to nobody.

"Ten more minutes," her mother called from the door. "Then dinner."

"Ten more minutes," her father said, and they took twenty.

---

On Sunday evening, the wind came from the sea.

The grey cat sat at the door of number five. It made itself small against the cold.

Maya opened the door with her rubbish bag in her hand. She looked at the cat. The cat looked at her.

The wind pushed cold air into the hall.

"Oh, come in," Maya said. "Just for tonight."

The cat walked in like it had lived there for years. It smelled the kitchen. It smelled the boxes. Then it sat down in the warmest corner and closed its eyes.

Maya made tea and watched it.

"You need a name," she said. "Everybody feeds you, but nobody names you. A name means: you are mine."

The cat opened one eye.

"Twelve," Maya said. "Your name is Twelve. Like the box. Good things wait."

Twelve closed the eye. Agreed.

And then, because the flat was warm, and the cat was sleeping, and the yellow flowers stood in the window — Maya went to the corner behind the door.

She picked up box number twelve and put it on the kitchen table. She touched the tall, thin letters of HOME.

"Okay," she said. "Now."

The old tape came off slowly. Inside: a winter blanket that smelled like the old house. Three books. A small brown radio, her grandfather's radio, older than Maya.

And at the bottom, face down, a photo.

A garden. A very small Maya on a bicycle. And behind her, holding the bicycle, a man, laughing.

Maya sat down slowly.

"Hello, Papa," she said quietly.

The cat came and sat next to her, warm against her leg. Through the wall, Ben's radio played its old songs. Outside, Mr Costa's shop light was on at the corner.

Maya put the photo on the windowsill, next to the flowers. She put the little brown radio next to it.

"Okay," she said to the flat, to the cat, to the street.

"Home."

## Metnin kayıtlı Türkçe çevirisi

*Yedi yıl önce. Bahçe.*

Bisiklet ona fazla büyüktü ve mesele de buydu: büyüyecekti.

Babası seleyi tuttu, üç adım koştu ve bıraktı. Maya dört metre gitti. İki ayağını yere basıp durdu ve ona bağırdı.

"Bir daha!"

"Bir daha," dedi babası.

Biri mutfak kapısından bir fotoğraf çekti. Fotoğrafta gülüyor. Kameraya bakmıyor. Eli hâlâ bisikletin arkasında, havada.

Mutfak penceresinden pervazdaki küçük kahverengi radyo görünüyor; kimseye çalıyor.

"On dakika daha," diye seslendi annesi kapıdan. "Sonra yemek."

"On dakika daha," dedi babası; yirmi dakika aldılar.

---

Pazar akşamı rüzgar denizden esti.

Gri kedi beş numaranın kapısında oturuyordu. Soğuğa karşı kendini küçücük yapmıştı.

Maya elinde çöp poşetiyle kapıyı açtı. Kediye baktı. Kedi ona baktı.

Rüzgar koridora soğuk hava itti.

"Off, gir içeri," dedi Maya. "Sadece bu gecelik."

Kedi, yıllardır orada yaşıyormuş gibi içeri yürüdü. Mutfağı kokladı. Kolileri kokladı. Sonra en sıcak köşeye oturdu ve gözlerini kapadı.

Maya çay yaptı ve onu izledi.

"Sana bir isim lazım," dedi. "Herkes seni besliyor ama kimse isim vermiyor. İsim demek: sen benimsin demek."

Kedi bir gözünü açtı.

"Twelve," dedi Maya. "Adın Twelve. Koli gibi. İyi şeyler bekler."

Twelve gözünü kapadı. Kabul.

Ve sonra — ev sıcak olduğu için, kedi uyuduğu için ve sarı çiçekler pencerede durduğu için — Maya kapının arkasındaki köşeye gitti.

On iki numaralı koliyi aldı ve mutfak masasına koydu. HOME'un uzun, ince harflerine dokundu.

"Tamam," dedi. "Şimdi."

Eski bant yavaşça açıldı. İçinde: eski ev gibi kokan bir kışlık battaniye. Üç kitap. Küçük, kahverengi bir radyo; dedesinin radyosu, Maya'dan yaşlı.

Ve en altta, yüzü aşağı bakan bir fotoğraf.

Bir bahçe. Bisikletin üstünde küçücük bir Maya. Ve arkasında, bisikleti tutan, gülen bir adam.

Maya yavaşça oturdu.

"Merhaba baba," dedi sessizce.

Kedi geldi ve yanına oturdu; bacağına sıcacık yaslandı. Duvardan Ben'in radyosu eski şarkılarını çalıyordu. Dışarıda, köşede Mr Costa'nın dükkan ışığı yanıyordu.

Maya fotoğrafı pencere pervazına, çiçeklerin yanına koydu. Küçük kahverengi radyoyu da yanına.

"Tamam," dedi eve, kediye, sokağa.

"Ev."

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | Seven years ago. |  |  |
| 2 | The garden. |  |  |
| 3 | The bicycle was too big for her, and that was the point: she would grow. |  | too → fazla; would → -ecekti |
| 4 | Her father held the saddle and ran three steps and let go. |  |  |
| 5 | Maya went four metres. |  |  |
| 6 | She stopped with both feet on the ground and shouted at him. |  | at → -e/-a |
| 7 | "Again!" |  |  |
| 8 | "Again," he said. |  |  |
| 9 | Somebody took a photograph from the kitchen door. |  | took → çekmek |
| 10 | In the photograph he is laughing. |  |  |
| 11 | He is not looking at the camera. |  |  |
| 12 | His hand is still in the air behind the bicycle. |  |  |
| 13 | Through the kitchen window you can see a small brown radio on the windowsill, playing to nobody. |  | playing → çalmak |
| 14 | "Ten more minutes," her mother called from the door. |  | called → seslenmek |
| 15 | "Then dinner." |  |  |
| 16 | "Ten more minutes," her father said, and they took twenty. |  | took → sürmek |
| 17 | On Sunday evening, the wind came from the sea. |  |  |
| 18 | The grey cat sat at the door of number five. |  |  |
| 19 | It made itself small against the cold. |  |  |
| 20 | Maya opened the door with her rubbish bag in her hand. |  | bag → torba |
| 21 | She looked at the cat. |  |  |
| 22 | The cat looked at her. |  |  |
| 23 | The wind pushed cold air into the hall. |  |  |
| 24 | "Oh, come in," Maya said. |  |  |
| 25 | "Just for tonight." |  | just → sadece |
| 26 | The cat walked in like it had lived there for years. |  | in → içeri; like → sanki |
| 27 | It smelled the kitchen. |  |  |
| 28 | It smelled the boxes. |  | smelled → koklamak |
| 29 | Then it sat down in the warmest corner and closed its eyes. |  |  |
| 30 | Maya made tea and watched it. |  |  |
| 31 | "You need a name," she said. |  |  |
| 32 | "Everybody feeds you, but nobody names you. |  |  |
| 33 | A name means: you are mine." |  | mine → benimki |
| 34 | The cat opened one eye. |  |  |
| 35 | "Twelve," Maya said. |  |  |
| 36 | "Your name is Twelve. |  |  |
| 37 | Like the box. |  |  |
| 38 | Good things wait." |  |  |
| 39 | Twelve closed the eye. |  |  |
| 40 | Agreed. |  |  |
| 41 | And then, because the flat was warm, and the cat was sleeping, and the yellow flowers stood in the window — Maya went to the corner behind the door. |  |  |
| 42 | She picked up box number twelve and put it on the kitchen table. |  |  |
| 43 | She touched the tall, thin letters of HOME. |  | letters → harf |
| 44 | "Okay," she said. |  |  |
| 45 | "Now." |  |  |
| 46 | The old tape came off slowly. |  | tape → bant |
| 47 | Inside: a winter blanket that smelled like the old house. |  |  |
| 48 | Three books. |  |  |
| 49 | A small brown radio, her grandfather's radio, older than Maya. |  | her → onun |
| 50 | And at the bottom, face down, a photo. |  |  |
| 51 | A garden. |  |  |
| 52 | A very small Maya on a bicycle. |  |  |
| 53 | And behind her, holding the bicycle, a man, laughing. |  |  |
| 54 | Maya sat down slowly. |  |  |
| 55 | "Hello, Papa," she said quietly. |  |  |
| 56 | The cat came and sat next to her, warm against her leg. |  |  |
| 57 | Through the wall, Ben's radio played its old songs. |  | played → çalmak |
| 58 | Outside, Mr Costa's shop light was on at the corner. |  | on → açık |
| 59 | Maya put the photo on the windowsill, next to the flowers. |  |  |
| 60 | She put the little brown radio next to it. |  |  |
| 61 | "Okay," she said to the flat, to the cat, to the street. |  | flat → daire |
| 62 | "Home." |  |  |
| 63 | "Home." |  |  |

## Quiz

**S1** (çoktan seçmeli · henüz müşteri cevabı yok): What name does Maya give the cat?
- ✓ Twelve
- Garden
- Grey
- Ben
- *Açıklama:* Maya kediye kutunun numarasını verir: "Your name is Twelve. Like the box."

**S2** (çoktan seçmeli · henüz müşteri cevabı yok): In the first scene, what is the man doing?
- ✓ Holding the saddle and letting go
- Riding the bicycle down the garden
- Taking the photograph from the door
- Calling Maya into the house for tea
- *Açıklama:* Metinde "Her father held the saddle and ran three steps and let go" deniyor.

**S3** (çoktan seçmeli · henüz müşteri cevabı yok): Why can Maya open box twelve tonight?
- ✓ The flat is warm and she feels at home now
- She finally finds the scissors in a box
- Ben tells her to open it this evening
- The box falls on the floor and opens
- *Açıklama:* Kutuyu ancak ev sıcakken, kedi uyurken ve çiçekler penceredeyken açar: "because the flat was warm, and the cat was sleeping."

**S4** (tür 3 · henüz müşteri cevabı yok): "Okay," she said to the flat, to the cat, to the street. "______."
- ✓ Home
- Goodbye
- Enough
- Sorry
- *Açıklama:* Sezonun tek kelimelik kapanışı: "idare eder" gitti, "ev" geldi.

# 895 · Two Hours in Marden / Marden'de İki Saat

| Alan | Değer |
|---|---|
| Slug | `passport-the-wrong-platform` |
| Seviye | A1 |
| Kategori | Travel |
| Dizi | Passport / Pasaport · 1. sezon 4. bölüm |
| Kelime / cümle | 270 / 38 |
| Kartta yazan süre | 3 dk |
| Yolculuk | — |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Google Callirrhoe · kliplerde: Google Callirrhoe |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/passport-the-wrong-platform.jpg |
| Eklenme / yayın | 2026-07-27 / — |
| Müşteri okuru (tümü) | başlatan 0, bitiren 0, oran — |
| Yazar | Daily English Originals |
| Metin md5 | `4ea6630456f99c80a7b4b3d5f2f5f361` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** Platform 3 or Platform 3A?
- **Açıklama (EN):** Platform 3, train at 9:40 — simple enough. Except the station also has a Platform 3A, and Nora finds this out far too late. Now she's in a town that wasn't on her plan, with two hours to wait for the train back.
- **Açıklama (TR):** Peron 3, tren 9.40 — kolay. Ama istasyonda bir de Peron 3A var ve Nora bunu çok geç öğrenir. Şimdi planında olmayan bir kasabada, geri dönecek trene iki saat var.
- **Özet:** Platform 3, train at 9:40 — easy. But the station has a Platform 3A, and Nora learns this too late. Now she is in a town that is not on her plan, with two hours until the next train back.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

The train left at 9:40. Nora was on it. That was the problem.

Platform 3, the ticket said. Nora stood on Platform 3. But this station had a Platform 3 and a Platform 3A, and the 9:40 to the city left from 3A.

Nora understood this after twenty minutes. Her train went past small houses, then fields, then a river. The city was behind her.

"Excuse me," she asked the conductor. "This train goes to the city?"

"Other direction," he said. "This one goes to Marden."

"What is in Marden?"

The conductor thought about it. "Marden," he said.

Nora got off at Marden. It was a small station with flowers in old tea pots. The next train back: two hours.

Two hours in a town with one street.

She walked the street. A bakery. A bookshop. A river with a green bridge. On the bridge, an old man fed the birds and said good morning to her — just like that, to a stranger.

In the bakery, the woman gave her warm bread and asked her name. In the bookshop, a fat cat slept on the maps.

Nora sat by the river with the bread. The water was slow. Her phone had three messages from work. She read them later — much later.

The train back came at 12:10. From the window, Nora looked at the green bridge, the one street, the flowers in the tea pots.

In the city, at the big station, people ran everywhere. Nora walked slowly.

She kept the wrong ticket in her coat pocket.

Some mistakes you throw away. This one she wanted to keep.

## Metnin kayıtlı Türkçe çevirisi

Tren 9:40'ta kalktı. Nora içindeydi. Sorun da buydu.

Biletde Peron 3 yazıyordu. Nora, Peron 3'te durdu. Ama bu istasyonda bir Peron 3, bir de Peron 3A vardı — ve şehre giden 9:40 treni 3A'dan kalkıyordu.

Nora bunu yirmi dakika sonra anladı. Treni küçük evlerin, sonra tarlaların, sonra bir nehrin yanından geçti. Şehir arkasında kalmıştı.

"Affedersiniz," diye sordu kondüktöre. "Bu tren şehre mi gidiyor?"

"Ters yön," dedi kondüktör. "Bu Marden'a gider."

"Marden'da ne var?"

Kondüktör düşündü. "Marden," dedi.

Nora, Marden'da indi. Eski çaydanlıklarda çiçekler olan küçük bir istasyondu. Dönüş treni: iki saat sonra.

Tek sokaklı bir kasabada iki saat.

Sokağı yürüdü. Bir fırın. Bir sahaf. Yeşil köprülü bir nehir. Köprüde yaşlı bir adam kuşları besliyordu ve ona günaydın dedi — öylece, bir yabancıya.

Fırında kadın ona sıcak ekmek verdi ve adını sordu. Sahafta şişman bir kedi haritaların üstünde uyuyordu.

Nora ekmekle nehrin kenarına oturdu. Su yavaştı. Telefonunda işten üç mesaj vardı. Onları sonra okudu — çok sonra.

Dönüş treni 12:10'da geldi. Nora camdan yeşil köprüye, tek sokağa, çaydanlıklardaki çiçeklere baktı.

Şehirde, büyük istasyonda insanlar oraya buraya koşuyordu. Nora yavaş yürüdü.

Yanlış bileti paltosunun cebinde sakladı.

Bazı hataları çöpe atarsın. Bunu saklamak istedi.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | The train left at 9:40. |  | at → (bir zamanda) |
| 2 | Nora was on it. |  |  |
| 3 | That was the problem. |  |  |
| 4 | Platform 3, the ticket said. |  |  |
| 5 | Nora stood on Platform 3. |  |  |
| 6 | But this station had a Platform 3 and a Platform 3A, and the 9:40 to the city left from 3A. |  | a → A; a → A |
| 7 | Nora understood this after twenty minutes. |  |  |
| 8 | Her train went past small houses, then fields, then a river. |  | her → onun; past → yanından |
| 9 | The city was behind her. |  | her → onun |
| 10 | "Excuse me," she asked the conductor. |  | conductor → biletçi |
| 11 | "This train goes to the city?" |  |  |
| 12 | "Other direction," he said. |  |  |
| 13 | "This one goes to Marden." |  |  |
| 14 | "What is in Marden?" |  |  |
| 15 | The conductor thought about it. |  | conductor → biletçi |
| 16 | "Marden," he said. |  |  |
| 17 | Nora got off at Marden. |  |  |
| 18 | It was a small station with flowers in old tea pots. |  | old → eski |
| 19 | The next train back: two hours. |  |  |
| 20 | Two hours in a town with one street. |  |  |
| 21 | She walked the street. |  |  |
| 22 | A bakery. |  |  |
| 23 | A bookshop. |  |  |
| 24 | A river with a green bridge. |  |  |
| 25 | On the bridge, an old man fed the birds and said good morning to her — just like that, to a stranger. |  | old → yaşlı; her → ona; just → tıpkı |
| 26 | In the bakery, the woman gave her warm bread and asked her name. |  | her → ona; her → onun |
| 27 | In the bookshop, a fat cat slept on the maps. |  |  |
| 28 | Nora sat by the river with the bread. |  | by → yanında |
| 29 | The water was slow. |  |  |
| 30 | Her phone had three messages from work. |  | her → onun |
| 31 | She read them later — much later. |  |  |
| 32 | The train back came at 12:10. |  | at → (bir zamanda) |
| 33 | From the window, Nora looked at the green bridge, the one street, the flowers in the tea pots. |  | at → bakmak |
| 34 | In the city, at the big station, people ran everywhere. |  |  |
| 35 | Nora walked slowly. |  |  |
| 36 | She kept the wrong ticket in her coat pocket. |  | her → onun |
| 37 | Some mistakes you throw away. |  |  |
| 38 | This one she wanted to keep. |  |  |

## Quiz

**S1** (çoktan seçmeli · henüz müşteri cevabı yok): Why is Nora on the wrong train?
- Her train ticket was somehow wrong
- ✓ The station has both a 3 and a 3A
- The 9:40 train left slightly early
- She had wanted to see Marden herself
- *Açıklama:* "This station had a Platform 3 and a Platform 3A, and the 9:40 to the city left from 3A."

**S2** (çoktan seçmeli · henüz müşteri cevabı yok): Nora keeps the wrong ticket. Why?
- She thinks that she might use it again
- ✓ The mistake gave her one good morning
- She wants her ticket money back
- She has always quietly collected tickets
- *Açıklama:* "Some mistakes you throw away. This one she wanted to keep." The slow river, the warm bread, the good morning from a stranger — the wrong town was right.

**S3** (doğru/yanlış · henüz müşteri cevabı yok): Nora reads the work messages by the river.
- True
- ✓ False
- *Açıklama:* "She read them later — much later." By the river, she chooses the slow water.

**S4** (tür 3 · henüz müşteri cevabı yok): He said good morning to her — just like that, to a ______.
- ✓ stranger
- neighbor
- customer
- traveler
- *Açıklama:* Vocabulary listesindeki kelime; cümle hikayeden.

# 899 · The Bird on the Balcony / Balkondaki Kuş

| Alan | Değer |
|---|---|
| Slug | `wild-the-bird-on-the-balcony` |
| Seviye | A1 |
| Kategori | Nature |
| Dizi | Wild / Vahşi · 1. sezon 3. bölüm |
| Kelime / cümle | 288 / 41 |
| Kartta yazan süre | 3 dk |
| Yolculuk | — |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Google Erinome · kliplerde: Google Erinome |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/wild-the-bird-on-the-balcony.jpg |
| Eklenme / yayın | 2026-07-27 / — |
| Müşteri okuru (tümü) | başlatan 0, bitiren 0, oran — |
| Yazar | Daily English Originals |
| Metin md5 | `f67affe974a25f55a4102fde50d4a299` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** Seven O'Clock Every Morning
- **Açıklama (EN):** Every morning at seven, a small brown bird lands on Samuel's balcony. Samuel is seventy-eight, and the bird is the first appointment of his day. One Tuesday, the balcony stays empty.
- **Açıklama (TR):** Her sabah yedide küçük kahverengi bir kuş Samuel’in balkonuna gelir. Samuel yetmiş sekiz yaşında ve kuş günün ilk randevusu. Bir salı balkon boş kalır.
- **Özet:** Every morning at seven, a small brown bird comes to Samuel's balcony. Samuel is seventy-eight, and the bird is his first appointment of the day. One Tuesday, the balcony stays empty.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

The bird came every morning at seven.

It was small and brown, with quick black eyes. It sat on the balcony rail and waited. Samuel put out bread and one piece of apple. The bird ate, looked at him, and flew away.

Samuel was seventy-eight. He got up at six, made his tea, and cut the apple. The bird was his first appointment of the day. Some days, it was the only one.

"You are late," he told it on rainy days. It was never late.

On Tuesday, the balcony was empty at seven. At eight, it was still empty. The bread got hard. The apple got brown.

Samuel stood at the window for a long time.

"It's a bird," he said to the kitchen. "Birds come and go."

But he left the bread out. At lunch, he cut a new piece of apple. Old bread does not welcome anybody.

On Wednesday: nothing. Samuel read his newspaper on the balcony, in the cold, from seven to nine.

On Thursday morning, there was a sound. Not one bird — many. Samuel opened the door.

The little brown bird sat on the rail. And next to it, small and round and afraid, sat three young birds. Their feathers were new. Their eyes were quick and black, like hers.

"Ah," said Samuel. "You were busy."

He went to the kitchen and came back with bread and one whole apple.

The young birds ate everything. Their mother sat on the rail and watched them, tired and still.

Samuel drank his tea next to the open door.

"Tomorrow at seven," he said. "All of you. Table for four."

The bird looked at him with her quick black eyes. It was almost a yes.

## Metnin kayıtlı Türkçe çevirisi

Kuş her sabah yedide gelirdi.

Küçük ve kahverengiydi; hızlı, siyah gözleri vardı. Balkon korkuluğuna oturur ve beklerdi. Samuel ekmek ve bir dilim elma koyardı. Kuş yer, ona bakar ve uçup giderdi.

Samuel yetmiş sekiz yaşındaydı. Altıda kalkar, çayını yapar ve elmayı keserdi. Kuş, gününün ilk randevusuydu. Bazı günler tek randevusu.

"Geç kaldın," derdi yağmurlu günlerde. Kuş hiç geç kalmazdı.

Salı günü balkon yedide boştu. Sekizde hâlâ boştu. Ekmek sertleşti. Elma karardı.

Samuel uzun süre pencerede durdu.

"Bir kuş işte," dedi mutfağa. "Kuşlar gelir gider."

Ama ekmeği dışarıda bıraktı. Öğlen yeni bir dilim elma kesti. Bayat ekmek kimseyi karşılamaz.

Çarşamba: hiçbir şey. Samuel gazetesini balkonda okudu — soğukta, yediden dokuza.

Perşembe sabahı bir ses vardı. Bir kuş değil — birçok. Samuel kapıyı açtı.

Küçük kahverengi kuş korkuluktaydı. Ve yanında, küçük, yuvarlak ve ürkek — üç yavru kuş oturuyordu. Tüyleri yeniydi. Gözleri hızlı ve siyahtı — onunkiler gibi.

"Ah," dedi Samuel. "Meşgulmüşsün."

Mutfağa gitti ve ekmekle koca bir elmayla döndü.

Yavrular her şeyi yedi. Anneleri korkulukta oturdu ve onları izledi — yorgun ve kıpırtısız.

Samuel çayını açık kapının yanında içti.

"Yarın yedide," dedi. "Hepiniz. Dört kişilik masa."

Kuş ona hızlı, siyah gözleriyle baktı. Neredeyse bir evetti.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | The bird came every morning at seven. |  |  |
| 2 | It was small and brown, with quick black eyes. |  |  |
| 3 | It sat on the balcony rail and waited. |  | rail → korkuluk |
| 4 | Samuel put out bread and one piece of apple. |  | put → dışarı koymak; out → dışarı koymak |
| 5 | The bird ate, looked at him, and flew away. |  |  |
| 6 | Samuel was seventy-eight. |  |  |
| 7 | He got up at six, made his tea, and cut the apple. |  |  |
| 8 | The bird was his first appointment of the day. |  |  |
| 9 | Some days, it was the only one. |  |  |
| 10 | "You are late," he told it on rainy days. |  |  |
| 11 | It was never late. |  |  |
| 12 | On Tuesday, the balcony was empty at seven. |  |  |
| 13 | At eight, it was still empty. |  |  |
| 14 | The bread got hard. |  | hard → sert |
| 15 | The apple got brown. |  |  |
| 16 | Samuel stood at the window for a long time. |  |  |
| 17 | "It's a bird," he said to the kitchen. |  | it's → o |
| 18 | "Birds come and go." |  |  |
| 19 | But he left the bread out. |  |  |
| 20 | At lunch, he cut a new piece of apple. |  |  |
| 21 | Old bread does not welcome anybody. |  |  |
| 22 | On Wednesday: nothing. |  |  |
| 23 | Samuel read his newspaper on the balcony, in the cold, from seven to nine. |  |  |
| 24 | On Thursday morning, there was a sound. |  |  |
| 25 | Not one bird — many. |  |  |
| 26 | Samuel opened the door. |  |  |
| 27 | The little brown bird sat on the rail. |  | rail → korkuluk |
| 28 | And next to it, small and round and afraid, sat three young birds. |  |  |
| 29 | Their feathers were new. |  |  |
| 30 | Their eyes were quick and black, like hers. |  |  |
| 31 | "Ah," said Samuel. |  |  |
| 32 | "You were busy." |  |  |
| 33 | He went to the kitchen and came back with bread and one whole apple. |  |  |
| 34 | The young birds ate everything. |  |  |
| 35 | Their mother sat on the rail and watched them, tired and still. |  | rail → korkuluk; still → hareketsiz |
| 36 | Samuel drank his tea next to the open door. |  |  |
| 37 | "Tomorrow at seven," he said. |  |  |
| 38 | "All of you. |  |  |
| 39 | Table for four." |  |  |
| 40 | The bird looked at him with her quick black eyes. |  | her → onun |
| 41 | It was almost a yes. |  |  |

## Quiz

**S1** (çoktan seçmeli · henüz müşteri cevabı yok): Why doesn't the bird come on Tuesday and Wednesday?
- It found a new balcony
- ✓ It had young birds
- The weather was too cold
- Samuel forgot the bread
- *Açıklama:* On Thursday she returns with three young birds. "'Ah,' said Samuel. 'You were busy.'"

**S2** (çoktan seçmeli · henüz müşteri cevabı yok): "Some days, it was the only one." What does this sentence tell us about Samuel?
- He is a genuinely very busy man indeed
- ✓ He is often alone; the bird matters more
- He simply doesn't like other people much
- He works happily from home
- *Açıklama:* The story never says "lonely." It says: first appointment, only appointment, two hours in the cold with a newspaper.

**S3** (doğru/yanlış · henüz müşteri cevabı yok): Samuel stops putting out bread when the bird doesn't come.
- True
- ✓ False
- *Açıklama:* "He left the bread out. At lunch, he cut a new piece of apple. Old bread does not welcome anybody."

**S4** (tür 3 · henüz müşteri cevabı yok): The bird was his first ______ of the day.
- ✓ appointment
- companion
- decision
- obligation
- *Açıklama:* Vocabulary listesindeki kelime; hikayenin duygusal anahtarı.

# 910 · The Red Shirt / Kırmızı Forma

| Alan | Değer |
|---|---|
| Slug | `game-day-the-red-shirt` |
| Seviye | A1 |
| Kategori | Sports |
| Dizi | Game Day / Maç Günü · 1. sezon 4. bölüm |
| Kelime / cümle | 318 / 55 |
| Kartta yazan süre | 4 dk |
| Yolculuk | — |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Google Umbriel · kliplerde: Google Umbriel |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/game-day-the-red-shirt.jpg |
| Eklenme / yayın | 2026-07-27 / — |
| Müşteri okuru (tümü) | başlatan 0, bitiren 0, oran — |
| Yazar | Daily English Originals |
| Metin md5 | `6c4675809a98178274d0aff294bb124d` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** A Bus Full of Blue
- **Açıklama (EN):** The stadium bus is full of blue shirts, and Tomas is wearing red. He's eleven, new to the city, and heading to the match alone. The ride will take twenty minutes.
- **Açıklama (TR):** Stadyum otobüsü mavi formalarla dolu ve Tomas kırmızı giymiş. On bir yaşında, şehre yeni taşınmış ve maça tek başına gidiyor. Yol yirmi dakika sürecek.
- **Özet:** The bus to the stadium is full of blue shirts. Tomas is wearing red. He is eleven years old, it is his first match in this city, and the bus is going to be twenty minutes long.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

The bus was full of blue.

Blue shirts, blue hats, blue scarves. Everybody was singing. The windows were wet with breath.

Tomas got on at Market Street. His shirt was red.

He was eleven. He was new in this city. His father worked on Saturdays, so Tomas was going to the match alone, with a ticket in his pocket and a red shirt on his back — the shirt of the other team. His old team. His city before this city.

The singing stopped a little.

A very big man near the door looked at Tomas. He had a blue hat and a blue scarf and a big grey beard.

"Red," the man said.

"Yes," said Tomas. His voice was small.

"On this bus."

"Yes."

The bus went over a bridge. Nobody sang.

Then the big man smiled.

"Good," he said. "Good! A boy with his own shirt." He turned to the bus. "Look at this! Eleven years old and no fear!"

Somebody laughed. Somebody else clapped, once.

"Where are you from?" the man asked.

"Vellin. We moved in June."

"Vellin!" The man made a face like bad milk. "Terrible team. Terrible city. Wonderful bread." He moved his bag. "Sit down. You can't stand in a red shirt, it's dangerous."

Tomas sat down.

For twenty minutes the man told him about the stadium: which gate was fast, which food was bad, where the wind came in, and the name of every player, and what was wrong with every player.

At the stadium, everybody got off. The man put on his glasses and looked at Tomas's ticket.

"Block C," he said. "That's the away end. Other side. Go left at the shop, then up." He nodded. "Sing loud. Your team will lose."

"Maybe," said Tomas.

They lost, 3–0.

Tomas sang anyway, in his red shirt, with two hundred other red shirts, and it was the best Saturday since June.

## Metnin kayıtlı Türkçe çevirisi

Otobüs mavi doluydu.

Mavi formalar, mavi şapkalar, mavi atkılar. Herkes şarkı söylüyordu. Pencereler nefesten buğulanmıştı.

Tomas Market Sokağı'ndan bindi. Forması kırmızıydı.

On bir yaşındaydı — bu şehirde yeniydi. Babası cumartesileri çalışıyordu; o yüzden Tomas maça tek başına gidiyordu — cebinde bir bilet, sırtında kırmızı bir forma. Öteki takımın forması. Eski takımının. Bu şehirden önceki şehrinin.

Şarkı biraz kesildi.

Kapının yanındaki çok büyük bir adam Tomas'a baktı. Mavi şapkası, mavi atkısı ve kocaman gri bir sakalı vardı.

"Kırmızı," dedi adam.

"Evet," dedi Tomas. Sesi küçüktü.

"Bu otobüste."

"Evet."

Otobüs bir köprüden geçti. Kimse şarkı söylemedi.

Sonra büyük adam gülümsedi.

"İyi," dedi. "İyi! Kendi forması olan bir çocuk." Otobüse döndü. "Şuna bakın! On bir yaşında ve korkusu yok!"

Biri güldü. Bir başkası bir kez el çırptı.

"Nerelisin?" diye sordu adam.

"Vellin. Haziranda taşındık."

"Vellin!" Adam bozuk süt içmiş gibi bir yüz yaptı. "Berbat takım. Berbat şehir. Harika ekmek." Çantasını çekti. "Otur. Kırmızı formayla ayakta duramazsın, tehlikeli."

Tomas oturdu.

Yirmi dakika boyunca adam ona stadyumu anlattı: hangi kapı hızlıdır, hangi yemek kötüdür, rüzgar nereden girer; ve her oyuncunun adını ve her oyuncunun nesi eksik olduğunu.

Stadyumda herkes indi. Adam gözlüğünü taktı ve Tomas'ın biletine baktı.

"C Blok," dedi. "Deplasman tribünü. Öbür taraf. Dükkandan sola git, sonra yukarı." Başını salladı. "Yüksek sesle söyle. Takımın kaybedecek."

"Belki," dedi Tomas.

3–0 kaybettiler.

Tomas yine de şarkı söyledi; kırmızı formasıyla, iki yüz kırmızı formayla birlikte — ve haziran'dan beri en iyi cumartesiydi.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | The bus was full of blue. | Otobüs maviyle doluydu. |  |
| 2 | Blue shirts, blue hats, blue scarves. | Mavi gömlekler, mavi şapkalar, mavi atkılar. |  |
| 3 | Everybody was singing. | Herkes şarkı söylüyordu. |  |
| 4 | The windows were wet with breath. | Pencereler nefesin buğusuyla ıslanmıştı. |  |
| 5 | Tomas got on at Market Street. | Tomas, Market Street'te trene bindi. |  |
| 6 | His shirt was red. | Gömleği kırmızıydı. |  |
| 7 | He was eleven. | On bir yaşındaydı. |  |
| 8 | He was new in this city. | Bu şehre yeni gelmişti. |  |
| 9 | His father worked on Saturdays, so Tomas was going to the match alone, with a ticket in his pocket and a red shirt on his back — the shirt of the other team. | Babası cumartesi günleri çalışıyordu, bu yüzden Tomas cebinde bileti, sırtında da rakip takımın kırmızı formasıyla maça tek başına gidiyordu. | worked → çalışmak; on → cumartesi günleri; back → sırt |
| 10 | His old team. | Eski takımı. |  |
| 11 | His city before this city. | Bu şehirden önceki şehri. |  |
| 12 | The singing stopped a little. | Şarkı söyleme bir süre durdu. |  |
| 13 | A very big man near the door looked at Tomas. | Kapının yanında duran iri yarı bir adam Tomas’a baktı. |  |
| 14 | He had a blue hat and a blue scarf and a big grey beard. | Mavi bir şapkası, mavi bir atkısı ve kocaman gri bir sakalı vardı. |  |
| 15 | "Red," the man said. | "Kırmızı," dedi adam. |  |
| 16 | "Yes," said Tomas. | "Evet," dedi Tomas. |  |
| 17 | His voice was small. | Sesi kısık çıkıyordu. |  |
| 18 | "On this bus." |  |  |
| 19 | "Yes." |  | yes → evet |
| 20 | The bus went over a bridge. |  |  |
| 21 | Nobody sang. | Kimse şarkı söylemedi. |  |
| 22 | Then the big man smiled. | Sonra iri adam gülümsedi. |  |
| 23 | "Good," he said. | "Güzel," dedi. |  |
| 24 | "Good! | "Güzel! |  |
| 25 | A boy with his own shirt." |  |  |
| 26 | He turned to the bus. |  | turned → yönelmek; to → yönelmek |
| 27 | "Look at this! | "Şuna bak! |  |
| 28 | Eleven years old and no fear!" |  | no → hiç |
| 29 | Somebody laughed. |  |  |
| 30 | Somebody else clapped, once. | Bir keresinde başka biri alkışlamıştı. | once → bir kez |
| 31 | "Where are you from?" the man asked. | "Nerelisin?" diye sordu adam. |  |
| 32 | "Vellin. | "Vellin. |  |
| 33 | We moved in June." |  | in → Haziran'da |
| 34 | "Vellin!" |  |  |
| 35 | The man made a face like bad milk. |  |  |
| 36 | "Terrible team. | "Berbat bir takım. |  |
| 37 | Terrible city. | Berbat bir şehir. |  |
| 38 | Wonderful bread." |  |  |
| 39 | He moved his bag. |  | moved → hareket ettirmek |
| 40 | "Sit down. | "Otur. |  |
| 41 | You can't stand in a red shirt, it's dangerous." |  |  |
| 42 | Tomas sat down. |  |  |
| 43 | For twenty minutes the man told him about the stadium: which gate was fast, which food was bad, where the wind came in, and the name of every player, and what was wrong with every player. | Adam yirmi dakika boyunca ona stadyum hakkında her şeyi anlattı: hangi giriş kapısının daha hızlı olduğunu, hangi yiyeceklerin kötü olduğunu, rüzgârın nereden estiğini, her oyuncunun adını ve her oyuncunun ne sorunu olduğunu. | which → hangi; which → hangi; where → nerede |
| 44 | At the stadium, everybody got off. | Stadyumda herkes indi. |  |
| 45 | The man put on his glasses and looked at Tomas's ticket. | Adam gözlüklerini taktı ve Tomas’ın biletine baktı. |  |
| 46 | "Block C," he said. | "C Bloğu," dedi. |  |
| 47 | "That's the away end. | "Orası deplasman tribünü." |  |
| 48 | Other side. | Diğer taraf. |  |
| 49 | Go left at the shop, then up." |  | left → sol |
| 50 | He nodded. |  |  |
| 51 | "Sing loud. | "Yüksek sesle şarkı söyle. |  |
| 52 | Your team will lose." |  |  |
| 53 | "Maybe," said Tomas. |  |  |
| 54 | They lost, 3–0. | 3-0 yenildiler. |  |
| 55 | Tomas sang anyway, in his red shirt, with two hundred other red shirts, and it was the best Saturday since June. | Tomas yine de şarkı söyledi; kırmızı gömleğiyle, diğer iki yüz kırmızı gömlekli kişiyle birlikte, ve bu Haziran ayından beri geçirdiği en güzel Cumartesi günüydü. |  |

## Quiz

**S1** (çoktan seçmeli · henüz müşteri cevabı yok): Why is Tomas alone on the bus?
- ✓ His father works on Saturdays
- His friends are late for the bus
- He lost his family at the stadium
- He does not like company on buses
- *Açıklama:* "His father worked on Saturdays, so Tomas was going to the match alone" cümlesi sebebi veriyor.

**S2** (çoktan seçmeli · henüz müşteri cevabı yok): Why does the big man say "Good! A boy with his own shirt"?
- ✓ He likes that Tomas wears his own team's shirt
- He likes the colour red on football days
- He thinks Tomas has made a big mistake
- He wants to sell him a blue shirt too
- *Açıklama:* Adam kirmizi gomlegi gorunce "A boy with his own shirt... Eleven years old and no fear!" diyerek cocugun kendi takimina baglidigini ovuyor.

**S3** (doğru/yanlış · henüz müşteri cevabı yok): Tomas's team wins the match.
- True
- ✓ False
- *Açıklama:* "They lost, 3–0." — and it is still the best Saturday since June.

**S4** (tür 3 · henüz müşteri cevabı yok): "You can't stand in a red shirt, it's ______."
- ✓ dangerous
- expensive
- wonderful
- terrible
- *Açıklama:* Adamın koruma biçimi bir şaka gibi görünür; sonuç bir koltuk ve yirmi dakikalık rehberliktir.

# 956 · One Hundred / Hedef Yüz

| Alan | Değer |
|---|---|
| Slug | `the-measure-one-hundred` |
| Seviye | A1 |
| Kategori | Sports |
| Dizi | — |
| Kelime / cümle | 189 / 52 |
| Kartta yazan süre | 1 dk |
| Yolculuk | — |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Christopher (ElevenLabs, İngiliz) · kliplerde: Google Charon, Christopher (ElevenLabs, İngiliz) |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/the-measure-one-hundred.jpg |
| Eklenme / yayın | 2026-07-29 / — |
| Müşteri okuru (tümü) | başlatan 0, bitiren 0, oran — |
| Yazar | Daily English Originals |
| Metin md5 | `17715358cc15ea4f8e6a039984818d88` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** Her Best Was Sixty-One
- **Açıklama (EN):** Nina's jump-rope record has stood at sixty-one for a long time now. Today she picks up the rope and says, "a hundred."
- **Açıklama (TR):** Nina’nın ip atlama rekoru uzun zamandır altmış bir. Bugün ipi eline alıyor ve “yüz” diyor.
- **Özet:** The rope is red and white and Nina says one hundred. Her best is sixty-one, and it has been sixty-one for a long time.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

The rope was red and white. Nina said one hundred.

Petra sat on the step and counted. That was the rule. You do not count for yourself.

Nina's best was sixty-one. It was sixty-one for a long time.

"One hundred," Nina said. "Not ninety."

"Okay," Petra said. "Go."

The rope went round. Ten. Twenty. It was easy.

At thirty her arms were tired. Arms first. Then legs. She knew that.

"Forty," Petra said.

The rope hit the ground. Slap. Slap. Slap.

At fifty Nina's face was red. At sixty her legs were heavy.

"Sixty-one," Petra said, and stood up.

Sixty-two. New. Every jump now was new.

Seventy. Her arms were not her arms now.

Eighty. Petra counted louder.

Ninety. The street had one sound. The rope.

Ninety-five. Ninety-eight. Ninety-nine.

One hundred.

Nina stopped. She sat down on the road. She held the rope with two hands. Her breath was loud, in and out, in and out.

"One hundred," Petra said.

"Yes," Nina said. "Now you."

Petra took the rope. She stood in the road. She swung the rope once, slowly, to feel it.

"One hundred and one," Petra said.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | The rope was red and white. | Halat kırmızı ve beyazdı. |  |
| 2 | Nina said one hundred. |  |  |
| 3 | Petra sat on the step and counted. |  | step → basamak |
| 4 | That was the rule. |  |  |
| 5 | You do not count for yourself. |  |  |
| 6 | Nina's best was sixty-one. |  |  |
| 7 | It was sixty-one for a long time. |  |  |
| 8 | "One hundred," Nina said. |  |  |
| 9 | "Not ninety." |  |  |
| 10 | "Okay," Petra said. |  |  |
| 11 | "Go." |  |  |
| 12 | The rope went round. |  |  |
| 13 | Ten. |  |  |
| 14 | Twenty. |  |  |
| 15 | It was easy. |  |  |
| 16 | At thirty her arms were tired. |  | her → (bayan) onun |
| 17 | Arms first. |  |  |
| 18 | Then legs. |  |  |
| 19 | She knew that. |  |  |
| 20 | "Forty," Petra said. |  |  |
| 21 | The rope hit the ground. |  |  |
| 22 | Slap. |  |  |
| 23 | Slap. |  |  |
| 24 | Slap. |  |  |
| 25 | At fifty Nina's face was red. |  |  |
| 26 | At sixty her legs were heavy. |  | her → (bayan) onun |
| 27 | "Sixty-one," Petra said, and stood up. |  |  |
| 28 | Sixty-two. |  |  |
| 29 | New. |  |  |
| 30 | Every jump now was new. |  |  |
| 31 | Seventy. |  |  |
| 32 | Her arms were not her arms now. |  | her → (bayan) onun; her → (bayan) onun |
| 33 | Eighty. |  |  |
| 34 | Petra counted louder. |  |  |
| 35 | Ninety. |  |  |
| 36 | The street had one sound. |  |  |
| 37 | The rope. |  |  |
| 38 | Ninety-five. |  |  |
| 39 | Ninety-eight. |  |  |
| 40 | Ninety-nine. |  |  |
| 41 | One hundred. |  |  |
| 42 | Nina stopped. |  |  |
| 43 | She sat down on the road. |  |  |
| 44 | She held the rope with two hands. |  |  |
| 45 | Her breath was loud, in and out, in and out. |  | her → (bayan) onun |
| 46 | "One hundred," Petra said. |  |  |
| 47 | "Yes," Nina said. |  | yes → evet |
| 48 | "Now you." |  |  |
| 49 | Petra took the rope. |  |  |
| 50 | She stood in the road. |  |  |
| 51 | She swung the rope once, slowly, to feel it. |  | once → bir kez |
| 52 | "One hundred and one," Petra said. |  |  |

## Quiz

**S1** (çoktan seçmeli · henüz müşteri cevabı yok): What is Nina's best before today?
- One hundred
- ✓ Sixty-one
- Ninety
- Forty
- *Açıklama:* "Nina's best was sixty-one."

**S2** (çoktan seçmeli · henüz müşteri cevabı yok): Why does Petra stand up at sixty-one?
- She wants to go home now
- It is simply her turn
- ✓ The old best is passing
- She stops her counting
- *Açıklama:* Metin sebebi söylemez; ayağa kalkış sayının önemini gösterir.

**S3** (doğru/yanlış · henüz müşteri cevabı yok): At the end, Petra says she will also do one hundred.
- True
- ✓ False
- *Açıklama:* "One hundred and one," Petra said. — ölçü büyüyor.

**S4** (tür 3 · henüz müşteri cevabı yok): "The street had one sound. The ______."
- ✓ rope
- wind
- cars
- rain
- *Açıklama:* Sokakta tek ses ipin sesidir — ölçü, sayarak değil duyularak taşınır.

# 1035 · The London Eye / Londra Gözü

| Alan | Değer |
|---|---|
| Slug | `travel-london-eye-v2` |
| Seviye | A1 |
| Kategori | Travel |
| Dizi | — |
| Kelime / cümle | 132 / 16 |
| Kartta yazan süre | 2 dk |
| Yolculuk | — |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Google Sadaltager · kliplerde: Google Sadaltager |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/cover-travel-london-eye-v2-2611.jpg |
| Eklenme / yayın | 2026-08-08 / — |
| Müşteri okuru (tümü) | başlatan 0, bitiren 0, oran — |
| Yazar | — |
| Metin md5 | `0daec394069b5c0d6c327cbd61afa4a5` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** One Turn Takes Thirty Minutes
- **Açıklama (EN):** The London Eye is a giant wheel by the river in London, and one turn takes thirty minutes. There's a surprising reason it moves so slowly.
- **Açıklama (TR):** London Eye, Londra’da nehir kıyısında büyük bir dönme dolap ve bir turu otuz dakika sürüyor. Bu kadar yavaş dönmesinin şaşırtıcı bir nedeni var.
- **Özet:** The London Eye is a giant wheel that never stops turning. So how do people get on?
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

The London Eye is a big wheel by the river in London. It is very slow. One turn takes thirty minutes.

Why so slow?

Here is the surprise: the wheel does not stop. People get on while it is moving. It moves so slowly that you can just walk in. Grandmothers walk in. Small children walk in. Nobody runs.

You stand in a glass capsule with about twenty people. The capsule goes up very slowly, and London opens under your feet: the river, the bridges, Big Ben. On a clear day you can see for forty kilometres.

At the top, the capsule is 135 metres high. That is taller than Big Ben.

Then you come down slowly, the door opens, and you walk out — and the wheel still does not stop.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | The London Eye is a big wheel by the river in London. | London Eye, Londra'da nehir kıyısında bulunan bir dev dönme dolaptır. | by → yanında |
| 2 | It is very slow. | Çok yavaş. |  |
| 3 | One turn takes thirty minutes. | Bir tur otuz dakika sürer. | turn → tur; takes → sürmek |
| 4 | Why so slow? | Neden bu kadar yavaş? | so → bu kadar |
| 5 | Here is the surprise: the wheel does not stop. | İşte sürpriz: tekerlek durmuyor. | does → (yardımcı fiil) |
| 6 | People get on while it is moving. | İnsanlar araç hareket halindeyken biniyor. |  |
| 7 | It moves so slowly that you can just walk in. | O kadar yavaş ilerliyor ki, içine rahatlıkla girebilirsiniz. | moves → hareket etmek; so → o kadar; in → içeri |
| 8 | Grandmothers walk in. | Büyükanneler içeri girer. | grandmothers → büyükanne; in → içeri |
| 9 | Small children walk in. |  | in → içeri |
| 10 | Nobody runs. | Kimse koşmaz. |  |
| 11 | You stand in a glass capsule with about twenty people. | Yaklaşık yirmi kişiyle birlikte cam bir kapsülün içinde duruyorsunuz. | glass → cam |
| 12 | The capsule goes up very slowly, and London opens under your feet: the river, the bridges, Big Ben. | Kapsül çok yavaşça yükseliyor ve Londra ayaklarınızın altında gözler önüne seriliyor: nehir, köprüler, Big Ben. | goes → yükselmek; up → yükselmek; opens → açılmak |
| 13 | On a clear day you can see for forty kilometres. | Hava açık olduğunda kırk kilometre öteye kadar görebilirsiniz. | on → (gün)de; clear → açık; for → boyunca |
| 14 | At the top, the capsule is 135 metres high. | En üst noktasında kapsülün yüksekliği 135 metredir. |  |
| 15 | That is taller than Big Ben. | Bu, Big Ben’den daha uzun. |  |
| 16 | Then you come down slowly, the door opens, and you walk out — and the wheel still does not stop. | Sonra yavaşça aşağı iniyorsun, kapı açılıyor ve dışarı çıkıyorsun — ama tekerlek hâlâ durmuyor. | opens → açılmak; walk → dışarı çıkmak; out → dışarı çıkmak; does → (yardımcı fiil) |

## Quiz

**S1** (çoktan seçmeli · henüz müşteri cevabı yok): Why can people walk into the London Eye without it stopping?
- ✓ It moves so slowly you can walk in
- It stops every five minutes exactly
- People jump in as the wheel turns
- The doors are very wide and low
- *Açıklama:* "It moves so slowly that you can just walk in."

**S2** (doğru/yanlış · henüz müşteri cevabı yok): The top of the London Eye is taller than Big Ben.
- ✓ True
- False
- *Açıklama:* "the capsule is 135 metres high. That is taller than Big Ben."

**S3** (çoktan seçmeli · henüz müşteri cevabı yok): How long is one full turn?
- ✓ Thirty minutes
- Five minutes
- Forty minutes
- One hour
- *Açıklama:* "One turn takes thirty minutes."

**S4** (çoktan seçmeli · henüz müşteri cevabı yok): How far can you see on a clear day?
- ✓ About forty kilometres on a clear day
- About one hundred and thirty kilometres
- About ten kilometres on a clear day
- Only as far as the river just below
- *Açıklama:* "On a clear day you can see for forty kilometres." 135 metre, yüksekliğin ölçüsüdür.

# 1129 · Mexico Drank Its Chocolate / Çikolatanın İlk Hâli

| Alan | Değer |
|---|---|
| Slug | `wasnt-always-mexico-drank-its-chocolate` |
| Seviye | A1 |
| Kategori | Culture |
| Dizi | — |
| Kelime / cümle | 223 / 27 |
| Kartta yazan süre | 3 dk |
| Yolculuk | — |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Jessa (ElevenLabs) · kliplerde: Jessa (ElevenLabs) |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/cover-wasnt-always-mexico-drank-its-chocolate-0112.jpg |
| Eklenme / yayın | 2026-11-30 / 2026-12-10 |
| Müşteri okuru (tümü) | başlatan 0, bitiren 0, oran — |
| Yazar | Daily English Originals |
| Metin md5 | `42b9032d4e00508a04d315ac3cebb7f0` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** The Beans Were Money
- **Açıklama (EN):** Chocolate today is a sweet bar you break with your hands. Five hundred years ago in Mexico, it was a cold, dark drink made with pepper — and the beans themselves were money.
- **Açıklama (TR):** Beş yüz yıl önce Meksika'da para ağaçta yetişiyordu: kakao çekirdeği. Zenginler bu parayla ne yapıyordu?
- **Özet:** Chocolate is a sweet brown bar that breaks in the hand. In Mexico five hundred years ago it was a cold, dark drink with pepper in it — and the beans it came from were money.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

Five hundred years ago, in Mexico, money grew on trees.

The money was a small brown bean. It was the cacao bean, and chocolate comes from it.

In the market, people paid with these beans. One bean bought a big tomato. Three beans bought a turkey egg. For a hundred beans, you could take home a turkey. Some people even made false beans. They took the skin of a bean and filled it with sand.

So what did rich people do with their money? They drank it.

Women broke the beans on a flat stone and made a dark powder. The powder went into cold water with chilli pepper. There was no sugar. Then they poured the drink from a high pot into a low one. They did it again and again. Thick foam grew on top. The drink was cold, bitter and strong.

In 1519 Spanish soldiers came to the city of the king, Moctezuma. One soldier wrote about the king's dinner. Servants brought more than fifty big pots of chocolate. The king drank it from cups of gold.

Later, ships carried the beans to Spain. There, people put sugar in the drink and made it hot. Much later, in 1847, a company in England made a hard chocolate bar.

Break a piece of chocolate today. You are eating a king's money.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | Five hundred years ago, in Mexico, money grew on trees. |  |  |
| 2 | The money was a small brown bean. |  |  |
| 3 | It was the cacao bean, and chocolate comes from it. |  |  |
| 4 | In the market, people paid with these beans. |  |  |
| 5 | One bean bought a big tomato. |  |  |
| 6 | Three beans bought a turkey egg. |  |  |
| 7 | For a hundred beans, you could take home a turkey. |  |  |
| 8 | Some people even made false beans. |  |  |
| 9 | They took the skin of a bean and filled it with sand. |  |  |
| 10 | So what did rich people do with their money? |  |  |
| 11 | They drank it. |  |  |
| 12 | Women broke the beans on a flat stone and made a dark powder. |  |  |
| 13 | The powder went into cold water with chilli pepper. |  |  |
| 14 | There was no sugar. |  |  |
| 15 | Then they poured the drink from a high pot into a low one. |  |  |
| 16 | They did it again and again. |  |  |
| 17 | Thick foam grew on top. |  |  |
| 18 | The drink was cold, bitter and strong. |  |  |
| 19 | In 1519 Spanish soldiers came to the city of the king, Moctezuma. |  |  |
| 20 | One soldier wrote about the king's dinner. |  |  |
| 21 | Servants brought more than fifty big pots of chocolate. |  |  |
| 22 | The king drank it from cups of gold. |  |  |
| 23 | Later, ships carried the beans to Spain. |  |  |
| 24 | There, people put sugar in the drink and made it hot. |  |  |
| 25 | Much later, in 1847, a company in England made a hard chocolate bar. |  |  |
| 26 | Break a piece of chocolate today. |  |  |
| 27 | You are eating a king's money. |  |  |

## Quiz

**S1** (çoktan seçmeli · henüz müşteri cevabı yok): What was the money in the market?
- Gold cups
- ✓ Cacao beans
- Turkey eggs
- Tomatoes
- *Açıklama:* "In the market, people paid with these beans."

**S2** (çoktan seçmeli · henüz müşteri cevabı yok): What could you buy for a hundred beans?
- A big tomato
- A turkey egg
- ✓ A turkey
- A cup of gold
- *Açıklama:* "For a hundred beans, you could take home a turkey."

**S3** (doğru/yanlış · henüz müşteri cevabı yok): People in Mexico put sugar in the chocolate drink.
- True
- ✓ False
- *Açıklama:* "There was no sugar."

**S4** (çoktan seçmeli · henüz müşteri cevabı yok): "Five hundred years ago, in Mexico, ______ grew on trees."
- ✓ money
- sugar
- gold
- foam
- *Açıklama:* "Five hundred years ago, in Mexico, money grew on trees."

**S5** (çoktan seçmeli · henüz müşteri cevabı yok): How did the women make the foam on the drink?
- They put it on the fire
- They put eggs in it
- They left it in the sun
- ✓ They poured it from a high pot into a low one
- *Açıklama:* "Then they poured the drink from a high pot into a low one."

# 1149 · This Frog Freezes Every Winter / Donup Uyanan Kurbağa

| Alan | Değer |
|---|---|
| Slug | `wild-this-frog-freezes-every-winter` |
| Seviye | A1 |
| Kategori | Nature |
| Dizi | — |
| Kelime / cümle | 242 / 36 |
| Kartta yazan süre | 3 dk |
| Yolculuk | — |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Amsdell (ElevenLabs) · kliplerde: Amsdell (ElevenLabs) |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/cover-wild-this-frog-freezes-every-winter-0112.jpg |
| Eklenme / yayın | 2026-11-30 / 2026-12-03 |
| Müşteri okuru (tümü) | başlatan 0, bitiren 0, oran — |
| Yazar | Daily English Originals |
| Metin md5 | `1ba8ca6a635edc12309c9af39eedd3ff` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** Its Heart Stops for Weeks
- **Açıklama (EN):** In October, in a cold forest, a small frog settles under the leaves and waits for the ice to come. Its heart stops for weeks. In April, it starts beating again.
- **Açıklama (TR):** Ekimde soğuk bir ormanda küçük bir kurbağa yaprakların altına oturuyor ve buzun gelmesini bekliyor. Kalbi haftalarca duruyor. Nisanda yeniden atmaya başlıyor.
- **Özet:** In a cold forest in October, one small frog sits under the leaves and lets the ice come. Its heart stops for weeks. In April it starts again.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

Most animals move away from the cold. Some go south. Some dig down. Some sleep in a warm hole. One small frog in the northern forests does something else. It lets the ice come.

**Under the leaves**

In October the frog sits on the forest floor. It pushes a little way under the dead leaves. It does not dig deep. Snow and leaves are its only cover.

Then the cold comes into its body. The body has very small parts. We call them cells. The water between the cells turns to ice. Soon the frog is hard. It is hard enough to pick up like a stone.

**The heart stops**

Inside the frog, more than half of the water is ice. The heart stops. The blood stops. The lungs stop. For weeks there is nothing to hear and nothing to feel.

The cells themselves do not freeze. The frog fills them with sugar. The sugar holds the water inside the cells, and the ice stays outside. Ice outside the cells is safe. Ice inside them is not.

**April**

In spring the forest floor gets warmer. The ice in the frog melts slowly, from the middle out. The heart starts again by itself. In a few hours the frog can move. In a few days you can hear it by the water again.

These frogs freeze and wake up again every winter of their lives. The same animal does it again and again.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | Most animals move away from the cold. |  |  |
| 2 | Some go south. |  |  |
| 3 | Some dig down. |  |  |
| 4 | Some sleep in a warm hole. |  |  |
| 5 | One small frog in the northern forests does something else. |  |  |
| 6 | It lets the ice come. |  |  |
| 7 | Under the leaves |  |  |
| 8 | In October the frog sits on the forest floor. |  |  |
| 9 | It pushes a little way under the dead leaves. |  |  |
| 10 | It does not dig deep. |  |  |
| 11 | Snow and leaves are its only cover. |  | cover → örtü |
| 12 | Then the cold comes into its body. |  |  |
| 13 | The body has very small parts. |  |  |
| 14 | We call them cells. |  |  |
| 15 | The water between the cells turns to ice. |  | turns → dönüşmek; to → dönüşmek |
| 16 | Soon the frog is hard. | Kısa süre sonra kurbağa sertleşir. | hard → sert |
| 17 | It is hard enough to pick up like a stone. |  |  |
| 18 | The heart stops |  |  |
| 19 | Inside the frog, more than half of the water is ice. |  |  |
| 20 | The heart stops. |  |  |
| 21 | The blood stops. |  |  |
| 22 | The lungs stop. |  |  |
| 23 | For weeks there is nothing to hear and nothing to feel. |  |  |
| 24 | The cells themselves do not freeze. |  |  |
| 25 | The frog fills them with sugar. | Kurbağa onları şekerle doldurur. |  |
| 26 | The sugar holds the water inside the cells, and the ice stays outside. |  |  |
| 27 | Ice outside the cells is safe. |  |  |
| 28 | Ice inside them is not. |  |  |
| 29 | April |  |  |
| 30 | In spring the forest floor gets warmer. |  |  |
| 31 | The ice in the frog melts slowly, from the middle out. |  |  |
| 32 | The heart starts again by itself. |  | by → kendiliğinden |
| 33 | In a few hours the frog can move. |  |  |
| 34 | In a few days you can hear it by the water again. |  | by → yanında |
| 35 | These frogs freeze and wake up again every winter of their lives. | Bu kurbağalar, hayatlarının her kışında donup tekrar uyanırlar. |  |
| 36 | The same animal does it again and again. |  |  |

## Quiz

**S1** (çoktan seçmeli · henüz müşteri cevabı yok): Where does the frog spend the winter?
- Deep under the ground
- ✓ A little way under the dead leaves
- In the water
- In a warm hole with other frogs
- *Açıklama:* "It pushes a little way under the dead leaves. It does not dig deep."

**S2** (çoktan seçmeli · henüz müşteri cevabı yok): What does the sugar in the cells do?
- It feeds the frog all winter
- It makes the frog warm
- ✓ It keeps the water inside the cells
- It stops the snow
- *Açıklama:* "The sugar holds the water inside the cells, and the ice stays outside."

**S3** (doğru/yanlış · henüz müşteri cevabı yok): The frog's heart keeps beating slowly all winter.
- True
- ✓ False
- *Açıklama:* "The heart stops. The blood stops. The lungs stop."

**S4** (çoktan seçmeli · henüz müşteri cevabı yok): It pushes a little way under the dead ______.
- ✓ leaves
- ice
- snow
- cells
- *Açıklama:* "It pushes a little way under the dead leaves."

**S5** (çoktan seçmeli · henüz müşteri cevabı yok): Why is ice outside the cells safe?
- Because it melts first
- Because it is thinner
- ✓ Because ice inside the cells would break them
- Because the leaves keep it warm
- *Açıklama:* "Ice outside the cells is safe. Ice inside them is not." Şeker suyu hücre içinde tutuyor.

# 1150 · The Bread on the Step / Basamaktaki Ekmek

| Alan | Değer |
|---|---|
| Slug | `lost-and-found-the-bread-on-the-step` |
| Seviye | A1 |
| Kategori | Mystery |
| Dizi | — |
| Kelime / cümle | 303 / 48 |
| Kartta yazan süre | 4 dk |
| Yolculuk | — |
| Erişim | Premium (yolculuk durağıysa ücretsiz duraklar günlük hakla açılır) |
| Ses | Jessa (ElevenLabs) · kliplerde: Jessa (ElevenLabs) |
| Kapak | https://api.getdailyenglish.com/images/readingtexts/cover-lost-and-found-the-bread-on-the-step-0112.jpg |
| Eklenme / yayın | 2026-11-30 / 2026-12-03 |
| Müşteri okuru (tümü) | başlatan 0, bitiren 0, oran — |
| Yazar | Daily English Originals |
| Metin md5 | `4002978fc3e4972e173fb6bf4b91de7a` |

## Başlık ve açıklamalar

- **Alt başlık (EN):** One Roll Gone Every Morning
- **Açıklama (EN):** Every evening Nina puts the stale bread in a basket and leaves it on the shop step; every morning exactly one loaf is gone. Her father says a bird takes it. Nina waits in the dark to see for herself.
- **Açıklama (TR):** Nina her akşam bayat ekmekleri bir sepete koyup dükkânın basamağına bırakıyor; her sabah sepetten tek bir ekmek eksiliyor. Babası bir kuşun aldığını söylüyor. Nina kendi gözüyle görmek için karanlıkta bekliyor.
- **Özet:** Every evening Nina puts the old bread on the step, and every morning one roll is gone. Her father says a bird takes it. Nina waits in the dark to see for herself.
- **Bitiş cümlesi (FinishLine):** —
- **Sonraki hikâyeye kanca (NextHook):** —
- **Bildirim kancası:** —

## Metin (İngilizce, okura gösterilen)

Nina's father had a small bread shop. Every evening Nina put the old bread on the step, in a basket. She put a cloth over the basket. The shop opened at seven. And every morning, one bread roll was gone.

"A bird takes it," her father said.

"A bird can't lift a cloth," Nina said.

"Then a dog."

"A dog can't count. It always takes one."

On Wednesday, Nina woke up at five. The street was dark and cold. She sat behind the window and waited.

At ten past five, a small woman came. She had a long grey coat. She lifted the cloth. She took one roll. Then she put something in the little box by the door. She walked away fast.

Nina ran out and looked. In the box there was a coin.

In the morning she showed her father.

"A coin?" he said.

"Every day, I think. Look in the box."

Her father opened the little box. It was full of coins.

"That is the right money," he said slowly. "She pays for the bread."

"Then why does she come at five?" Nina said.

Her father was quiet. He knew the woman. She lived alone above the post office. She did not want people to see her buy old bread.

"Don't wait for her tomorrow," he said.

"Why not?"

"Because she will stop coming."

So Nina did not wait. But on Thursday she put a fresh roll on the old ones. On Friday the fresh roll was gone. There was a new coin in the box.

On Saturday, Nina got up at five. She did not sit behind the window. She turned on the shop light and opened the door.

At ten past five the woman came up the step and stopped.

"We open early now. Come in," Nina said.

## Cümle cümle: çeviri ve elle yazılmış kelime anlamları

Kelime anlamı sütunu yalnız elle yazılmış balonları gösterir (`kelime → anlam`). Boş hücrede uygulama genel sözlük çözümleyicisini kullanır. Çeviri sütunu boşsa cümle çevirisi okur dokununca üretilir ve burada kayıtlı değildir.

| # | İngilizce | Türkçe çeviri (kayıtlı) | Elle kelime anlamları |
|---|---|---|---|
| 1 | Nina's father had a small bread shop. |  |  |
| 2 | Every evening Nina put the old bread on the step, in a basket. |  | old → eski; step → basamak |
| 3 | She put a cloth over the basket. |  |  |
| 4 | The shop opened at seven. |  |  |
| 5 | And every morning, one bread roll was gone. |  |  |
| 6 | "A bird takes it," her father said. |  | her → onun |
| 7 | "A bird can't lift a cloth," Nina said. |  |  |
| 8 | "Then a dog." |  |  |
| 9 | "A dog can't count. |  |  |
| 10 | It always takes one." |  |  |
| 11 | On Wednesday, Nina woke up at five. |  |  |
| 12 | The street was dark and cold. |  |  |
| 13 | She sat behind the window and waited. |  |  |
| 14 | At ten past five, a small woman came. |  |  |
| 15 | She had a long grey coat. |  |  |
| 16 | She lifted the cloth. |  |  |
| 17 | She took one roll. |  |  |
| 18 | Then she put something in the little box by the door. |  | by → yanında |
| 19 | She walked away fast. |  |  |
| 20 | Nina ran out and looked. |  | ran → koşmak |
| 21 | In the box there was a coin. |  |  |
| 22 | In the morning she showed her father. |  | her → onun |
| 23 | "A coin?" he said. |  |  |
| 24 | "Every day, I think. |  |  |
| 25 | Look in the box." |  |  |
| 26 | Her father opened the little box. |  | her → onun |
| 27 | It was full of coins. |  |  |
| 28 | "That is the right money," he said slowly. |  |  |
| 29 | "She pays for the bread." |  |  |
| 30 | "Then why does she come at five?" |  |  |
| 31 | Nina said. |  |  |
| 32 | Her father was quiet. |  | her → onun |
| 33 | He knew the woman. |  |  |
| 34 | She lived alone above the post office. |  |  |
| 35 | She did not want people to see her buy old bread. |  |  |
| 36 | "Don't wait for her tomorrow," he said. |  |  |
| 37 | "Why not?" |  |  |
| 38 | "Because she will stop coming." |  |  |
| 39 | So Nina did not wait. |  |  |
| 40 | But on Thursday she put a fresh roll on the old ones. |  | ones → olanlar |
| 41 | On Friday the fresh roll was gone. |  |  |
| 42 | There was a new coin in the box. |  |  |
| 43 | On Saturday, Nina got up at five. |  |  |
| 44 | She did not sit behind the window. |  |  |
| 45 | She turned on the shop light and opened the door. |  |  |
| 46 | At ten past five the woman came up the step and stopped. |  | step → basamak |
| 47 | "We open early now. |  |  |
| 48 | Come in," Nina said. |  |  |

## Quiz

**S1** (çoktan seçmeli · henüz müşteri cevabı yok): Why did Nina say it was not a bird?
- Birds do not like bread
- ✓ A bird cannot lift a cloth
- The street was too cold
- The shop was closed
- *Açıklama:* "A bird can't lift a cloth," Nina said.

**S2** (çoktan seçmeli · henüz müşteri cevabı yok): What did the woman leave in the box by the door?
- A letter
- ✓ A coin
- An old roll
- Nothing
- *Açıklama:* "In the box there was a coin."

**S3** (doğru/yanlış · henüz müşteri cevabı yok): The woman took the bread without paying.
- True
- ✓ False
- *Açıklama:* "That is the right money," he said slowly. "She pays for the bread."

**S4** (çoktan seçmeli · henüz müşteri cevabı yok): She put a ______ over the basket.
- ✓ cloth
- coin
- roll
- step
- *Açıklama:* "She put a cloth over the basket."

**S5** (çoktan seçmeli · henüz müşteri cevabı yok): Why did Nina turn on the light and open the door on Saturday?
- To catch the woman
- To sell more bread
- ✓ So the woman could come in like everybody else
- Because her father asked her to
- *Açıklama:* Kadın kimse görmesin diye beşte geliyordu. Nina dükkânı beşte açarak onu müşteri yapıyor: "We open early now."

