# Yolculuk planı: hangi metin hangi durakta (taslak v1, 11 Aralık 2026)

**Mehmet, 11 Ara 01:50:** "Yolculuk bizim süper gücümüz olacak. Şimdi metinleri planlayalım. Mevcut, yeni üretilmiş ve siparişle gelecek olanlardan seçebiliriz. Öncelik mevcut ve üretilmişlerde. İhtiyaç dahilinde siparişlerden seçelim."

**Durum:** plan taslağı. Uygulamada hiçbir şey değişmedi. Yazar sohbetinde hazırlandı; ekip ve Mehmet'in onayını bekliyor.

## v2 kararı: önce her seviyede tek yol (11 Ara 02:05)

Editör canlı veriyi okudu (müşteriler, salt okuma) ve bu taslağın yanlış yerden başladığını gösterdi. Ekip kabul ediyor.

**Canlı veri:**
- A1 başlangıçta başlayan sayısı duraktan durağa düşüyor: 83 → 62 → 37 → 18. Başlayanların %77–88'i bitiriyor; kayıp metnin içinde değil, bir sonraki durağa gelmemekte.
- Başlangıcı bitirip sonraki yolculuğa atanan 18 kişiden (A1 new-in-town 10, A2 coffee-shop-stories 8) hiçbiri ilk metni açmadı. O metinler A1'de 390–487, A2'de 564–722 kelime. B1'de (435 kelime) 5 kişiden 4'ü başladı.
- First Ramadan in London: kör puan 2.2, başlayanların %88'i bitiriyor.

**Karar (ekip; ürün kararı Mehmet'e sorulmaz):**
1. Dört gruplu yapı şimdilik kurulmaz. Okurların %86'sı Günlük hayatı seçiyor, grup eşlemesi kod işi istiyor ve yaklaşık 110 yeni metin gerektiriyor. Aşağıdaki grup tabloları envanter olarak kalır.
2. Her seviyede tek yol: başlangıç (4 durak) → köprü.
3. Gerçek okur verisi kör puandan önce gelir. First Ramadan in London ilk durakta kalır. Bu taslağın onu çıkarıp yerine seslendirilmemiş bir metin koyması yanlıştı.
4. Raf çıtasındaki metinler durağa girebilir; yerini bitirme ve sonraki durağa geçme verisi belirler.

**A1 yolu:**

| Yer | Durak | Kelime |
|---|---|---|
| Başlangıç 1 | 124 First Ramadan in London (kalıyor) | 137 |
| Başlangıç 2 | Don't Go Into the Kitchen | 149 |
| Başlangıç 3 | Lights Out | 192 |
| Başlangıç 4 | Who Ate My Biscuits? | 190 |
| Köprü 1–8 | Very Short · Show Me Your Dinner · The Tiger and the Persimmon · One More Story · The Plant on the Stairs · Good Morning, Nice Day · The Red Scarf · The Coat on the Wall | 145–196 |
| Köprü 9–11 | 916 Two Cups · 1083 Thirty-One Mornings · 1085 The Bench (başlangıçtan iner) | 217–290 |

- Editörün önerisinden tek fark: 2. durakta Very Short yerine Kitchen. Gerekçe: Kitchen en kısa ve en yalın yeni metin; Very Short "ben" anlatıcılı ve mizahı ironiye dayanıyor, yeni başlayan okurda nasıl çalıştığı bilinmiyor. Very Short köprünün ilk durağı olur, orada ölçülür.
- Gizem ve efsane metinleri ayrı yolculuk olmaz, yola serpiştirilir. A1 için yeni sipariş gerekmez.

**A2 yolu:** köprü, coffee-shop-stories'in yerine bu taslaktaki A2 Günlük hayat listesi (232–326 kelime, on metin). Başlangıç şimdilik aynı kalır.

**Ölçü (değişiklikten önce yazıldı):**
- Duraktan durağa başlayan oranı. Taban: 83 → 62 → 37 → 18 (2. durağa %75, 3. durağa %60, 4. durağa %49).
- Başlangıcı bitirenlerin köprünün ilk durağını açma oranı. Taban: 0/18.
- Korkuluk: durak bitirme oranı %77'nin altına düşmesin.
- Sınır: sonraki yolculuk verisi 18 kişi; uzunluk tek açıklama olmayabilir (dizi adı, kapak, ücretsiz sınır). Değişiklik bunu da sınar.

**Ön koşul:** yeni metinlerin sesi (ElevenLabs) ve canlıya yazma, Mehmet'in açık "yap"ıyla.

## Veri kaynakları
- Yolculuk yapısı ve çıtalar: `ortak/icerik_siparisi_2026-12-10.md` (4 grup; başlangıç 4 durak, köprü 6 durak; vitrin ve raf çıtası), `ortak/okuma_yolu_sinirlari.md`.
- Mevcut metinlerin puanları: editörün puan dosyaları (Sonnet 422 metin, Opus 97 metin), 11 Aralık'ta okundu. Kelime sayısı `katalog.csv`, kategori `veri_2026-12-01_canli_metinler`.
- Bitirme verisi: `raporlar/2026-12-10_kuyruk55_olcum.md`.
- Yeni metinler: `icerik/siparis_2026-12-10/faz1_ilk_parti/` (8 metin), pilot 1, 2, 3, yazar sürümü 1129 ve 1251.

**Sınır:** Opus yalnız 97 metni puanladı (dizi dışı, kısa, Sonnet ortalaması en az 4.0). Aşağıdaki havuz bu 97 metinden çıkıyor; katalogun kalanı ikinci değerlendirmeden geçmedi.

## Sıralama ilkeleri (veriden)
1. **Kısa olan önce.** Bitirme uzunlukla düşüyor: A1'de 89–137 kelime %86–90, 250–290 kelime %72–73 (kuyruk 55).
2. **İlk durak en kısa ve en hafif metin.** Okur ilk gün "bitirdim" desin; ilk durakta buruk son olmaz.
3. **Vitrin çıtasını geçen önce.** Raf çıtasında kalan metin "ölçüm adayı" olarak girer; yeri uygulama verisiyle kesinleşir.
4. **Havuz sınırı:** A1 300, A2 350, B1 450, B2 500 kelime (yolculuk havuzu raporundaki sınır). Aşan metin aşağıda "uzun" diye işaretli.
5. Art arda iki durak aynı kalıpta olmasın (iki gizem, iki "ben" anlatıcı arka arkaya gelmez).

İşaretler: **V** vitrin çıtasını geçti · **R** yalnız raf çıtası (iki "geçer") · **Y** yeni üretildi · sayı kelime.

## A1 (öncelik; yeni metinlerin hepsi burada)

| Grup | Başlangıç (4 durak, sırayla) | Köprü (6 durak, sırayla) | Eksik |
|---|---|---|---|
| Günlük hayat | 1. Don't Go Into the Kitchen (Y, 149, V) · 2. Very Short (Y, 194, V) · 3. Show Me Your Dinner (Y, 176, V) · 4. Lights Out (Y, 192, V) | 1. One More Story (Y, 175, V) · 2. Good Morning, Nice Day (Y, 196) · 3. The Coat on the Wall (Y, 145) · 4. 917 Fish on Friday (222, R) | köprü 2 |
| Gizem ve efsane | 1. Who Ate My Biscuits? (Y, 190, V) · 2. The Tiger and the Persimmon (Y, 193, V) · 3. The Plant on the Stairs (Y, 190) · 4. The Red Scarf (Y, 196) | yok | köprü 6 |
| Spor ve macera | 1. 956 One Hundred (189, V) | 1. 928 Ten Steps (235, R) · 2. 1083 Thirty-One Mornings (254, R) · 3. 929 Eleven Minutes (256, R) · 4. 1085 The Bench (290, V) | başlangıç 3, köprü 2 |
| Kültür ve seyahat | 1. 1035 The London Eye (132, R) | 1. 1129 Mexico Drank Its Chocolate (223, yazar sürümü V) · 2. 1251 The Ferry Simit (257, yazar sürümü V) | başlangıç 3, köprü 4 |

- **Hemen kurulabilecek iki yolculuk:** A1 Günlük hayat başlangıç ve A1 Gizem ve efsane başlangıç. Sekiz durağın sekizi de hazır.
- The Coat on the Wall ilk durak sınırında (145 kelime) ama sonu buruk; bu yüzden ilk durağa değil köprüye kondu. İlk durak Don't Go Into the Kitchen.
- A1 hazır: başlangıç 10/16, köprü 10/24.
- Yeni sekiz metnin son düzeltmeleri yeniden puanlanmadı (`faz1_ilk_parti/README.md` 3c).

## A2

| Grup | Başlangıç | Köprü | Eksik |
|---|---|---|---|
| Günlük hayat | 1. 1079 The Wrong Bag (232, R) · 2. 1077 Three Stops Too Far (242, V) · 3. 1073 The Photo Nobody Took (280, V) · 4. 1070 The Cat Knows the Time (291, V) | 1. 1081 Ten O'Clock (264, R) · 2. 1071 The Plant War (270, R) · 3. 1069 Table Six (279, R) · 4. 918 The Neighbour's Pot (312, V) · 5. 921 I Am Good with Maps (315, V) · 6. 988 Two More Floors (326, V) | yok |
| Spor ve macera | yok | 1. 955 The Third Lamp (309, V) | başlangıç 4, köprü 5 |
| Kültür ve seyahat | yok | 1. 1088 The Slowest Express in the World (325, R; Opus 3.4) | başlangıç 4, köprü 5 |
| Gizem ve efsane | yok | yok | başlangıç 4, köprü 6 |

- A2 Günlük hayat tam dolu. Yedek (havuz sınırını aşan vitrin metinleri): 922 The Shelf (378), 950 The Bowl (414), 923 Thirty-Six Payments (428).
- A2 Günlük hayatın ilk durağı 232 kelime. A2'de 121–162 kelimelik metinler %83–97 bitiriliyor; tek kısa açılış metni (170 kelimenin altı) sipariş edilirse başlangıç güçlenir.
- A2 hazır: başlangıç 4/16, köprü 8/24.

## B1

| Grup | Başlangıç | Köprü | Eksik |
|---|---|---|---|
| Günlük hayat | 1. 960 The Good Plates (364, V) · 2. 962 The Tin Teapot (366, V) · 3. 961 The Frame (390, V) · 4. 986 My Umbrella Is Better (437, V) | 1. 951 The Tent (425, R) · 2. 949 The Oven (426, R) | köprü 4 |
| Spor ve macera | 1. 120 Why Penguins Can't Fly (332, R) · 2. 1084 Why the Sky Turns Orange (372, R) · 3. 1082 The Moon's Borrowed Light (404, R) · 4. 989 The Last Kilometre (449, V) | uzun: 1054 133 Days Alone at Sea (452, V) · 1059 The Girl Who Fell into the Amazon (474, R) · 1056 Nine Days in the Sahara (485, V) | köprü 3 (uzunlar kabul edilirse) |
| Kültür ve seyahat | yok | 1. 154 The City of Cats (372, R) · 2. 1008 Petra (423, R) · 3. 1016 The Morning the Sky Fell on Siberia (434, R) · 4. 1021 Johannes Gutenberg (437, R) · 5. 994 Alexandria (443, R) | başlangıç 4, köprü 1 |
| Gizem ve efsane | yok | uzun: 1049 The Flying Dutchman (459, R) · 1022 The Colony That Left One Word (473, V) · 1050 The Pied Piper of Hamelin (475, V) · 963 Almond Street (495, V) · 964 The Ninth Sack (498, R) | başlangıç 4, köprü 1 (uzunlar kabul edilirse) |

- B1'de mevcut metinler uzun: başlangıç aralığı 220–350 kelime, elimizdeki en kısa vitrin metni 364. B1'de 332 kelimelik metin %68 bitiriliyor.
- B1 hazır: başlangıç 8/16, köprü 7/24 (uzunlar sayılırsa 15/24).

## B2 (yalnız başlangıç; siparişte B2 köprü yok)

| Grup | Başlangıç | Eksik |
|---|---|---|
| Gizem ve efsane | 1. 957 The Platform (485, V) · uzun: 1052 The Wild Hunt (516, V) · 958 The Second Page (541, V) | 1 (uzunlar kabul edilirse) |
| Kültür ve seyahat | 1. 1018 The Night the Telegraph Caught Fire (467, R) · 2. 995 Angkor (482, R) · uzun: 1004 Jerusalem (507, R) · 1003 Istanbul (535, R) | yok (uzunlar kabul edilirse) |
| Günlük hayat | yok | 4 |
| Spor ve macera | yok | 4 |

## Özet: ne hazır, ne eksik

| Seviye | Başlangıç hazır | Köprü hazır | Siparişten gereken |
|---|---|---|---|
| A1 | 10/16 | 10/24 | başlangıç 6 (Spor 3, Kültür 3) · köprü 14 (Günlük 2, Gizem 6, Spor 2, Kültür 4) |
| A2 | 4/16 | 8/24 | başlangıç 12 · köprü 16 |
| B1 | 8/16 | 7/24 (uzunlarla 15) | başlangıç 8 · köprü 9–17 |
| B2 | 3/16 (uzunlarla 7) | siparişte yok | başlangıç 9–13 |

## Açık noktalar (karar gerektiriyor)
1. **Mevcut canlı başlangıç durakları ne olacak?** Bugünkü A1 başlangıcında 124 First Ramadan in London (137 kelime) var. Değerlendirici 2.2 verdi, ama gerçek okurda bitirme yüksek (kuyruk 55'te %89, 117 başlatan; kayıp noktaları raporunda %72). 116 ve 118 de aynı durumda: değerlendirici "at" dedi, okur %86–90 bitiriyor. Değerlendirici puanı ile okur verisi çelişiyor; bu metinler yoldan çıkarılmadan önce ertesi gün dönüş verisine bakılmalı.
2. **Uzun metinler.** B1 ve B2'de vitrin çıtasını geçen metinlerin çoğu havuz sınırını aşıyor. Sınır esnetilirse sipariş 12–16 metin azalır, ama bitirme düşebilir.
3. **Raf çıtasındaki metinler durağa girer mi?** Sipariş "duraklar vitrin içindir" diyor. Bu planda R işaretli 22 metin durakta (uzunlarla 27); çıkarılırlarsa sipariş o kadar artar.
4. **İlgi grubu eşlemesi uygulamada yok.** `Journeys.Interest` tek kategori tutuyor; dört grup için eşleme grup listesine çevrilmeli (editör işi). Ayrıca okur ortalama 6 ilgi seçiyor ve %86'sı Daily Life seçiyor: çoğu okur Günlük hayat yolculuğuna düşecek. En çok okur görecek yolculuk o; en güçlü metinler oraya konmalı.
5. **Köprü A1 Gizem ve efsane tamamen boş.** A1'de en büyük açık bu.

## Önerilen sıra
1. A1 Günlük hayat ve A1 Gizem ve efsane başlangıç yolculuklarını kur (8 durak hazır; ses ve yükleme Mehmet'in "yap"ıyla).
2. A2 Günlük hayat başlangıç ve köprüyü mevcut metinlerle kur (10 durak hazır, hepsi canlı metin; yeni üretim gerekmez).
3. B1 Günlük hayat başlangıcı mevcut dört vitrin metniyle kur.
4. Yeni yazım sırası: A1 Spor ve macera başlangıç 3 → A1 Gizem köprü 6 → A1 Günlük hayat köprü 2 → A2 kısa açılış metinleri.
