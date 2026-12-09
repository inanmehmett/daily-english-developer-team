# Öğrenen Okur Katmanı — Dil Edinimi Kuralları (Seviye Kartları eki)

**Neden:** Seviye Kartları zorluğu **sınırlar** (kelime, cümle, ima kotaları) ama okurun yeni bir dil öğrendiğini varsayarak **destekleme** kuralları eksikti. Bu katman her içeriğe uygulanır. İlke: metin, sözlüksüz ve çevirisiz okunabilir olmalı; dokun-çevir bir güvenlik ağıdır, tasarım aracı değil.

## 1. Anlaşılır girdi (i+1)
- Metnin **%97'si seviye içi** kelime hazinesinden (A1-B1). Seviye-üstü ≤3 kuralı geçerli.
- **Seviye-üstü kelime asla kritik yükü taşımaz:** kanca cümlesi, dönüm noktası ve kapanış cümlesi yalnızca seviye içi kelimelerle kurulur. Okur o 3 kelimeyi hiç anlamasa da hikayeyi eksiksiz alır.

## 2. Yeni kelimenin ilk görünüşü — üç destekten biri zorunlu
1. **Eylemle gösterim:** "She *knocked*. Three times, with her hand."
2. **Yakın eşanlam/açımlama:** aynı paragrafta seviye içi karşılığı geçer.
3. **Karşıtlık:** "Not tidy — *sorted*, which is different."
Desteksiz yeni kelime = revizyon. (Çeviri katmanına güvenmek yasak.)

## 3. Kelime geri dönüşümü (hikaye içinde aralıklı tekrar)
- VOCABULARY tablosundaki her kelime metinde **≥2 kez** geçer (farklı cümlede, mümkünse farklı biçimde).
- Dizilerde: bölümün 6 kelimelik setinin **2'si önceki bölümlerden geri döner** (sezon kütüğünde kelime haritası tutulur).
- Koleksiyon tekillerinde: koleksiyonun tema kelimeleri parçadan parçaya döner.

## 4. Kelime seti seçimi
- Öncelik: **yüksek frekanslı** kelimeler (okurun her yerde karşılaşacağı), sonra tema kelimesi.
- A1-A2'de TR okura şeffaf kelimeler (hotel, taxi, radio, tunnel) kota dışıdır — bedava anlaşılırlık.
- Quiz'de seviye-üstü kelime **sorulmaz**; FillInTheBlank her zaman vocabulary setinden ve metindeki cümleyle.

## 5. Özel isim ve telaffuz yükü
- Yeni özel isim: A1-A2 bölümde ≤3 · B1+ ≤5. (Okur içinden seslendirir; isim yükü işlem yükü demektir.)
- Karakter adları fonetik olarak basit (Emma, Ben, Foss ✓ · Siobhán, Nguyen ✗ — kullanılacaksa ilk geçişte okunuşu sahneye yedirilir).

## 6. Deyim ve kalıp politikası
- **A1-A2:** deyim yok; phrasal verb yalnızca en yaygınlar (get up, come back).
- **B1:** bölümde ≤2 deyim, ikisi de bağlamdan şeffaf.
- **B2:** ≤5 · **C1:** serbest.
- A1-A2'de sözdizimi kalıpları **bilinçli tekrar eder** (aynı yapı, farklı içerik) — kelimesi kelimesine cümle tekrarı değil, yapı aşinalığı.

## 7. Bilişsel yük dengesi
- Yeni kelime + yeni karakter + yeni mekan aynı paragrafta üst üste binmez; sahne başına en fazla iki "yeni" öğe.
- Zaman atlaması (cold open dahil) A1-A2'de metin içi işaretle verilir (*Last Sunday.*) — B1+ da öyle (zaten kural).
- Uzun bölümlerde (B2+) her ~300 kelimede bir "nefes paragrafı": kısa cümleli, bilinen kelimeli.

## 8. Ölçüm ve doğrulama (pipeline'a eklenen adım)
Yayın öncesi kontrole eklenir:
- [ ] Kanca/dönüm/kapanış cümlelerinde seviye-üstü kelime var mı? (olmamalı)
- [ ] Vocabulary setinin her kelimesi ≥2 kez geçiyor mu?
- [ ] Geri dönen 2 kelime işaretli mi (dizilerde)?
- [ ] Yeni kelimelerin ilk görünüşünde destek var mı?
- [ ] Özel isim ve deyim kotaları içinde mi?
