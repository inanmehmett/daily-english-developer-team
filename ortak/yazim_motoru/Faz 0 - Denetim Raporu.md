# Faz 0 — Denetim Raporu (Kütüphane v2)

**Tarih:** 25 Temmuz 2026 · **Kapsam:** 81 paket (Teslim Paketleri 56 + v2 25)

## 1. Kapak yolu denetimi — ✅ kapandı
- `New in Town S1E8`: META `…-the-neighbours-radio.png` diyordu, diskte `new-in-town-s1e8.png` var → META düzeltildi.
- `Second Chances S1E1 v2`: kapak v2 klasöründe yoktu → üretildi.
- Kalan 79 paket: yol ↔ dosya eşleşmesi doğru.

## 2. TR–EN hiza denetimi — ✅ temiz
81 paketin tamamında paragraf sayısı birebir; cümle sayısı sapması %12 eşiğinin altında. Uygulamanın cümle bazlı çeviri/eşleme katmanı için risk yok.

## 3. Seviye — cümle uzunluğu ekseni
Ortalama cümle uzunluğu tavanları (A1 9 · A2 11 · B1 14 · B2 18 · C1 serbest). Tavanı aşan **4 paket**:

| Paket | Etiket | Ort. cümle | Karar |
|---|---|---|---|
| Second Chances S1E8 | B1 | 15.2 | → **B2** (sezon zaten B2'ye taşınıyor) |
| Second Chances S1E11 | B1 | 14.4 | → **B2** (aynı) |
| Game Day - The Marathon | B1 | 15.6 | → **B2** *(veya 6-8 cümle bölünerek B1'de tutulur)* |
| Room 214 S1E10 | B1 | 16.5 | → finalde bölme revizyonu; B1 korunacak |

Diğer 77 paket tavan içinde.

## 4. Üç eksenli etiketleme — kalan iş
Kelime ve sözdizimi eksenleri ölçüldü. **İma ekseni** otomatik ölçülemez (insan/AI okuması gerekir). Story Engine v3 §5'e göre nihai etiket en yüksek eksene göre yazılır. Bilinen sonuç: **Second Chances S1 komple B2** (ima ekseni C1'e yakın); Coffee Shop A2 etiketi ima ekseninde B1'e yakın → "A2 (köprü)" olarak işaretlenmeli.

## 5. Yapılacaklar (sıradaki tur)
- [ ] Second Chances 12 paketin TextLevel → B2
- [ ] Coffee Shop 12 paket → "A2 · köprü" etiketi
- [ ] Room 214 E10 ve Game Day - The Marathon: uzun cümle bölme revizyonu
- [ ] Kalan paketlerde ima ekseni okuması (parti parti)
