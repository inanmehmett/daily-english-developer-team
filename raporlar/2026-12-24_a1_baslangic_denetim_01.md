# A1 başlangıç yolculuğu, editoryal denetim 01: ekip cevabı (24 Ara 2026)

**Kaynak:** ChatGPT editoryal denetimi (içerik sürümü 2026-12-24, ön sürüm). Puanlar (/95, ses hariç): 1275 83 · 1276 78 · 1278 76 · 1277 72. Dördü de korunur; metinler topluca yeniden yazılmaz. **Onay:** canlı değişiklik Mehmet'in "yap"ıyla.

## 1. "Kalıp kelimelere bölünüyor" (P1 denmişti): GEÇERSİZ
Betikte kalıp kelime kelime yazılıyor, ama okura öyle gösterilmiyor. Sunucu yan yana aynı karşılığı taşıyan kelimeleri tek kalıp olarak döndürüyor (`ReadingTextData.ContextGlossPhraseAsync`), uygulama bütün kalıbı işaretliyor (`_applyServerPhraseSpan`): "next"e dokunan "next door = yan eve" görür. Koddan okundu; telefonda bir kez görüntüyle doğrulanacak (next door, good morning, lights go out).
**Kalan gerçek iş (küçük):** tek kelimelik üç açıklama dili: `her = (bayan) onun`, `did/does = (yardımcı fiil)`, `don't = (olumsuzluk eki)`. Öneri Tomris'ten; toplu değişiklik yok.

## 2. Kabul edilenler
| Metin | İş | Yeni hâl |
|---|---|---|
| 1278 S3 | "Ben ate the biscuits from the box" metinden kesin çıkmıyor | "Mr Ross opens the box on Tuesday evening." → True |
| 1278 S5 | Finali ölçmüyor | "Why does Mr Ross give Nora chocolates?" doğru: "He wants her to keep his secret." |
| 1277 S2 | Mumların koridordan geldiği yazmıyor | "What does Nina bring back?" |
| 1277 | Balon: grey box, switch, "switch is down" | elektrik kutusu · şalter · şalter inik |
| 1278 | crumbs, boss, empty, voice, wife, expensive | elle balon yok; canlı sözlükteki karşılığı okunacak, yanlışsa elle yazılacak |
| 1275 S2 | Soru metinden zor | "Is the chicken and rice Leo's dinner or Mrs Hill's dinner?" (Charles bakar) |

## 3. Metin önerileri: şimdilik uygulanmaz
ChatGPT'nin kendisi de önerilerini "daha zor olabilir" diye işaretledi. Metin değişirse o paragrafın sesi ElevenLabs'te yeniden üretilir. Önce okur verisi.

## 4. Ses
- Kayıtlar A1 için zaten %15 yavaş üretildi (`jobs.tsv`: 0,85). Uygulama cümle aralarına 0,35 sn ekliyor. **Okurun duyduğu gerçek hız: 1275 112 · 1276 107 · 1278 110 · 1277 110 kelime/dk.** Pakette yazılan 124–128 bu arayı saymıyordu; düzeltildi. ChatGPT'nin 100–110 hedefi büyük ölçüde zaten tutuyor.
- Okuyucuda 0,75 / 1 / 1,25 hız seçeneği var.
- Sesler: `G17S…` Christopher, `yj30…` Jessa, `apqg…` Amsdell, `JBFq…` George.
- Dinleme örnekleri (jeton harcanmadan, mevcut kayıttan): A bugünkü, B %10 yavaş, C cümle arası +0,6 sn.

## 5. ElevenLabs kuralı (Mehmet, 24 Ara 00:40: "yeniden üretmeden bana danış")
**Sesi üretilmiş hiçbir metin, bir cümlesi bile, Mehmet'e danışılmadan yeniden üretilmez.** Danışırken: hangi metin, neden, kaç karakter, tahmini maliyet, kalan kota. Hız ve ara denemeleri mevcut kayıttan (ffmpeg) yapılır. Bugün 55 aktif metin ElevenLabs sesli. Dört başlangıç metninin üretim maliyeti kaydı 1.622 birim (3.838 karakter).

## 6. Hipotezler (veri paketiyle bakılır)
Duraklar arası geçiş, quiz başarısı, kritik kelime dokunması, 2. duraktan sonra ücretsiz sınıra takılma, onboarding ilgi alanı ile ilk yolculuğun uyumu. 60–100 kelimelik ilk hikâye: ayrı deneme, metin siparişi ve ses maliyeti Mehmet'e sunulur.
