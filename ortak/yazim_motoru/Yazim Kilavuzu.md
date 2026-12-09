# Yazım Kılavuzu — Daily English Kütüphanesi

**Kapsam:** Tüm İngilizce metinler ve Türkçe çeviriler. Story Engine v3 ile birlikte uygulanır. Çelişki halinde: Anayasa (v3 §1) > bu kılavuz > seviye spesifikasyonu.

---

## 1. Dil standardı

- **British English**, istisnasız. `colour · neighbour · realise · metre · programme · practise (fiil)`.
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

`PACKAGE_FORMAT.md` esastır. Ek kurallar:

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
