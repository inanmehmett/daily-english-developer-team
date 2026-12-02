# ElevenLabs: plan ve fiyat tablosu (kuyruk 26)

**Tek satır:**
- **A (yalnız Eylül):** Creator + kullandıkça öde, ~45 $; ya da tek ay Pro, 99 $.
- **B (Eylül + bütün katalog):** tek ay Scale, 299 $, sonra Starter.
- **C (sonraki aylar):** Starter, ayda 6 $.
- **Bugün biten yıllık Pro kampanyası** (ilk yıl 445,50 $) üç senaryoyu bir yıla yayıyor.

**Bağlam ücrete girmiyor** (2 Ara ölçümü, bkz. 6): komşu cümle metni de istek bağlama da ücretsiz. Senaryo rakamları olduğu gibi geçerli.

**Tarih:** 1 Aralık 2026 · **Kaynak:** [elevenlabs.io/pricing](https://elevenlabs.io/pricing) ve [elevenlabs.io/pricing/api](https://elevenlabs.io/pricing/api), bugün okundu. Hesabın abonelik ekranı okunamadı (bkz. 6). Hiçbir şey satın alınmadı.

## 1. Planlar
| Plan | Aylık | Yıllık (aylığa düşen) | Aylık kredi | API ile Multilingual v2 karakteri* | Ticari lisans |
|---|---|---|---|---|---|
| Free | 0 $ | – | 10 bin | 10 bin | Listede yok (ilk Starter'da) |
| Starter | 6 $ (ilk ay 1 $, 15 Ara'ya kadar) | 60 $ (5 $) | 30 bin | 75 bin | Var |
| Creator | 22 $ (ilk ay 11 $) | ilk yıl **99 $**, sonra 220 $ (18,33 $) — **kampanya 1 Ara'da bitiyor** | 121 bin | 275 bin | Var |
| Pro | 99 $ | ilk yıl **445,50 $**, sonra 990 $ (82,50 $) — **1 Ara'da bitiyor** | 600 bin | 1,238 milyon | Var |
| Scale | 299 $ | 2.990 $ (249,17 $) | 1,8 milyon | 3,738 milyon | Var |
| Business | 990 $ | 9.900 $ (825 $) | 6 milyon | 12,375 milyon | Var |

\* **API karakteri:**
- API fiyat sayfası her planın "dahil karakter" sayısını veriyor; bu sayı planın ücreti bölü 1.000 karakterde 0,08 $'a eşit (ör. 22 $ / 0,08 $ = 275 bin).
- Sayfa: "Dollar prices are the same on every plan. Self-serve plans deduct credits at a plan-specific rate." Yani API'de fiyat bütün planlarda 1.000 karakterde 0,08 $.
- Web sayfasındaki SSS bunun yerine "API'de Multilingual v2 karakter başına 1 kredi" diyor. Bu durumda Creator'da yalnız 121 bin karakter olur.
- İki sayfa çelişiyor. Kesin sayıyı ilk üretimden sonra hesabın sayacı gösterir.

**Model fiyatı (API, bütün planlarda aynı):**

| Model | 1.000 karakter |
|---|---|
| v4, v3, Multilingual v2 | 0,08 $ |
| Flash, Turbo, v4 Turbo | 0,04 $ |

0,10 $ ve 0,05 $ fiyatları bugünkü sayfalarda yok; fark plandan değil modelden geliyor.

## 2. Üç belirsiz soru
- **(a) Ücretsiz hesap ve kullandıkça öde, ticari lisans:** sayfalar açıkça söylemiyor. Ticari lisans ilk olarak Starter'da listeleniyor, kullandıkça öde tanımında lisans geçmiyor. **En az Starter alınmalı.**
- **(b) 0,08 / 0,10 ve 0,04 / 0,05 farkı:** bugünkü sayfada yalnız 0,08 $ (v4, v3, Multilingual v2) ve 0,04 $ (Flash, Turbo) var; fark modelden. Önceki rakamlar sayfanın eski sürümü olmalı.
- **(c) Bizim model:** 17'nin dalında varsayılan `eleven_multilingual_v2`, 1.000 karakterde **0,08 $**. Seçimin nedeni: bağlam ve istek bağlama `eleven_v3`'te çalışmıyor.

## 3. Kural notları
- **Kredi devri:** ücretli planda kullanılmayan kredi 2 ay devrediyor. Üst sınır kotanın 2 katı (bakiye en çok 3 kat). Plan düşürülür ya da iptal edilirse devir biter.
- **Yükseltme:** dönem hemen yeniden başlar, kalan kredi yeni kotaya eklenir.
- **Düşürme ya da iptal:** dönem sonuna kadar plan sürer, sonra hesap Free'ye iner ve kalan ücretli kredi kaybolur.
- **Kullandıkça öde:** ücretli planda kredi satın alınabiliyor, "planın oranında" çevriliyor, 12 ayda bitiyor. Kredi bitince otomatik aşım fiyatı sayfada yazmıyor.
- **İstek sınırı:** Multilingual v2'de istek başına en çok 10.000 karakter; cümle cümle üretimde sorun değil.
- **Eşzamanlı istek sayısı:** seslendirme için sayfada okunur biçimde yok.

## 4. Senaryolar
Karakter sayıları canlı veritabanından:
- Eylül paketi 492.967 karakter (cümle cümle).
- Canlıdaki 287 metin 2.284.366 karakter (bölümler dahil).
- Hepsine %15 yeniden üretim payı eklendi.
- Fiyat 1.000 karakterde 0,08 $.

| Senaryo | Karakter | +%15 | Saf fiyat | En ucuz yol | Toplam |
|---|---|---|---|---|---|
| A: yalnız Eylül | 493 bin | 567 bin | 45 $ | Creator (22 $, 275 bin) + kullandıkça öde ~292 bin (~23 $) | **~45 $** |
| | | | | ya da tek ay Pro (1,24 milyon; artan ~670 bin 2 ay devreder, C'ye yeter) | 99 $ |
| B: Eylül + katalog, tek ay | 2,78 milyon | 3,19 milyon | 255 $ | Tek ay Scale (3,74 milyon), sonra Starter'a düş | **299 $** |
| C: sonraki aylar | 50 bin/ay | 57,5 bin/ay | 4,6 $ | Starter (75 bin) | **6 $/ay** (yıllık 60 $) |
| A + C bir yıl | | | | Creator + kullandıkça öde, sonra 11 ay Starter | **~111 $** |
| B + C bir yıl | | | | Scale bir ay + 11 ay Starter | **~365 $** |
| | | | | ya da Pro yıllık kampanya: ayda 1,24 milyon, B üç aya yayılır | **445,50 $** (bugün bitiyor) |

**Bağlam:** ölçüldü, ücretsiz (bölüm 6). Bağlam metni (`previous_text` + `next_text`) de istek bağlama (`previous_request_ids`) da yalnız seslendirilen cümlenin karakterini harcatıyor; yukarıdaki rakamlar değişmiyor. Kodda `ElevenLabs:ContextChars`'ı kısaltmaya gerek yok.

## 5. Öneri
- **Önce dinleme denemesi ve bağlam ölçümü:** Starter, ilk ay 1 $. Ticari lisans var; 75 bin karakter 15 ses denemesine (~6 bin) ve ölçüme yeter.
- **Sonra karar:**
  - yalnız Eylül sesleniyorsa A: Creator + kullandıkça öde;
  - katalog da yeniden sesleniyorsa B: tek ay Scale.
- **Pro yıllık kampanyası bugün bitiyor.** Katalog yeniden seslenecekse en sade yol o; seslenmeyecekse gereksiz. Karar bugün verilmezse kaçar.

## 6. Bağlam ücret ölçümü (26.6, 2 Ara 2026)
**Önceki engel çözüldü:** canlıdaki `ELEVENLABS_API_KEY` anahtar kimliğiydi; Mehmet 2 Aralık'ta yeni `sk_` anahtarı girip yayınladı (Railway yayını başarılı). Anahtarın izinleri: Text to Speech, Voices (okuma), User. Hesap **Free** katmanında (10.000 karakter/ay).

**Yöntem:** aynı cümle, aynı ses (George), `eleven_multilingual_v2`, üç istek. Her isteğin `character-cost` başlığı ve hesabın sayacı okundu.
- Cümle (74 karakter): "A boy sold warm simit on the deck, and everyone on the boat knew his name."
- Önceki cümle 70, sonraki cümle 75 karakter.

| İstek | Gönderilen | `character-cost` |
|---|---|---|
| 1. Düz | yalnız cümle | **74** |
| 2. Metin bağlamlı | cümle + `previous_text` (70) + `next_text` (75) | **74** |
| 3. İstek kimlikli | cümle + `previous_request_ids` (1. isteğin kimliği) | **74** |

- **Sayaç:** önce 0, sonra **222** (= 3 × 74). Sayaç ~30 saniye gecikmeli güncelleniyor.
- **Sonuç:** bağlam ücrete girmiyor; iki yolla da yalnız seslendirilen cümle sayılıyor. Senaryo rakamları (bölüm 4) bağlamlı üretim için de geçerli.
- **Kredi/karakter:** Free'de Multilingual v2'de 1 karakter = 1 sayaç birimi. Ücretli planlarda API sayfasının dediği gibi "plana özel oran" uygulanıyor mu, bu ölçüm göstermiyor; ilk ücretli üretimde sayaçtan bakılmalı.
- Toplam harcama 222 karakter, onaylı sınırın (1.000) içinde. Para harcanmadı (ücretsiz katman).
- Üç ses dosyası yalnız ölçüm için üretildi, uygulamaya girmedi. Ücretsiz katmanda ticari lisans yok; bunlar yayında kullanılmamalı. Dinlemek için: `scratchpad/olcum_1_duz.mp3`, `olcum_2_metin_baglam.mp3`, `olcum_3_istek_kimlikli.mp3` (editörün geçici klasörü).
- **Sunucu:** artık ElevenLabs'e bağlanabilir. Ama hesap Free olduğu için, plan alınana kadar sunucuda ElevenLabs üretimi yapılmamalı (lisans).

## 7. Kör dinleme testleri (2 Ara 2026)
**Yöntem:**
- Eiffel'in canlı metninden 8 cümle (canlıda Google Chirp 3 HD Algieba, Amerikan aksanı).
- ElevenLabs sesleri `eleven_multilingual_v2` ile, hız 0,94 (Google'ın hızıyla aynı).
- Ses düzeyleri eşitlendi; seçenekler her soruda rastgele sıralı, isimler cevaptan sonra açıldı.
- Dinleyen: Mehmet (tek kişi).

| Test | Seçenekler | Sonuç |
|---|---|---|
| 1. Cümle | Google Algieba / George (İngiliz) | Google 4, George 2 (6 cevap) |
| 2. Cümle | Google Algieba / Eric / Brian (üçü Amerikan) | **Eric 5**, Google 3, Brian 0 |
| 3. Paragraf (6 cümle) | Google cümle cümle / Eric v2 tek parça / Eric v3 tek parça | **Eric v3** |

**Okuma:**
- Ses seçimi motordan önemli: aynı motorda Eric 5/8, Brian 0/8. Test 1'deki Google üstünlüğü İngiliz aksanından.
- Cümle cümle üretimde fark küçük (Eric 5 – Google 3).
- Tek parça üretilen paragraf v3 ile seçildi. ElevenLabs'in farkı akış ve tonlamada.
- Tek dinleyici, tek paragraf: hipotez. Karar öncesi başka bir metin ve ikinci bir dinleyiciyle tekrarlanmalı.

**Tek parça üretimi sisteme bağlama (denendi, kod yazılmadı):**
- Paragraf tek istekte zaman damgalı üretiliyor. Harf zamanlarından cümle sonları bulunuyor ve ses sessizlikten kesiliyor. Her parça bugünkü gibi ayrı cümle sesi olarak kaydedilebilir; uygulama değişmez.
- **v2:** zaman damgası doğru; kesim noktaları sessizliğin ortasına ~0,05 sn yakın (10/10).
- **v3:** zaman damgası cümle sınırında 0,45 sn'ye kadar kayıyor (0,3 sn'den fazla kayma: George'ta 3/5, Eric'te 1/5 sınır). Kesimi sessizlik arayarak düzeltmek gerekiyor; kelime vurgulaması için de hizalama betiğinden geçirilmeli.
- v3 ile tek parça üretimde bağlam gerekmiyor (v3'te bağlam zaten çalışmıyordu).

**Harcama:** ~1.800 karakter, ücretsiz katmanda. Ses dosyaları yalnız test için; uygulamaya ve canlıya girmedi.
