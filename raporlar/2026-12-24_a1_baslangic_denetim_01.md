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

## 7. Kesin düzeltme listesi (24 Ara, ChatGPT onayladı; canlı için Mehmet'in "yap"ı beklenir)
**Quiz** (doğru şıkların yeri korunur; diğer sorular aynı kalır):

| Soru | Eski | Yeni |
|---|---|---|
| 1278 S3 | "Ben ate the biscuits from the box." False | **"Mr Ross opens the box on Tuesday evening."** True. Açıklama: Salı akşamı kutu açılıyor; Nora sesi ve ayakkabıları tanıyor: "It is Mr Ross." |
| 1278 S5 | "What is in the blue box on Wednesday?" | **"Who must not know about the biscuits?"** Ben / Nora / Nora's mother / **Mr Ross's wife** ✓. Açıklama: Notta yazıyor: "Please don't tell my wife." |
| 1277 S2 | "What does Nina bring from the hall?" | **"What does Nina bring back?"** şıklar ve açıklama aynı |

1278 S5, 2. bölümdeki ilk öneriden (`keep his secret`) farklı: o cümle A1 için ağırdı ve "secret" metinde yok. Yeni soru ve şıkların kelimeleri metinden, cevap nottan kesin çıkıyor. S3'ün True olması bir yan fayda: dört hikâyenin doğru/yanlış sorularının hepsinin cevabı False'tu.
1275 S2 (`Whose dinner`) bu listede yok; onaylanmadı, değişmez.

**Kelime balonları:** `raporlar/2026-12-24_a1_balon_duzeltmeleri.csv` (cümle, kelime, eski, yeni). Yan yana aynı karşılık = tek kalıp. "grey box" için gerçek anlam da korunuyor: gri kutu (elektrik kutusu). Eski sütunu yükleme betiğinden; canlıdan doğrulanacak. Kütüphane geneline yayılmaz.

## 8. Kapanan ve bekletilenler
- Kalıp konusu: editörün ekran görüntüsü doğru çıkınca kapanır; kütüphane taraması yok.
- Ses hızı: KAPANDI. Gerçek hız 107–112 kelime/dk; yavaşlatma ihtiyacı varsayılmaz.
- Bekler: hikâye cümleleri, sesler, kapaklar, kısaltma. Başlangıç sırası veriyi bekler.
