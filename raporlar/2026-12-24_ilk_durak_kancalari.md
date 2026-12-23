# İlk durak kancaları (24 Ara 2026)

Mehmet, 24 Ara: "ilk durak metinlerine kanca yazılsın, sonra 2. adıma geç." Dayanak: `raporlar/2026-12-24_bildirim_taban.md` (E1 denemesi 36 gönderimin 2'sinde çalıştı; kanca 7 metindeydi).

## Hangi metinler
Canlı `Journeys`/`JourneyStops`, etkin yolculuklar. Kancası olmayan başlangıç durakları ve seviye yolculuklarının 1. durağı (son 30 günde okumaya başlayan okur sayısıyla):

| Yolculuk | Durak | Id | Metin | Okur (30 gün) |
|---|---|---|---|---|
| starter-a2 | 2 | 1077 | Dokuz Yıl Sonra | 31 |
| starter-a2 | 3 | 1045 | Baba Yaga'nın Kulübesi | 52 |
| starter-b1 | 1 | 960 | Misafir Tabakları | 40 |
| starter-b1 | 2 | 962 | Çöp mü, Kutu mu? | 15 |
| starter-b1 | 3 | 961 | Kırk Yıllık Çerçeve | 15 |
| starter-b1 | 4 | 148 | İtalyanların Konuşma Aşkı | 8 |
| new-in-town | 1 | 829 | On İki Numaralı Kutu | 7 |
| coffee-shop-stories | 1 | 817 | Boş Sandalye | 13 |
| world-cities-b1 | 1 | 991 | Katman Katman Roma | 5 |

Zaten kancalı (listede ya da kodda): 1275, 1276, 1277, 1278, 1070, 1023, 916, 1083, 120. starter-a1'in dört durağının hepsi kancalı.

## Son metinler
| Id | Başlık | Gövde |
|---|---|---|
| 1077 | Otobüste eski bir yüz | Dokuz yıl konuşmadılar. Denis, Marco'nun otobüsüne bindi. |
| 1045 | Tavuk ayaklı kulübe | Vasilisa ateş almaya Baba Yaga'ya gidiyor. Kimse dönmez. |
| 960 | Kırk yıl kilitli dolap | Dora tabakları hak eden misafire saklıyor. Kim hak edecek? |
| 962 | Altmış yıllık çaydanlık | Yanık teneke çaydanlık ocakta. Kardeşi çöp, Lena kutu diyor. |
| 961 | Kırk yıllık aile şakası | Kimsenin sevmediği resmin camı çatladı. Çerçeveci durdu. |
| 148 | Yirmi dakikalık merhaba | Eller de konuşur: günlük hayatta yaklaşık 250 hareket var. |
| 829 | Kutunun üstünde: EV | Maya'nın on iki kutusu var. Birini kapının arkasına koydu. |
| 817 | Saat 8.15, sandalye boş | Howard her sabah bu saatte gelir. Emma kahvesini yaptı. |
| 991 | Roma'nın altında Roma | Metro kazan mühendisler birkaç metrede bir tarihe çarptı. |
Her cümle İngilizce metinden kontrol edildi; sonlar (SAMPLE, ikinci resim, nottaki cümle, kutunun içi) verilmedi.

## Turlarda elenenler
| Id | Elenen | Neden (kim) |
|---|---|---|
| 829 | "On iki kutudan on biri açıldı." | Yanlış: Maya kutuları taşıdı, açmadı (Paul, tur 1 öz kontrol) |
| 1077 | "Marco ile Denis dokuz yıldır küs." | "Küs" metinde yok; tartıştılar, sebebini bile hatırlamıyorlar (bağımsız göz) |
| 960 | "… Kim o?" | Kapı çalınınca sorulan soru gibi okunuyor (bağımsız göz) |
| 962 | "Çöp mü, kutu mu?" / "… Lena onu atacak mı?" | Başlık hikâye adının aynısı; atmak isteyen Lena değil kardeşi (bağımsız göz) |
| 961 | "Çerçeve resimden değerli" / "Cam kırıldı, çerçeveci arkasını açtı." | Başlık sondaki dönüşe çok yakın; cam kırılmadı, çatladı; "arkasını açtı" sonun hemen öncesi (bağımsız göz) |
| 148 | "… 250 el hareketi var." | Metin "yaklaşık 250" diyor (bağımsız göz) |
| 991 | "Metroyu kazanlar …" | "Kazananlar" gibi okunuyor (bağımsız göz) |

## İtirazlar
- Nassim: 1045 "Kimse dönmez" korku dili mi? Metindeki üvey annenin sözü, masalın kendisi; kabul edilmedi, metin kalır.
- Nassim: kanca sayısı 9 → 18; kol başına 300 gönderim yine 3 haftada dolmaz. Kabul: sonuç "hipotez" yazılır, dürüst sınır bu.

## En kötü ne olur, nasıl geri alınır
Kanca okurun beklediğinden farklı bir hikâye vaadi verirse dokunma artar, okuma artmaz. Ölçü 24 saatte okuma; kanca kodda metin kimliği + ad eşleşmesiyle durur, tek satır silinerek A metnine döner.
