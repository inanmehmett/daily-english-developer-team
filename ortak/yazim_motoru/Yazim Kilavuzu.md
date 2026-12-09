# Yazım Kılavuzu — Daily English Kütüphanesi

**Kapsam:** Tüm İngilizce metinler ve Türkçe çeviriler. Story Engine v3 ile birlikte uygulanır. Çelişki halinde: Anayasa (v3 §1) > bu kılavuz > seviye spesifikasyonu.

---

## 1. Dil standardı

- **Yazım standardı (v3.1, karar bekliyor):** Katalogdaki çoğunluk sayılıyor (kuyruk 55.5); yeni metinler çoğunluğa uyar. Sabit kurallar:
  - İngiltere'de geçen metin her zaman İngiliz yazımı (`colour · neighbour · realise · metre`).
  - Bir metinde ve bir dizinin bütün bölümlerinde tek yazım.
  - Ses ilkesi (1 Ara 2026): genel Amerikan aksanı, İngiltere'de geçen metinde İngiliz aksanı. Yazım da sesle aynı tarafta olur.
  - (Eski kural "British English, istisnasız" bu karar gelene kadar askıda.)
- Kısaltmalarda nokta yok: **Mrs Pike · Mr Ali · Dr Vale · St Anne's**.
- Tarih: `12 March 1987`. Saat: `8.15` yerine **`8:15`** (uygulama içi tutarlılık için).
- Para: `£11.40`. Ölçü: metrik (`sixty miles` gibi mesafeler İngiliz dünyasında kalabilir).
- Tırnak: çift tırnak `" "`. İç alıntı tek tırnak `' '`.
- Uzun çizgi: em dash `—`, boşluksuz değil **boşluklu** (`word — word`).

## 2. Diyalog ve karakter sesi

**Karakter sesi ritimle kurulur, imlayla asla.**

- ❌ `Aye · gonna · 'em · summat · innit` — lehçe imlası yasak.
- ✅ Lehçe/karakter: cümle uzunluğu, kelime seçimi, söz dizimi, neyi söylemediği.
- **Etiket kuralı:** sahnede 3 konuşan varsa her replik ya `said`-etiketli ya bir fiziksel eylemle çapalı olur. 2 kişilik sahnede etiket düşürülebilir.
- **Fiilsiz replik kotası** (`"City hair." / "Two."`): bölümde en fazla **3**, her birinin yakınında bir tam cümle.
- **Tik ifadesi kotası** (`Hmm · You know what? · Good, good`): bölümde en fazla **2**, sezonda toplam **8**. Fazlası karakter kurmaz, gürültü yapar.
- Aksan/yabancı dil: tarif edilir (`half in Portuguese`), taklit edilmez.

## 3. Yasaklı kalıplar (üslup tikleri)

Bölüm başına üst sınırlar:

- `which was …` ek cümlesi: **2**
- `Then he / Then she` ile başlayan cümle: **3**
- Tek cümlelik vurgu paragrafı: **4**
- Em dash `—`: **8** (paket dosyasının tamamında değil, hikaye metninde)
- Aynı sayının tekrarı (`eleven`, `four`): bir hikayede aynı sayı **en fazla 2 kez**; sayılar çeşitlendirilir.
- Saat damgası (`At ten… At eleven… At three…`): bölümde **3**. Fazlası metni tutanağa çevirir.

## 4. Sayı ve ayrıntı yoğunluğu

Spesifik ayrıntı güç verir, fazlası okuma hızını düşürür.

- **B1 ve altı:** 200 kelimede en fazla **3 sayısal ayrıntı** (saat, adet, tarih).
- **B2+:** serbest, ama tek paragrafta 3'ten fazla sayı yok.
- Kültüre özgü terim (`whist drive · Ordnance Survey · una corda`): **B2 altında 200 kelimede en fazla 1**, ve bağlamdan anlaşılır olmalı.

## 5. Zamir netliği

Aynı cinsiyetten iki karakter sahnedeyse `she/he` zinciri kurulmaz: üçüncü cümlede isim tekrar edilir. (Sara/Nina, Emma/Rosa, Nora/Alice sahneleri bu kuralın hedefidir.)

## 6. Türkçe çeviri kuralları

- **Cümle sınırları 1:1 korunur.** İngilizce bir cümle Türkçede iki cümleye bölünmez, iki cümle birleştirilmez — uygulamanın cümle bazlı çeviri/eşleme katmanı buna dayanır. Bu kural teknik zorunluluktur, üslup tercihi değil.
- Paragraf boşlukları birebir korunur.
- Tik ifadelerinin sabit karşılıkları: `Hmm → Hımm` · `You know what? → Biliyor musun?` · `Good, good → İyi, iyi` · `Aye → Evet`.
- Aşırı kullanılan çeviri kelimeleri (`adamakıllı · epey · pekâlâ`): bir hikayede en fazla **2** kez.
- Terim doğruluğu: `till = kasa (çekmece)`, `cash register = yazarkasa`. Otel/tiyatro/tıp terimlerinde uydurma karşılık yok.

## 7. Paket biçimi

`PACKAGE_FORMAT.md` esastır (dosya aranıyor, kuyruk 55.3; bulunamazsa siparişin teslim biçimi esas alınır). Ek kurallar:

- `IsStarterPack`: yalnızca `true` / `false` — parantezli açıklama yazılmaz.
- `ImageUrl/IconUrl` yolu, `kapaklar/` klasöründeki **gerçek dosya adıyla** birebir aynı olmalı (slug'la aynı olması şart değil, ama dosya var olmalı).
- Quiz açıklamaları: alıntı İngilizce, açıklama Türkçe.
- Vocabulary `ExampleSentence`: metinden **birebir** alınır, kısaltılmaz.

## 8. Yayın öncesi mekanik kontrol

1. British English taraması (`color/neighbor/realize/Mr./Mrs.`)
2. Tik ve kalıp sayımı (§3 kotaları)
3. TR cümle sayısı = EN cümle sayısı
4. Kapak dosyası var mı, yol doğru mu
5. `IsStarterPack` temiz mi
6. Seviye etiketi üç eksene göre doğru mu (Story Engine v3 §5)
7. Sesli okuma taraması: parantez, simge, 35+ kelimelik cümle (§10)
8. Ad ve açıklama sınırları: 22 / 30 / 32 / 140–200 / 90 karakter (§9)

## 9. Ad ve açıklama (v3.1; Mehmet'in Kasım 2026 kararlarından)
**İngilizce ad**
- En çok ~5 kelime, 32 karakter.
- İki noktalı, iki parçalı ad yok. "The Man Who…", "The Girl Who…" kalıbı yok.

**İngilizce alt satır**
- En çok 30 karakter; adı tekrar etmeyen tek somut merak bilgisi.

**Türkçe ad**
- En çok **22 karakter** (boşluk dahil). Uygulama kartında taşmaz.
- Türk bir editörün koyacağı kitap ya da dergi adı; çeviri ya da açıklama değil.
- **Duygu uyandırır, gülünç durmaz.** Zekice kurulmuş, yapay duran ad yok. Mehmet'in reddettikleri: "Yanılan Eller", "Yazsız Yıl", "Fil Neden Satrançta?", "Kırık Tekne". Çoğu zaman sade ad daha iyidir: "İki Bardak Çay", "Finalde Yedek", "Son Otobüs".
- Sonu ya da sırrı söylemez. İstenmeyen yan anlam taşımaz.
- Ad, metnin bütününden bir sahneye ya da temaya dayanabilir; yalnız özete bakılarak "yanlış" denmez.

**Türkçe açıklama**
- A1–A2'de en çok 140, B1 ve üstünde 200 karakter.
- Metni açtıran soruyu sorar, sonu söylemez, övgü sözcüğü kullanmaz ("harika", "muhteşem" yok).
- Gerçek olaysa gerçek olduğu anlaşılır. Metnin içeriğiyle birebir tutarlıdır.

**Merak cümlesi (NextHook):** Türkçe, en çok 90 karakter, sonraki metne geçiren tek soru ya da görüntü.

**Onay:** var olan bir metnin adı değişecekse önce/sonra Mehmet'e gösterilir.

## 10. Sesli okuma (v3.1)
Metinler ElevenLabs ile cümle cümle seslendiriliyor; her cümle ayrı klip.
- **Cümle uzunluğu:** tek cümle 35 kelimeyi geçmez, B2 ve üstünde bile. Uzun cümle klipte nefessiz okunur.
- **Sayılar:** A1–A2'de yazıyla (`three`), yıllar rakamla (`1987`). Ondalık ve kesir A2 altında yok.
- **Kısaltma ve simge:** `&`, `%`, `etc.`, `e.g.` yok; yazıyla. Para ve ölçüde birim kelimesi tercih edilir (`five pounds`).
- **Parantez yok.** Sesli okumada kaybolur; ya cümleye girer ya çıkar.
- **Dil sürçtüren diziler yok:** art arda benzer sesler, 4'ten uzun liste, aynı kelimeyle başlayan üç kısa cümle.
- **Diyalogda konuşan değişince yeni paragraf.** Ses ve vurgu paragrafla ayrılır.
- **Yabancı ve özel adlar:** ilk geçişte telaffuzu tahmin edilebilir olsun (Öğrenen Okur §5). Zor ad gerekiyorsa üretim notuna okunuşu yazılır (`Siobhán = shi-VAWN`).
- **Kontrol:** yayın öncesi mekanik kontrole (§8) "parantez, simge, 35+ kelimelik cümle" taraması eklendi.
