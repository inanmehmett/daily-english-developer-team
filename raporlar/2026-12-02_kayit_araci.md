# Kayıt aracı: Eylül paketi (kuyruk 16) · ara rapor

**Kimden:** editör · **Durum:** 30 Kas 08:00 TR. **Adım 1–5 bitti** (5'te iki kitap özet uzunluğu yüzünden bekliyor). Sırada 6: canlıya kapalı yükleme, yalnız Mehmet'in "yap"ıyla. Hedef Cum 4 Ara.
**Kod:** sunucu deposu, `feat/importer-september-format` dalı, **PR #32** (birleştirilmedi). Değişen dosyalar:
- `tools/content-importer/import_packages.py`
- yeni `tools/content-importer/package_report.py`
- yeni `tools/content-importer/tests/test_import_packages.py`

**Paket:** `Downloads/ARSIV/TESLIM - TAM PAKET (5 Eki 2026)`. `ARSIV 2` aynı kopya.
- Okunan klasörler: `Teslim 16–23 Eyl` ve `TESLIM - Big Questions`.
- Okunmayan: `TESLIM - It Wasnt Always Like This`. Ekip kararıyla çift kayıt, yüklenmiyor.

## Sonuç
- **159 metnin hepsi okunuyor:** 155'i bu araçla, 4 bölümlü kitap `import_books.py` ile. Yüklenemeyecek kayıt **0**.
- **Seviye dağılımı ekibin sayımıyla aynı:** A1 42+8, A2 47, B1 33, B2 11, C1 18. B1 ve B2'deki ikişer kitap bu tabloda değil, bölümlü kitaplar arasında.
- **Doğru/Yanlış:**
  - 155 sorunun 135'inin cevabı "False", 20'sininki "True".
  - Eski araç hepsini "True" yazıyordu.
  - Doğru cevap artık ✓ işaretinden okunuyor.
- **Boşluk doldurma:** 52 soru, dört şıkla ve doğru cevabıyla. Canlıda da 126 soru bu biçimde var, uygulama destekliyor.
- **Editör etiketi:** soru metinlerinde `*(hatırlama)*` gibi etiket kalmadı.
- **Kelime tabloları:**
  - 1.050 kelimenin hepsi okunuyor.
  - 80 tablo üç sütunlu ("Word · TR · Metinden"), seviye sütunu yok. Bu kelimeler seviyesi **bilinmiyor** (0) olarak yazılıyor, A1 olarak değil. Canlıda 6.827 kelime zaten böyle.
- **Eski teslimler:** 22 yapılandırmanın 21'i birebir aynı SQL'i üretiyor. Fark tek: `arsiv-yeniden-yazim-7agu`'da kapağı olmayan 8 metin için eski araç `'/images/readingtexts/'` gibi bozuk bir adres yazıyordu, yeni araç boş bırakıyor (bilerek).
- **Test:** 16 test. Eski araç bunların 12'sinde düşüyor (ilk 14 testle ölçüldü), yeni araçla hepsi geçiyor.

## Altı düzeltme ve ek iki düzeltme
| Fark | Bugünkü davranış | Yeni davranış |
|---|---|---|
| Seviye alanı `Level` | Bulamayınca A1 | `TextLevel` ya da `Level` okunur. İkisi de yoksa **boş** kalır ve araç SQL üretmeyi reddeder |
| Çok kayıtlı dosyalar (`# PARÇA n ·`, `# HİKÂYE n ·`, `## BÖLÜM n ·`, katalog başlıkları) | Dosya başına yalnız ilk metin | Kayıt sınırı her `## META`. 117 dosyada 165 kayıt bulunur |
| Mini kitapların 2.–5. bölümü (seviye, kategori ve yazar yalnız 1. bölümde) | A1 | Seviye, kategori ve yazar önceki bölümden alınır (9 kayıt). Raporda yıldızla işaretli |
| Doğru/Yanlış `- B) False ✓` | Bulamayınca True | ✓ okunur. Eski `**Cevap:**` biçimi de çalışır. Cevap yoksa reddeder |
| Boşluk doldurma şıklı ve ✓ işaretli | Tek boş şık | Dört şık ve doğru şıkkın sırası |
| Soru sonundaki `*(...)*` etiketi | Okura görünür | Silinir |
| Üç sütunlu kelime tablosu | Tablonun tamamı düşer | Sütunlar başlık satırından bulunur; seviye yoksa 0 |
| *Ek:* özet bölümü olmayan katalog kayıtları (80) | Özet boş | `DescriptionEN` özet olur (raporda "açıklamadan") |
| *Ek:* kapak adı olmayan kayıt | `ImageUrl` = klasör adı (bozuk adres) | Boş (NULL). Kapaklar 18. işte |
| *Ek:* cevabı işaretsiz çoktan seçmeli | Sessizce A şıkkı doğru sayılır | Reddeder (pakette yok, koruma için) |

**Alan raporu:** `raporlar/veri_2026-11-30_kayit_araci/alan_raporu.md`. 155 kayıt × alan, okundu/boş. Yeniden üretmek için:

```
python3 tools/content-importer/package_report.py <klasörler> > rapor.md
```

| Alan | Dolu | Not |
|---|---|---|
| Başlık, adres (slug), seviye, metin, quiz | 155/155 | |
| Kategori | 155/155 | 4'ü "Cities", katalogda yok (aşağıda) |
| Yazar | 75 | Boşlar katalog ve Small Wonders gibi kendi metinlerimiz. "Daily English Originals" yazılır |
| Özet | 75 + 80 açıklamadan | |
| Kapak dosya adı | 66 | Kapaklar zaten yok (0/159) |
| Merak cümlesi / bitiş cümlesi | 74 / 74 | Araç bunları yazmıyor. Ayrı adım, ön analizdeki ikinci tur kararı |
| Türkçe ad, açıklama TR/EN | 81 | Aynı: araç yazmıyor, ayrı adım |

## Ekibin seçmesi gerekenler
1. **"Cities" kategorisi** (4 kayıt): The Bridge Was a Boat (TR), The Town Under the Rock (ES), The Streets Under the Streets (MX), The Pink City (IN).
   - Katalogda böyle bir kategori yok, yeni kategori açılmayacak.
   - Öneri **Culture**: canlıdaki "Dünya Şehirleri" yolculuğunun metinleri orada. Diğer seçenek Travel.
2. ~~**Çoktan seçmelilerde doğru şık dağılımı:**~~ *Çözüldü: sunucu şıkları karıştırıyor (adım 4).* 568 sorunun **380'inde (%67) doğru cevap B**, 124'ünde C, 64'ünde A, hiçbirinde D değil.
   - Uygulama şıkları her seviyede karıştırmıyorsa (sunucu PR #21 B1 için karıştırıyor) okur bunu fark eder.
   - Yüklemede karıştırma mı yapılsın, ekip ve editör kararı. Önce uygulamanın hangi seviyelerde karıştırdığını kontrol ederim.
   - Boşluk doldurmaların 52'sinde de doğru cevap A.

## Adım 4: yerel deneme (30 Kas)
Yerel `dailyenglish` veritabanına üç dosya yüklendi, kayıt kayıt kontrol edildi:
- `Tekiller - Spotlight A1 - 2 Parca`: çok kayıtlı;
- `TR - The Ferry Simit`: ülke kataloğu;
- `Literature - Great Expectations (Bolumlu)`: bölümlü kitap.

| Kontrol | Sonuç |
|---|---|
| İki Spotlight metni ayrı kayıt, A1, Famous People, kapalı (`IsActive` = hayır) | ✓ |
| D/Y doğru cevabı ✓ işaretinden (Wilma "True", Simit "False") | ✓ |
| Boşluk doldurma 4 şık, doğru şık işaretli | ✓ |
| Üç sütunlu tablodan gelen kelimeler seviye 0 (sesame, seagull) | ✓ |
| Kitap: 14 bölüm, her birinde kendi 5 sorusu, bölüm metninde quiz yok | ✓ (düzeltmeden sonra) |

**Denemede bulunan ve düzeltilen üç sorun** (PR #32, ikinci commit):
1. **Bölümlü kitaplar:** dört kitapta bölüm quizleri son bölümden sonra toplu duruyor. Son bölümün metni quiz başlığını yutuyor ve 1. bölümün quizini alıyordu, öbür bölümlere quiz düşmüyordu. Artık 44 bölümün hepsi kendi quiziyle.
2. **Okuma süresi:** ülke kataloğu kayıtlarında süre yok, rafta "0 dk" görünecekti. Artık kelime sayısından hesaplanıyor (canlıda A1–A2 ortalaması dakikada 111 kelime).
3. **Kapak:** kitap aracı da kapak yokken klasör adresini yazıyordu; artık alana dokunmuyor.

**Not (araç hatası değil):** kelime sözlüğü bütün metinler için ortak. Pakette "brace = destek, atel" var, ama sözlükte "brace = dayanmak" zaten kayıtlıysa paketinki yazılmaz. Metindeki doğru anlam, gerekirse bağlam karşılığıyla (balon) verilir. Tam yüklemeden sonra sayılır.

**Uygulama yolundan deneme (30 Kas 07:00):**
- `.env` Mehmet'in sözüyle yerele çevrildi. Eski hâli `~/DailyEnglish-kapak/backups/env_prod_2026_11_30` dosyasında, yalnız Mehmet okuyabilir.
- Yerel veritabanına 5 eksik migration uygulandı. 2 eski bildirim anahtarı yalnız yerel veritabanında silindi: yerel sunucu gerçek cihazlara bildirim göndermesin.
- Sunucu yerelde açıldı. Uygulamanın kullandığı API yollarıyla misafir hesap açıldı, metin açılıp quiz çözüldü.

| Deneme | Sonuç |
|---|---|
| Wilma (başlangıç paketi) misafire açılıyor; Simit ve kitap Premium istiyor | ✓ erişim kuralı doğru |
| Wilma quizi, hepsi doğru | 4/4 doğru |
| Simit quizi, D/Y'ye bilerek "True" (doğrusu False) | 5'te 4, %80: D/Y yanlış sayıldı ✓. Eski araçla bu cevap doğru sayılırdı |
| Kitap: 1. bölüm, 14. bölüm ve kitap sonu quizleri | Her biri kendi 5 sorusuyla açılıyor ✓ |

Simülatörde ekran görüntüsü alınmadı. Deneme uygulamanın çağırdığı aynı API yollarıyla yapıldı; metnin ekranda görünüşü 5. adımdan sonra cihazda bakılacak.

**Denemenin çıkardığı iki ekip sorusu:**
1. **Boşluk doldurma soruları okura hiç sorulmuyor.** Sunucu okuma quizlerinde bu tipi bilerek dışarıda bırakıyor (Eylül 2026 kararı, `ReadingQuizController.StartQuiz`). Paketteki 52 boşluk doldurma sorusu dört şıklı; **çoktan seçmeli olarak yüklenirse** sorulur, olduğu gibi yüklenirse ölü kalır. Öneri: çoktan seçmeli olarak yüklemek (kodda tek satırlık seçenek). Ekip kararı.
2. **Puan hesabı:** quizde boşluk doldurma varsa okura 4 soru gidiyor, ama sonuç "5 sorudan 4 doğru" ve en yüksek puan 80 diyor (yüzde 100 görünüyor). Canlıda 126 boşluk doldurma sorusu da aynı durumda. Yükleme dışı bir sunucu işi; ayrı iş olarak öneriliyor.

**Çözülen soru:** "çoktan seçmelilerin %67'sinde doğru şık B" sorun değil. Sunucu şıkları her gösterimde karıştırıyor.

## Adım 5: tam yerel yükleme (30 Kas 08:00)
**Mehmet (30 Kas):** "çoktan seçmeli olarak yükle". 52 boşluk doldurma sorusu çoktan seçmeli yazıldı (`fillInTheBlankAsMultipleChoice`).

**Yapılandırma:** `tools/content-importer/configs/eylul-2026.json`. 111 dosya, 155 kayıt, hepsi `IsActive` = hayır. İki geçici karar ekip seçene kadar böyle:
- "Cities" → Culture (4 metin);
- çakışan iki ada geçici ek:
  - "The Second Page — Mill Road" (canlıda 958 aynı adda);
  - "The Wrong Key — Quiet Trouble" (canlıda 830 aynı adda).

**Yerel veritabanında sonuç:**

| | Sayı |
|---|---|
| Yüklenen metin | **157** = 155 + 2 bölümlü kitap (Great Expectations, Sense and Sensibility). Hepsi kapalı |
| Seviye | A1 50 · A2 47 · B1 32 · B2 10 · C1 18 (2 kitap eksik: aşağıda) |
| Soru | 915: 732 çoktan seçmeli, 183 D/Y. Her soruda tek doğru cevap; etiketli soru 0 |
| D/Y'de doğru cevabı "False" olan | 160 |
| Bölüm | 26 (14 + 12), her birinde 5 soru |
| Kapak adresi boş | 91 (kapaklar 18. işte) |
| Okuma süresi 0 | 0 |
| Adres (slug) çakışması | 0, hem yerelde hem canlıda |

**Bekleyen iki kitap:** Forty-Five Minutes (Owens) ve Four Hundred Metres (Zatopek). Özetleri 629 ve 587 karakter; `ReadingTexts.Summary` alanı canlıda da 500 karakter. Araç artık bunu baştan söylüyor (önceden yükleme Postgres'te patlıyordu). **Ekip iki özeti 500 karakterin altına indirmeli.**

**Ekibe yeni sorular:**
1. **Başlangıç paketi işareti:** paketteki 19 metin `IsStarterPack: true` diyor (14 A1, 5 A2). Açıldıklarında bunlar herkese ücretsiz olur. Eski derlemelerde (45, 47) ilk metin kuralı "en kısa açık metin" olduğu için de **"Onions Are Not Sad" (202 kelime) A1'in ilk metni olur** (bugün Two Cups, 217). Öneri: canlıya yüklerken işaret paketten alınmasın, hepsi hayır girsin; başlangıç paketi ayrı karar olsun. Mehmet ve ekip.
2. **Dizi bağlantısı:** The Shelter on Mill Road (8 bölüm), Boat Four (8), mini kitaplar (2 × 5 bölüm) ve Where That Feeling Came From (6) ayrı metinler olarak girdi; dizi ve bölüm sırasına bağlanmadı. Araç yapılandırma başına tek dizi bağlıyor. Hangi dizilerin "dizi" olarak görüneceği ekip kararı; karar gelince dizi başına küçük bir betik.
3. **Parti 1:** 20 A1 metin şimdilik **paketteki gövdeyle** yüklendi. Ekibin düzeltilmiş gövdeleri (`veri_2026-11-30_parti1/metinler_duzeltilmis.md`) Mehmet'in onayını bekliyor; onay gelince bu 20 metnin gövdesi değiştirilir.

## Sırada
4. Yerel deneme, üç dosya:
   - çok kayıtlı: `Tekiller - Spotlight A1 - 2 Parca`;
   - bölümlü: `Literature - Great Expectations (Bolumlu)` (`import_books.py`);
   - D/Y ağırlıklı: bir ülke kataloğu.

   Yerel veritabanına yüklenir, uygulamada bir metin açılıp quiz çözülür.
5. Tam yerel yükleme. Parti 1'in 20 A1 metni `veri_2026-11-30_parti1/metinler_duzeltilmis.md`'deki gövdeyle; iki ad çakışması için geçici ad.
6. Canlıya kapalı yükleme yalnız Mehmet'in "yap"ıyla.
