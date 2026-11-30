# Kayıt aracı: Eylül paketi (kuyruk 16) · ara rapor

**Kimden:** editör · **Durum:** 30 Kas 05:15 TR, adım 1–3 bitti, adım 4 (yerel deneme) sırada. Hedef Çar 2 Ara.
**Kod:** sunucu deposu, `feat/importer-september-format` dalı. Henüz commit ve PR yok. Değişen dosyalar:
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
2. **Çoktan seçmelilerde doğru şık dağılımı:** 568 sorunun **380'inde (%67) doğru cevap B**, 124'ünde C, 64'ünde A, hiçbirinde D değil.
   - Uygulama şıkları her seviyede karıştırmıyorsa (sunucu PR #21 B1 için karıştırıyor) okur bunu fark eder.
   - Yüklemede karıştırma mı yapılsın, ekip ve editör kararı. Önce uygulamanın hangi seviyelerde karıştırdığını kontrol ederim.
   - Boşluk doldurmaların 52'sinde de doğru cevap A.

## Sırada
4. Yerel deneme, üç dosya:
   - çok kayıtlı: `Tekiller - Spotlight A1 - 2 Parca`;
   - bölümlü: `Literature - Great Expectations (Bolumlu)` (`import_books.py`);
   - D/Y ağırlıklı: bir ülke kataloğu.

   Yerel veritabanına yüklenir, uygulamada bir metin açılıp quiz çözülür.
5. Tam yerel yükleme. Parti 1'in 20 A1 metni `veri_2026-11-30_parti1/metinler_duzeltilmis.md`'deki gövdeyle; iki ad çakışması için geçici ad.
6. Canlıya kapalı yükleme yalnız Mehmet'in "yap"ıyla.
