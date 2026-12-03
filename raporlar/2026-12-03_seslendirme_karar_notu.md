# Karar notu: seslendirmeyi ElevenLabs'e taşıyalım mı?

**Kimden:** editör · **Tarih:** 3 Aralık 2026 · **Kime:** ekip ve Mehmet
**Ayrıntılı kaynak:** `raporlar/2026-12-01_elevenlabs_plan.md` (fiyatlar bölüm 1–4, bağlam ölçümü bölüm 6, ilk kör testler bölüm 7).

## Soru
Bugünkü Google seslerini (Chirp 3 HD) ElevenLabs'le değiştirmek, harcanacak paraya ve geliştirme zamanına değer mi? Değerse kuyruktaki öbür işlerin neresine girer?

## Neden önemli
- **Ses çoğu okuyucunun kullandığı bir özellik:** son 7 günde metin açan 102 kişinin 69'u (%68) en az bir cümle dinledi (`sentence_listened`). Sayı test hesaplarını da içeriyor, bu yüzden yaklaşık.
- Ses kalitesi bu yüzden okuyucuların çoğuna dokunuyor. Ama kaliteli sesin elde tutmaya etkisi ölçülmedi; bu bir hipotez.

## Şimdiye kadar bilinen
**Kör dinleme (2 Aralık, tek dinleyici: Mehmet; Eiffel metni):**

| Test | Sonuç |
|---|---|
| Cümle: Google – George (İngiliz aksanı) | Google 4, George 2 |
| Cümle: Google – Eric – Brian (hepsi Amerikan) | Eric 5, Google 3, Brian 0 |
| Paragraf (6 cümle): Google – Eric v2 – Eric v3 | **Eric v3** |

**Ne demek:**
- Ses seçimi motordan önemli.
- Bugünkü gibi cümle cümle üretimde ElevenLabs'in farkı küçük.
- Fark, paragraf tek parça üretilince ortaya çıkıyor: akış ve tonlama.
- **Tek kişi, tek paragraf: hipotez.**

**Teknik olarak mümkün (denendi, kod yazılmadı):**
- Paragraf tek istekte üretilip sessizliklerden cümlelere bölünebiliyor. Uygulama değişmez, cümle işaretleme aynen çalışır.
- Kelime işaretleme v3'ün kendi zamanlarıyla olmuyor:
  - kelimelerin yalnız %41'i 0,1 sn içinde;
  - duraklamadan sonra vurgu ~0,85 sn erken yanıyor.
- Çözüm: kelime zamanlarını canlıda zaten çalışan hizalama betiğimiz üretir (ortalama hata 31 ms). Betik çalışana kadar yeni seste yalnız cümle işaretleme görünür.

## Seçenekler ve maliyet
ElevenLabs fiyatı: v3 ve v2'de 1.000 karakterde 0,08 $. Google'ın bugünkü fiyatını bu notta doğrulamadım; bunun yarısından az olduğunu düşünüyorum.

| Seçenek | Ne seslendirilir | Para | Geliştirme |
|---|---|---|---|
| 0. Değiştirme | – | 0 | 0 |
| A. Yalnız Eylül paketi | ~493 bin karakter | ~45 $ (Creator + kullandıkça öde) | 1–2 gün sunucu + hizalama çalıştırma |
| B. Bütün katalog | ~2,28 milyon karakter | ~299 $ (bir ay Scale) | A ile aynı, hizalama daha uzun sürer |
| Sonraki aylar (A ya da B) | ayda ~50 bin karakter | ayda 6 $ (Starter) | – |

**Ücretsiz katmanın sınırı:** ücretsiz katmanda üretilen sesler ticari lisanslı değil; uygulamaya hiçbiri girmeyecek. Gerçek üretim ancak ücretli plan alındıktan sonra yapılır.

## Önerim
1. **Önce ikinci kör test.** 2–3 gerçek kişi, iki yeni metin (Sahra ve Treasure Island), test sayfası hazır. En az ikisi v3'ü seçerse A'ya geçilsin.
2. **A ile başla, B'yi ölç.**
   - Eylül paketi yeni sesle çıksın.
   - Bu metinlerde dinleme oranı ve okumayı bitirme oranı eski sesli metinlerle karşılaştırılsın (`sentence_listened`, `reading_completed`).
   - Fark görülürse B'ye geçilsin.
3. **Ses tek olsun.** Eric v3 (Amerikan aksanı). Kadın sesi gerekirse ayrıca seçilir.

## Ekipten beklenen
- Bu iş, kuyruğun neresine girmeli? (Satın alma ve tutma işleriyle tartılmalı.)
- A için başarı ölçütü: hangi oran, kaç gün sonra, ne kadar fark?

## Mehmet'ten beklenen
- Test sayfasını 2–3 kişiye dinletmek. Bağlantı sohbette verildi; sayfa paylaşılana kadar yalnız Mehmet açabilir.
- Plan satın alma kararı (para).
- Sunucu işinin başlaması için onay.

## Ölçüm notu
- İkinci kör testin sonuçları bu dosyaya eklenecek.
- Seçenekler, dinleyicilere görünmeyen bir anahtarla eşleniyor; anahtar editörde.

## İkinci kör test sonuçları
| Dinleyen | Sahra (P1) | Treasure Island (P2) |
|---|---|---|
| Mehmet (3 Ara) | **Eric v3** | **Google** |

- Mehmet'in üç paragraftaki toplamı: v3 2, Google 1. Diyaloglu Treasure Island paragrafında Google seçildi.
- Sayfanın kaydı çalışıyor: cevap sayfa veritabanına düştü.

## Ekibin cevabı (3 Ara, 00:30)
**Okuma:** Bağlam ölçümü işi kapattı: bağlam ücretsiz, Eylül paketi ~45 $. Kör testler değerli ama 1 dinleyici, 3 paragraf, 2–1; Treasure Island'da (diyalog) Google kazandı. Hipotez, ders değil.

**İtirazlar ve kararlar:**
1. **v4 denenmedi (Nassim, kabul).** `eleven_v4` 28 Eylül'de çıktı: bağlam destekli, istek başına 10.000 karakter, ElevenLabs'e göre uzun anlatımda v3'ten kararlı (`raporlar/2026-12-02_elevenlabs_arastirma.md` bölüm 3–4). v3'ün iki sorunu (bağlam yok, cümle sınırında 0,45 sn kayma) v4'te olmayabilir. **Karar:** ikinci kör teste dördüncü seçenek olarak **Eric v4 tek parça** eklensin; aynı iki paragraf, ücretsiz katmanın içinde (~1.500 karakter). Zaman damgası kayması v4 için de ölçülsün (v2'deki 10/10 ölçümün aynısı).
2. **Diyalog (Paul, kabul).** Google'ın kazandığı tek paragraf diyaloglu. v3 diyalogda sesleri karıştırıyor ya da abartıyor olabilir. Üçüncü test metni diyalog ağırlıklı seçilsin (Mill Road ya da Boat Four bölümünden 6–8 cümle).
3. **Dinleyici (Nassim).** En az 3 kişi, Mehmet dışında en az 2. Kazanma ölçütü: 3 paragrafın en az 2'sinde, dinleyicilerin çoğunluğu.
4. **Tek ses mi (Don, kısmen kabul).** A aşamasında tek ses: Eric, kazanan modelle. 1 Aralık'taki aksan ilkesi (İngiltere'de geçen metinler İngiliz sesi) kalkmadı, **ertelendi.** Test 1'de George (İngiliz) Google'a 2–4 kaybetti; İngiliz sesi ayrıca seçilmeden kullanılmaz. Mill Road da A'da Eric'le okunur.
5. **Paragraf üretiminde düzeltme maliyeti (Kent).** Bir cümle değişince bütün paragraf yeniden üretilir. Paragraf ~400–600 karakter, ~0,04 $; sorun değil. Ama paragrafın öbür cümlelerinin sesi de değişir; değişen paragrafın hizalaması yeniden çalıştırılmalı. Sunucu işine yazılsın.
6. **Başarı ölçütü (Nate).** Eylül metinleri yeni sesle, Kasım metinleri eski sesle; metinler farklı olduğu için karşılaştırma kirli. Bu yüzden ölçüt iki parçalı:
   - (a) aynı seviyede, metin açan okurda "en az bir cümle dinledi" oranı;
   - (b) dinleyen okurda metni bitirme oranı.
   - Yayından 14 gün sonra; Kasım metinlerinin aynı seviyesine göre (a)'da en az 5 puan fark varsa B (bütün katalog) masaya gelir. Fark yoksa katalog Google'da kalır, yeni metinler ElevenLabs'le devam eder.
   - Test hesapları hariç sayılır.
7. **Kuyruktaki yeri (Sean, Nate).** Önce 28 (bildirim metinleri ve ekranlar), 29 (deneme iptalleri) ve 30 (haftalık ilerleme); bunlar satış ve tutmayı doğrudan etkiliyor ve salt okuma, hızlı. Ses işi bunların arkasından. Kör test ve v4 denemesi ise beklemeden yapılabilir; kod değil, ücretsiz.
8. **Fiyat tablosu (küçük düzeltme).** B için "~299 $ Scale" şart değil: 2,28 milyon karakter × 0,08 $ ≈ 182 $. Pro (99 $, 1,24 milyon) ile kalanı ücretli üst plana geçmek ya da kullandıkça ödemek daha ucuz olabilir. B kararı gelirse yeniden hesaplanır.

**Mehmet'ten beklenen:** test sayfasını Mehmet dışında 2 kişiye dinletmek (v4 seçeneği eklenince editör yeni bağlantı verecek). Plan satın alma ve sunucu işi, test sonucu gelince ekip önerisiyle sorulacak.

## Sıra kuralı (Mehmet, 3 Ara 00:29)
"Kısa metinlerde yeniden üretim maliyeti de düşük olur. Metinleri gözden geçiririz öncesinde, ardından sesleri üretiriz."
- Ses, metin partisi gözden geçirilip onaylandıktan sonra üretilir; parti parti. Bugün yalnız parti 1 (20 A1 metni) gözden geçirilmiş; 139 metin sırada.
- Parti onaylanınca o partinin sesi üretilir; sonraki partiyi beklemez.
- **v4 neden ilk testte yoktu:** editörün notlarında gerekçe yok. Test, koddaki ayar (Multilingual v2) ve bilinen "duygulu" model (v3) üzerinden kuruldu; 2 Aralık araştırmasındaki "v4'ü v2'yle karşılaştırın" önerisi teste taşınmadı. Atlanmış; kuyruk 31'de ekleniyor.

## Üçüncü tur: diyalog, v4 ve doğrulamalar (3 Ara)
**Neden:** v4 ilk turlarda hiç denenmemişti (editörün eksiği). Diyalog riski (Paul'un şerhi) ve hız eşitsizliği (Charles) açıktı.

**Belgeden** (elevenlabs.io/docs, 3 Ara'da okundu):
- `eleven_v4` şu anki en yeni model; v3 "önceki nesil".
- v4'te hız ayarı yok: "Style and Speed sliders are not available in Eleven v4". Hız yalnız metin yazımı ve noktalamayla etkilenebiliyor.
- v4 sayfası, modelin davranışının zamanla değişebileceğini yazıyor ("its behavior may shift over time"). Üretilen dosyalar bizde kaldığı için bu yalnız sonradan üretilecek seslerde fark yaratır.
- Fiyat (1.000 karakter): v4 0,08 $, v4 turbo 0,04 $, v3 0,08 $.
- İstek başına üst sınır: v4 100 bin karakter, v3 5 bin.

**Ölçüm: hız ayarı ve bağlam** (Eric, aynı cümle, hız 0,8 ve 1,1):

| Model | Hız ayarı | Önceki cümle bağlamı |
|---|---|---|
| v3 | kısmen çalışıyor (0,8 → 1,1 arasında konuşma hızı %11 değişti) | reddediliyor (HTTP 400) |
| v4 | **çalışmıyor** (fark yok) | kabul ediliyor |
| v4 turbo | **çalışmıyor** (fark yok) | kabul ediliyor |

**Hız eşitleme yöntemi:**
- v3'e hız 0,8 verildi, v4'e hız verilemedi.
- Sonra her ses ffmpeg `atempo` ile Google'ın konuşma hızına çekildi: v3 ×0,88–0,92, v4 ×0,89–0,90.
- Son hızlar Google'ın ±%4'ü içinde.
- v4'te gerçek üretimde de bu yavaşlatma gerekecek.

**Doğrulamalar** (Tom Sawyer 13 cümle ve Peter Pan 10 cümle; kısa replikler bilerek seçildi):

| | v3 | v4 | v4 turbo |
|---|---|---|---|
| Cümle arasında boşluk (en kısa) | **40 ms** | 400 ms | 400 ms |
| Kesimin konuşmanın içine düştüğü sınır | **2/21** ("No, no." → "Aunt Polly…", "Let me just try." → "I'll give you…") | 0/21 | 0/21 |
| ElevenLabs kelime zamanı, 0,1 sn içinde | %25–36 | %84–85 | %82–86 |
| ElevenLabs kelime zamanı, en kötü | 0,76 sn | 0,44 sn | 0,45 sn |
| ElevenLabs cümle sınırı hatası (ortanca) | 0,17–0,20 sn | 0,24–0,31 sn | 0,25–0,33 sn |
| Cümle sonundaki bozuk ses | yok | yok | yok |
| Konuşma tanıma hata oranı (Google %0 / %3,3) | %1,4 / %3,3 | %0 / %1,6 | %0 / %1,6 |

**Okuma:**
- **v3 diyalogda bölünemiyor.** Aynı replik içindeki cümleleri duraksamadan bağlıyor; iki yerde kesim sözün ortasına düştü. Bu kusur dinleme sayfasındaki v3 sesinde de duyulur, gerçek üretimde de olurdu.
- **v4 ve v4 turbo her cümleden sonra belirgin duruyor**; kesim her yerde sessizlikte.
- **ElevenLabs'in zaman damgası hiçbir modelde kesime yetmiyor:** cümle sınırında 0,2–0,6 sn sapıyor.
  - Sağlam yol: sınırı kendi hizalama betiğimiz bulur, kesim o aralığın en sessiz noktasından yapılır. Bu turda böyle yapıldı.
  - Bu, kesimin sunucu yerine hizalama betiğinde yapılması demek (mimari değişiklik, Kent'e).
- **v4 turbo, v4 ile neredeyse aynı ses** (ses zarfı benzerliği r = 0,95 ve 0,995), fiyatı yarısı.
- Anlaşılırlıkta fark yok.

**Dinleme sayfası:** "Hangi ses daha doğal? Diyalog" (2 paragraf × 4 ses: Google, v3, v4, v4 turbo). Dinleyen: Mehmet, varsa bir İngilizce öğretmeni.

**Harcama:** bu tur 2.047 karakter. Ücretsiz katmanda toplam 8.360/10.000.

### Üçüncü tur sonucu (Mehmet, 3 Ara)
| Paragraf | Seçim |
|---|---|
| Tom Sawyer (diyalog) | **v4 turbo** |
| Peter Pan (diyalog) | **v3** |

**Mehmet'in beş paragraftaki toplamı:**

| Paragraf | Seçim |
|---|---|
| Eiffel | v3 |
| Sahra | v3 |
| Treasure Island | Google |
| Tom Sawyer | v4 turbo |
| Peter Pan | v3 |

- **ElevenLabs 4, Google 1.** Hız eşitlenince iki diyaloglu paragrafta da Google seçilmedi. Toplantıdaki geçiş eşiği (2. karar) tutuyor; tek dinleyici olduğu için bu hâlâ hipotez.
- **v3 ile v4 ailesi kulakta berabere:** ikisinin birlikte sunulduğu iki paragrafta 1'e 1.
- **Teknik doğrulama v4 turbo'dan yana:**
  - v3 diyalogda iki yerde bölünemedi; v4 turbo hiç takılmadı.
  - Kelime zamanları v4 turbo'da daha doğru.
  - v4 turbo şu anki model ailesinde (v3 önceki nesil) ve fiyatı yarısı.
- **v4 turbo ile maliyet** (1.000 karakterde 0,04 $, %15 yeniden üretim payıyla):
  - Eylül paketi: ~23 $ saf fiyat.
  - Bütün katalog: ~105 $.
  - Hangi planın yeteceği, satın almadan önce plan sayfasından kesinleştirilmeli.

## Ses vitrini (3 Ara)
- **Ne:** beş metnin başı (~350–510 karakter), beş farklı ses, v4 turbo, tek parça. Her metin iki hızda verildi: öğrenen hızı (A1 %15, A2 %10, B1 %5 yavaşlatılmış) ve doğal hız.
- **Sesler:** Matilda (kadın, Amerikan), Eric (erkek, Amerikan), Sarah (kadın, Amerikan, genç), Chris (erkek, Amerikan), Alice (kadın, İngiliz).
- **Doğrulama:** 10 dosyanın hepsinde cümle sonunda bozuk ses yok. Konuşma tanıma hatası %0–2; tek istisna Ramazan metni (%5,9), hataların tamamı özel adlarda (Ramadan, suhur, Quran, Ahmed).
- **Mehmet'in değerlendirmesi:** beş sesin beşi de "Beğendim".
- **Okuma:** v4 turbo'da tek bir sese bağlı kalmak gerekmiyor. Bugün canlıda metinler farklı Google seslerine dağılmış (Charon, Algieba, Aoede, Vindemiatrix…); aynı düzen kadın ve erkek ElevenLabs sesleriyle sürdürülebilir.
- **Harcama:** 1.160 karakter. Ücretsiz katmanda 9.520/10.000; kalan 480 karakter yeni bir teste yetmez. Bundan sonraki üretim ücretli plan ister.

## Ekip kararı: model ve plan (3 Ara, 01:45)
Model seçimi ürün kararı; ekipte (Mehmet, 30 Kas: "kararları ben vermiyorum … uzman sizsiniz"). Para Mehmet'te.

1. **Geçiş eşiği (toplantı kararı 2) tuttu:**
   - ElevenLabs 4, Google 1.
   - İki diyaloglu paragrafta Google seçilmedi.
   - Dinleyen tek kişi; hipotez olarak kaydedildi. Toplantı kararı 6'daki 14 günlük izleme ve geri dönüş yolu bu riski karşılıyor.
2. **Model: `eleven_v4_turbo`, üretim varsayılanı.** Gerekçe:
   - kulakta v3 ile berabere (1–1);
   - teknikte açık önde: diyalogda hiç bölünme hatası yok (v3'te 2), kelime zamanları daha doğru;
   - güncel nesil;
   - fiyatı yarı.
   v3 elendi: diyalogda bölünemiyor, bağlamı desteklemiyor, önceki nesil.
3. **Açık kalan tek soru, tam v4 (`eleven_v4`):** hiç dinlenmedi (kuyruk 31'de istenmişti, testte v4 turbo kullanıldı). Ücretsiz katmanda 480 karakter kaldı; yetmiyor.
   - **Karar:** plan alınınca ilk üretimden önce aynı iki diyaloglu paragraf (Tom Sawyer, Peter Pan) tam v4 ve v4 turbo ile, hız eşit, Mehmet'e kör dinletilir (~1.000 karakter, ~0,06 $).
   - Tam v4 iki paragrafta da seçilirse Eylül paketi tam v4'le üretilir (~45 $). Aksi hâlde v4 turbo (~23 $).
   - Kod aynı; yalnız ayar değişir (`ELEVENLABS_MODEL_ID`).
4. **Sesler:** vitrindeki beş ses (Matilda, Eric, Sarah, Chris, Alice) kadroda; beşi de beğenildi. Dağılım 1 Aralık aksan ilkesine göre: genel Amerikan; İngiltere'de geçen metinlerde Alice; dizi baştan sona tek ses; B2 altında yöresel ağız yok. Metin–ses eşlemesini Paul yazar.
5. **Hız:** seviyeye göre (vitrindeki öğrenen hızı). A1 %15 yavaş, A2 %10 yavaş, B1 %5 yavaş; B2 ve üstü doğal.
6. **Plan önerisi: Creator, ilk ay 11 $** (sonraki aylar 22 $).
   - API fiyat sayfasında Creator v4 turbo için 550 bin karakter içeriyor.
   - Eylül paketi 493 bin karakter + v4 kör dinlemesi sığıyor. %15 yeniden üretim payının tamamı gerekirse ~17 bin karakter aşar; aşım ödenir ya da kalan cümleler ertesi aya kalır.
   - Paket bitince plan Starter'a (6 $) düşürülür; aylık yeni metinlere yeter.
   - Tam v4 seçilirse Creator 275 bin karakter verir. O zaman Pro (99 $, 1,24 milyon) ya da Creator + aşım; seçim kör dinlemeden sonra yeniden hesaplanır.
7. **Sıra değişmedi:** ses parti parti, metin gözden geçirildikten sonra. İlk üretim parti 1 (20 A1 metni).

**Mehmet'ten beklenen:** Creator planını almak (ilk ay 11 $). Sonra tam v4 – v4 turbo kör dinlemesi (iki paragraf).

## İlke ve eleme (Mehmet, 3 Ara 01:52)
"Metni tek parça üretip paragraflara böleceksek önce teknik olarak bunu yapamayacak ya da kötü deneyim verecekler varsa onları sil. … Biz bir kitap okuma uygulamasıyız ve en iyisi olmalıyız. Kullanıcılara en iyi deneyimi vermeliyiz. Bu işten para kazanıyoruz; o yüzden seçimlerimizi doğru yapmalıyız."

**İlke:** model seçiminde sıra **1) teknik olarak kusursuz bölünme ve kelime zamanı, 2) kulak, 3) fiyat.** Fiyat yalnız ilk ikisi eşitse karar verir.

**Elenenler:**
| Model | Neden | Kanıt (bu notta ve `2026-12-01_elevenlabs_plan.md` §7) |
|---|---|---|
| **v3** | Tek parça üretimde cümlelere güvenilir bölünmüyor; okur cümleye dokununca yanlış yerden başlar ya da iki cümle birden çalar | Diyalogda 2 yerde bölünemedi. Cümle sınırında zaman damgası 0,45 sn'ye kadar kayıyor (5 sınırdan 1–3'ü 0,3 sn üstü). Bağlam desteklemiyor |
| **Multilingual v2** | Teknikte sorunsuz (10/10 kesim), ama kulakta kaybetti | Eiffel paragrafında v3'e kaybetti. v4 ailesi aynı fiyatta ve yeni nesil |
| **Google (Chirp 3 HD)** | Tek parça üretim yok; bugünkü cümle cümle ses yeni metinlerde **yedek** olarak kalır, canlıdaki sesler silinmez | 5 paragrafın 1'inde seçildi |

Üstteki "v3'ü de dinletelim" önerisi (01:49) bu ilkeyle **geri çekildi**.

**Kalan iki aday: tam v4 (`eleven_v4`) ve v4 turbo.** Seçim iki adımla, plan alındıktan sonra:
1. **Teknik sınav** (editör, ~4.000 karakter, ~0,30 $): beş paragrafın beşi (Eiffel, Sahra, Treasure Island, Tom Sawyer, Peter Pan), ikisiyle de tek parça.
   - **Ölçüt:** her cümle sınırı sessizlikte kesilir. Sınırda zaman damgası kayması 0,3 sn altında. Hizalama betiğinden sonra kelime vurgusu doğru. Cümle sonunda bozuk ses yok. Konuşma tanıma hatası özel adlar dışında %2 altında.
   - Bir sınırda bile kesilemeyen model elenir.
2. **Kulak** (Mehmet, kör, hız eşit): teknik sınavı geçenlerle iki diyaloglu paragraf (Tom Sawyer, Peter Pan) ve bir anlatı paragrafı (Sahra).
   - Çoğunlukta seçilen model üretim modeli olur.
   - Eşitse fiyat karar verir (v4 turbo).

**Plan:** Creator, ilk ay 11 $ (sınav + dinleme + v4 turbo seçilirse paketin tamamı). Tam v4 seçilirse paket ~45 $; Creator'ın v4 karakteri (275 bin) yetmez, Pro (99 $) ya da Creator + aşım hesaplanıp Mehmet'e sorulur.

## Kredi mi, karakter mi: netleşti (3 Ara 15:15)
Mehmet: "Creator 275 bin karakter ile 121 bin karakter karmaşasını neden yaşıyoruz? Netleştir."

- **Tek abonelik, tek para havuzu, iki sayaç.**
  - Web uygulaması (ElevenCreative) **kredi** sayar: Creator 121 bin kredi, web'de v4 ile ~121 bin karakter.
  - API (ElevenAPI) **dolar** sayar: v4 1.000 karakteri 0,08 $, v4 turbo 0,04 $. Creator'ın 22 $'ı API'de 22 $ / 0,08 $ = **275 bin karakter v4** ya da **550 bin karakter v4 turbo** eder.
  - İki rakam aynı paranın iki farklı birimle ifadesi. Kaynaklar: [ElevenAPI fiyatı](https://elevenlabs.io/pricing/api) ("275k characters of TTS (v4) included"), [ElevenCreative fiyatı](https://elevenlabs.io/pricing) (121.000 kredi), üçüncü taraf açıklamalar ([toolcolumn](https://www.toolcolumn.com/learn/elevenlabs-api-pricing-vs-app-plans), [podcasthostlab](https://podcasthostlab.com/elevenlabs-pricing/)).
- **Sonuç: API web'den ~2,3 kat ucuz.** Ses yalnız API'den üretilir; web arayüzünde (Studio, Text to Speech sayfası) deneme yapılmaz. Havuz ortak, web kullanımı API payından düşer.
- **Plan bitince aşım faturası yok.**
  - Kullandıkça öde (Top Up) önceden yüklenen bakiye: en az 5 $, 12 ay geçerli.
  - Önce plan payı harcanır, sonra bakiye. Bakiye sıfırlanırsa üretim durur ([Pay As You Go belgesi](https://elevenlabs.io/docs/overview/administration/pay-as-you-go)).
  - Otomatik yükleme kapalı tutulur.
- **Karar (ekip):** Creator, aylık, ilk ay 11 $, ElevenAPI üzerinden.
  - v4 turbo kazanırsa 550 bin karakter Eylül paketine yeter (~498 bin).
  - Tam v4 kazanırsa 275 bin yeter; kalan ~225 bin karakter için ~18 $ Top Up ya da ikinci ay. Parti parti ilerlendiği için ikinci ay da olur.
  - Paket bitince Starter'a düşürülür.
- **Doğrulama (kuyruk 34'ün ilk adımı):** ilk 1.000 karakterlik API üretiminden önce ve sonra Developers > Analytics'te harcanan tutar okunur. v4 turbo için ~0,04 $, v4 için ~0,08 $ görünmeli. Farklıysa üretim durur, Mehmet'e yazılır.

## Canlı deneme: 8 metin, 4 v4 + 4 v4 turbo, tek tek yayın (3 Ara 16:00)
Mehmet, 3 Ara 15:51: "Senden 8 parça seçmeni istiyorum yeni planda. 4 tanesi biriyle, 4 tanesi diğeriyle yapılacak. Canlıda yayına alacak şekilde planlıyoruz. Bunları tek tek bildirim göndererek yayına alacağız."

**Seçim ölçütü:**
- Yalnız gözden geçirilmiş ve onaylı gövdeler (parti 1).
- Kapağı canlıda ve zayıf listesinde olmayanlar.
- Yayına alınmayacak 5 metin dışında.
- Türler eşleşik **çiftler**: her çiftte iki metin aynı türde, aynı seste. Biri v4, biri v4 turbo. Böylece fark modelden gelir, ses ya da türden değil.
- Elenenler: P07 Onions (yayına alınmayacak), P19 Flamingos (kapakta damga izi).

| Gün | Çift | Metin | Türkçe ad | Tür | Ses | Model | Karakter |
|---|---|---|---|---|---|---|---|
| 1 | A | P11 The Bread on the Step | Basamaktaki Ekmek | kısa öykü, diyalog | Sarah | **v4** | 1.542 |
| 2 | A | P12 The Same Blue Shoes | Aynı Mavi Ayakkabılar | kısa öykü, diyalog | Sarah | **v4 turbo** | 1.548 |
| 3 | B | P01 Ketchup Had No Tomatoes | Domatessiz Ketçap | yemek tarihi | Eric | **v4 turbo** | 1.262 |
| 4 | B | P03 England Rented Its Pineapples | Kiralık Ananas | yemek tarihi | Eric | **v4** | 1.221 |
| 5 | C | P20 Snow Monkeys | Kar Maymunları | doğa | Matilda | **v4** | 1.440 |
| 6 | C | P10 This Frog Freezes Every Winter | Her Kış Donan Kurbağa | doğa | Matilda | **v4 turbo** | 1.279 |
| 7 | D | P14 Wilma Rudolph Could Not Walk | Yürüyemeyen Koşucu | biyografi | Chris | **v4 turbo** | 1.258 |
| 8 | D | P15 Rosa Parks Was Not Tired | Rosa Parks Yorgun Değildi | biyografi | Chris | **v4** | 1.291 |

- **Toplam ~10.800 karakter**: v4 ~5.500 (~0,44 $), v4 turbo ~5.300 (~0,21 $). Creator payından düşer.
- **Hız:** A1, %15 yavaş. Tek parça paragraf üretimi, sessizlikten bölme, hizalama betiği (toplantı kararı 5).
- **Sıra:** modeller her gün dönüşümlü. Çiftin iki metni ardışık günlerde, böylece aynı haftanın okuru ikisini de duyar.
- **Öncelik:** ilk gün en güçlü öykü (Basamaktaki Ekmek), bildirimi en çok açtıracak olan.

**Yayından önce (teknik ilke, 01:52):**
- 8 metnin 8'i teknik sınavdan geçer: her cümle sınırı sessizlikte kesilmiş, kayma 0,3 sn altında, kelime vurgusu doğru, bozuk ses yok.
- Bir metinde bir sınır bile tutmazsa o metin o modelle yayına girmez; yeniden üretilir.
- Bir model 4 metninin ikisinde tutmazsa o model elenir; kalan metinler öbür modelle üretilir.
- Mehmet her metni yayından önce uygulamada dinler (yerel ya da kapalı metin önizlemesi).

**Bildirim:**
- Her yayın günü tek bildirim: E6 "Yeni hikâye geldi · {ad} bugün eklendi, 5 dakikalık. Hemen oku."
- Aynı gün başka pazarlama bildirimi gitmez: günlük hatırlatma o gün bu bildirime dönüşür, iki bildirim gitmez.
- Saat, okurun en çok okuduğu saat (editör `ReadingSessions`'tan çıkarır).
- Yeni bildirim metinleri onaylanırsa onlarla.

**Ölçüm** (her metin, yayından sonraki 7 gün, test hesapları hariç):
- metni açan;
- en az bir cümle dinleyen oranı;
- dinleyen başına cümle;
- bitirme oranı;
- bildirim açılma oranı.

**Dürüst sınır (Nate):** metin başına haftada ~20–40 okur. 4'e 4'lük farkı ölçüm ancak çok büyükse gösterir. Asıl karar yine Mehmet'in kulağı ve teknik sınav. Ölçüm, "yeni ses zarar vermiyor mu"yu söyler.

**Geri dönüş:** düşüş görülürse o metin Google sesine alınır (toplantı kararı 6).

### Ses seçimi: "en iyi sesler" (Mehmet, 3 Ara 15:54)
- **Tablodaki 5 ses** ElevenLabs'in varsayılan sesleri. Her zaman erişilebilir, kaldırılma riski yok. "En iyi" oldukları kanıtlı değil.
- **Voice Library:** topluluğun paylaştığı binlerce profesyonel ses (Professional Voice Clone), ücretli planda kullanılabilir. İki şart var:
  - bazılarında kredi çarpanı (ör. 2x maliyet);
  - bazılarında bildirim süresi: sahibi kaldırırsa ses o süre boyunca erişilebilir, üretilmiş sesler bizde kalır.
- **Iconic Marketplace** (Burt Reynolds, Michael Caine…) self-servis değil. Her proje için hak sahibinin onayı ve imzalı sözleşme gerekiyor, ses ondan önce üretilemiyor; ücret ayrı. Ana anlatıcı olamaz (1 Ara kararı). İleride özel bir dizi için ayrı başvuru düşünülebilir.
- **Ünlü bir sesin taklidi diye tanıtılan kütüphane sesleri kullanılmaz** (hukuki risk).
- **Karar:** kuyruk 38.0'da Voice Library'den 10–12 aday + 5 varsayılan ses, aynı paragraf, v4, kör dinleme; Mehmet en iyi 4'ü seçer.

## Kuyruk 38.0: ses adayları ve ilk ücretli ölçüm (3 Ara akşam, editör)

**Kredi ölçümü** (34.0, API'den; Developers > Analytics ekranı bu oturumdan okunamadı):
- **v4:** 251 karakter = 110 kredi, yani 1.000 karakterde **438 kredi**.
- **v4 turbo:** aynı metin 55 kredi, 1.000 karakterde **219 kredi**.
- Creator'da API karakteri 1 kredi değil, planın oranıyla düşüyor. 1 Ara plan raporundaki "iki sayfa çelişiyor" sorusunun cevabı bu.
- **Çarpanlı sesler:** istek başlığı (`character-cost`) çarpanı göstermiyor (hepsi 110). Hesabın ses başına kullanım kaydı gösteriyor: "x2" ses 223 kredi (2,03 kat), "x3" ses 261 kredi (2,37 kat).
- **Harcama:** bu turda 2.642 kredi (121.480'den). Hesap sayacı ses başına kullanımla birebir tutuyor.
- **Eylül paketi** (567 bin karakter, %15 payla):

  | Ses | v4 | v4 turbo |
  |---|---|---|
  | Çarpansız | 248 bin kredi (~45 $) | 124 bin kredi (~22 $) |
  | x2 | ~91 $ | ~46 $ |
  | x3 | ~107 $ | ~53 $ |

  Dolar karşılığı Creator'ın kredi fiyatıyla yaklaşık (22 $ / 121.480 kredi).

**Aday seçimi:**
- Voice Library'den yalnız profesyonel klonlar (Studio Quality öncelikli), anlatım ve eğitim, İngilizce. 553 seslik havuz.
- **Şartlar:**
  - bildirim süresi en az 365 gün (boşsa sahibi kaldırınca ses hemen gidiyor; elendi);
  - v4'te doğrulanmış İngilizce;
  - "famous" kategorisi yok;
  - adında ya da açıklamasında ünlü, taklit, parodi, çocuk geçen ses yok.
  - 409 ses geçti.
- **Belgeden** (elevenlabs.io/docs, 3 Ara):
  - kütüphaneye yalnız insan tarafından doğrulanmış profesyonel klonlar konabiliyor;
  - başkasının sesini klonlayıp paylaşmak kurallarla yasak;
  - adlarda ünlü adı yasak.
- **Seçilen 12 aday:**
  - Amerikan, çarpansız: Jon, Andrew, Jessa, Nichalia Schwartz, Jessica Anne Bogart.
  - Amerikan, çarpanlı: Amsdell x2, Matthew x3, Angela x3, Amelia x3.
  - İngiliz: Christopher, Jane, Millie x3.
  - Yanlarına mevcut 5 ses (Matilda, Eric, Sarah, Chris, Alice).
- **Elenen:** Millie. Sahibinin kayıttaki tam adı "Geordie female character", yani yöresel ağız; 1 Aralık aksan ilkesine aykırı.
- **Kör sayfa:** "Ses Adayları". 16 ses, aynı 251 karakterlik A1 paragrafı (P01 Ketchup), v4, ses düzeyi eşit, sıra karışık. Önce puan ve en iyi 4, sonra çarpan ve Eylül maliyetiyle son seçim.

**Kalan risk:** ticari kullanım şartları için ElevenLabs'in kullanım koşulları sayfası okunmadı. Ücretli plan ticari lisans veriyor (plan sayfası); kütüphane seslerine ek bir kısıt olup olmadığı, bir kütüphane sesiyle yayına çıkmadan önce koşullardan doğrulanmalı.
