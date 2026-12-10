# Teslim Paketi Formatı — Reading Text / Seri

`import_packages.py` bu formatı **birebir** parse eder. Alan etiketleri (`**Field:**`)
ve bölüm başlıkları (`## SUMMARY` …) sabittir; değişirse parser o alanı atlar.
Paket başına **tek `.md`** = tek bölüm/hikâye. Kapaklar `kapaklar/` alt klasöründe.

## Şablon (kopyala)

```markdown
# TESLİM PAKETİ — <Koleksiyon> S1E<n>

## META
- **Title:** Box Number Twelve
- **TextLevel:** A1 · **TextLanguage:** EN · **TranslationLanguage:** TR
- **Category:** New in Town · **Author:** Daily English Originals
- **Slug:** `new-in-town-s1e1-box-number-twelve`
- **IsStarterPack:** true · **IsActive:** false
- **WordCount:** 308 · **EstimatedReadingTimeInMinutes:** 4
- **ImageUrl/IconUrl:** `kapaklar/new-in-town-s1e1.png`

## SUMMARY (EN)
Tek paragraf özet.

## ORIGINAL TEXT (EN)
İngilizce metin. Paragraflar arasında **boş satır** — aynen korunur.

Sonraki paragraf.

## TRANSLATION (TR)
Türkçe çeviri. Aynı paragraf yapısı (metne bastırma, paketteki çeviri esas).

## VOCABULARY
| OriginalWord | TranslatedWord | ExampleSentence (metinden) | WordLevel |
|---|---|---|---|
| box | koli / kutu | There were twelve boxes. | A1 |
| corner | köşe | She put it in the corner. | A2* |

## QUIZ (4 soru · PassingScore %60 · süre limiti yok)

**1. MultipleChoice** — What is different about box twelve?
- A) It is very big
- B) It is old and says HOME ✓
- C) It is empty
- D) It is from the shop
- **Explanation:** Metinden alıntı.

**2. TrueFalse** — Maya opens all twelve boxes tonight.
- **Cevap:** False
- **Explanation:** Metinden gerekçe.

**3. FillInTheBlank** — The new flat was big and ______.
- **Cevap:** empty
- **Explanation:** Kelime vocabulary listesinden.
```

## Parser hangi alanı nasıl okur

| Alan | Kaynak | Not |
|---|---|---|
| Title / Author | `**Title:**` / `**Author:**` | ` · ` ile biten değere kadar |
| TextLevel, vocab WordLevel | ilk `A1..C2` token | `A2*` → `*` atılır |
| Slug | `**Slug:**` backtick içi | aynen kullanılır (değiştirme) |
| IsStarterPack | `startswith('true')` | parantezli not tolere edilir ama **temiz `true`/`false` gönderin** |
| WordCount / ReadingTime | `**WordCount:**` / `**EstimatedReadingTimeInMinutes:**` | tam sayı |
| Kapak | `**ImageUrl/IconUrl:**` → `kapaklar/<x>.png` | basename `/images/readingtexts/<x>.png` olur; ImageUrl=IconUrl |
| Summary / OriginalText / Translation | `## SUMMARY` / `## ORIGINAL TEXT` / `## TRANSLATION` | başlık sabit ( `(EN)` eki serbest) |
| Vocab | `## VOCABULARY` tablosu | 4 sütun; başlık/ayraç satırları atlanır |
| Quiz | `## QUIZ` | aşağıya bak |

**Quiz kuralları**
- Soru başlığı: `**N. Type**` — Type tam olarak `MultipleChoice` \| `TrueFalse` \| `FillInTheBlank`.
- Soru metni `— ` sonrası; opsiyonel `*(alt-metin)*` etiketi atılır.
- MultipleChoice: `- A) …` şıkları; doğru şıkta **tek `✓`** (satır sonunda).
- TrueFalse: `- **Cevap:** True|False` (şıklar otomatik True/False).
- FillInTheBlank: `- **Cevap:** kelime` (tek doğru cevap). Boşluk `______`.
- `- **Explanation:** …` her soruda.
- Points otomatik: `100 / soru sayısı` (4 soru → 25, 5 soru → 20).

## md'de OLMAYAN (importer config'inden gelir)
`configs/<koleksiyon>.json`:
- Kategori adı + açıklaması
- Series `slug` / `title` / `description` / koleksiyon kapağı / `sequential`
- **Bölüm sırası = config'teki dosya sırası** (serili: E1…En; seçki: örn. seviye A1→C1)
- `sequential`: serili anlatı → `true` (önceki bitmeden kilit); bağımsız seçki → `false`

## Kayıt davranışı
- Tüm bölümler `IsActive=false` eklenir; sezon tamamsa sonda toplu `UPDATE … IsActive=true`.
- Vocabulary global sözlüğe `ON CONFLICT (OriginalWord, LanguageCode) DO NOTHING` — aynı kelime tekrar eklenmez (ReadingTextId'ye bağlanmaz).
- Re-runnable: her şey `Slug`/`Series.Slug` ile guard'lı; tekrar çalıştırmak güvenli.
