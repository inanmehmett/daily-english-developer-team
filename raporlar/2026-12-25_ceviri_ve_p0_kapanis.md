# Çeviri ve P0 kapanış raporu (25 Ara 2026, gece)

Hepsi canlıda, Mehmet'in açık sözüyle. Mağazaya bir şey gönderilmedi.

## 1. Cümle çevirisi düzeltmesi (madde 27)
- **Canlı doğrulama:** listedeki 173 satırın 173'ü yeni metni taşıyor (170 ayrı cümle).
- **Değişen kayıt:** `SentenceTranslations` içinde 170 satır, `TextNormHash` ile bulundu. Liste: `raporlar/2026-12-25_ceviri_duzeltme_listesi.csv`.
- **Yedek ve geri alma:** yedek tablo `_Backup_SentenceTranslationFix_2026_12_25` (170 satır). Geri alma betiği `SentenceTranslationFix173_2026_12_25_REVERT.sql` (dal `chore/sentence-translation-fix-173`).

## 2. Jane Eyre tanıtım metni (28(a))
- **Değişen kayıt:** 1041'in `DescriptionTR`, `DescriptionEN` ve `Summary` alanları.
- **Yedek ve geri alma:** yedek tablo `_Backup_JaneEyreIntro_2026_12_25`. Geri alma betiği `JaneEyreIntroFix_2026_12_25_REVERT.sql`.

## 3. İndirilen kitapta çeviri (#95, madde 24)
- **Canlı:** Railway `cb7994a3` SUCCESS.
- **Doğrulama:** en çok okunan 20 metinde paketteki çeviri sayısı manifestle aynı, 545 = 545.
- **Geri alma:** tek commit revert.
- **Açık:** uçak modunda cümleye dokunma denemesi (Mehmet, premium cihaz).

## 4. Ses üretimi çeviri üretmiyor (#96, onaylı sıra 4)
- **Canlı:** Railway `f2d97e4b` SUCCESS, `/health` 200.
- **Değişiklik:** `AudioManifestService` yalnız kayıtlı çeviriyi okuyor ve çeviri üreten servise artık bağlı değil.
- **Testler:** `AudioGenerationNoTranslationTests` iki şeyi sınıyor: üretimden önce ve sonra çeviri satırları aynı; serviste çeviri üreten bağımlılık yok. Tüm sunucu testleri 2380 geçti, 3 atlandı.
- **Geri alma:** tek commit revert.

## 5. P0 cümleleri: 1030, 841, 1041 (28(b))
Takvim (TR saati): betik 23:24, üretim 23:26:25–23:27:16 (51 sn). Ekip incelemesindeki a–f adımları sırayla uygulandı.

| Adım | Sonuç |
|---|---|
| a | Komut satırından `generate-audio 1030 841 1041`, ses belirtilmeden (ses ataması değişmedi). |
| b | Kod `master` (`f2d97e4b`) üzerinden çalıştı; `merge-base --is-ancestor` ile doğrulandı. |
| c | Depo `r2`. Her metinden bir klip R2'de 200 döndü; yok olan bir anahtar 404 döndü. Google anahtarı tanımlı. |
| d | Betik commit edildi. `audio-status` eksik sayısı tam 4, 1, 2. |
| e | Üretimden sonra 654/654, 109/109, 805/805. Değişen klip tam 7; öteki 1.562 klibin kimliği, adresi ve özeti aynı. |
| f | Çeviri tablosu 2770 → 2777 (yalnız 7 yeni kayıt), üretimde artış 0. Metin başına üst sınırlar (7, 3, 10) bu yüzden tutuyor. |

- **Değişen klipler (Id):** 21131, 21180 (1041/38, 87); 26028, 26029, 26036, 26037 (1030/58, 59, 66, 67); 33126 (841/104).
- **Ses denetimi (ölçümle):**
  - Ses düzeyi komşu cümlelerle aynı aralıkta: 1030 için −19,1…−22,4 LUFS (komşular −19,2…−22,8); 841 için −18,7 (−20,2 / −17,6); 1041 için −17,9 / −18,0 (−16,8…−18,1).
  - Hız (karakter/saniye) komşularla aynı aralıkta.
  - Baş ve sonda kesik yok.
  - Kulakla dinleme yapılmadı.
- **Kelime zamanı: KAPANDI.** Mehmet'in onayıyla metin metin `--reading-text-id` verilerek yazıldı. Kuru çalışma 4, 2, 2 klip; yazma da aynı sayılar, 0 red. Canlıda 8 klibin zamanı dolu (`forced-align`) ve sözcük sayıları cümlelerle tutuyor. Üç metinde zamansız klip 0.
- **Önceki not, kelime zamanı:** yeni 7 klipte kelime zamanı yok. Zaman ayrı bir adımda, `scripts/align-word-timings.py --apply --prod` ile yazılıyor (ücretsiz, yerelde çalışıyor). Kuru çalışmada 7 klibin 7'si doğrulamadan geçti. Canlıya yazma olduğu için Mehmet'in onayı bekleniyor.
  - 841'de bu işten önce de zamansız olan bir klip var: 33123 (101. cümle, "When we found them."). Betik metin bazında çalıştığı için 841'de o klip de hizalanır.
- **Yedek ve geri alma:** yedek tablolar `_Backup_P0Sentences_2026_12_25_Chapters`, `_Texts`, `_Clips`, `_Glosses`. Geri alma betiği `P0SentenceFixes_2026_12_25_REVERT.sql`; eski klip satırlarını da geri koyuyor.

## 6. 1073, 27. cümle (28(c))
- **Canlı:** `Twenty-three families, standing in straight lines, smiling at the camera.` / `Düz sıralar hâlinde durmuş, kameraya gülümseyen yirmi üç aile.`
- **Üretim:**
  - Tek istek, 73 karakter, ilk denemede başarılı.
  - Ses Christopher, `eleven_v4`; metnin geri kalanıyla aynı ayarlar ve seed (stability 0,5, similarity 0,8, seed 1073, tempo 0,90, loudnorm −16).
  - `previous_text` olarak 25. cümle verildi.
  - Yeniden deneme yapılmadı.
- **Denetim:**
  - Ses düzeyi −17,4 LUFS (komşular −17,1 / −18,6), tepe −1,9 dB.
  - Konuşma tanıma farkı yok, hizalama skoru 0,91, 10 kelimenin zamanı yazıldı.
  - Baş 140 ms, son 450 ms.
  - 0–24 numaralı klipler hattan yayındakiyle birebir aynı çıktı. 25 ve 27'ye dokunulmadı; boşluk farkı 10 ve 30 ms.
- **Değişen kayıt:**
  - Metin: `ReadingTexts` 1073 (`OriginalText`).
  - Çeviri: `SentenceTranslations` içinde 1 yeni satır (`05e47159…`).
  - Klip: `SentenceAudioClips` 86105 (adres `…/1a/1aff08d5….mp3`, 5630 ms).
  - Balon: `ContextGlosses` 225 ("lines" → sıra; 5. kelime, yalnız anahtar güncellendi).
  - Quiz 5021 ("twenty-three photos") değişmedi, yeni cümleyle çelişmiyor.
- **Doğrulama:** `audio-status` tam. CDN 200 döndü ve dosyanın md5'i yerel dosyayla aynı.
- **Yedek ve geri alma:** yedek tablolar `_Backup_Sentence1073Fix_2026_12_25_Text`, `_Clip`, `_Gloss`. Geri alma betiği `Sentence1073Fix_2026_12_25_REVERT.sql` (dal `chore/sentence-1073-fix`). Betik ve geri alma, kopya kayıtlarla yerelde denendi.

## Tüketim
| Servis | Önce | Sonra | Kalan |
|---|---|---|---|
| DeepL (ücretsiz plan) | 22.828 / 500.000 | 22.828 | 477.172 |
| ElevenLabs (Creator) | 73.960 / 121.480 | 73.992 | 47.488 (sıfırlanma 3 Oca 15:43) |
| Google TTS | — | 7 klip, 559 karakter | Kota konsoldan okunamadı (doğrulanmadı). |

ElevenLabs bu istek için 73 değil **32** karakter düştü (`character-cost` başlığı da 32).

## Kalan işler
1. Madde 30: bağlama göre çeviri (sunucu). 929/10 betiği hazırlanacak, çalıştırılmayacak.
2. #95 cihaz denemesi (Mehmet).
3. Veri dalları (`chore/sentence-translation-fix-173`, `chore/jane-eyre-intro-fix`, `chore/p0-sentence-fixes`, `chore/sentence-1073-fix`) gönderildi; PR açılmadı.
