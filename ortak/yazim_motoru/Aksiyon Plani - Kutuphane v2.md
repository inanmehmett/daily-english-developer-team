# Aksiyon Planı — Kütüphane v2 (Story Engine v3 uygulaması)

**Durum:** Hacim üretimi durduruldu. Elde 60 paket var; ön sayfa vitrini yeniden kurulacak. Sıra: pilot → test → sezon → hacim.

---

## FAZ 0 — Temizlik ve etiketleme (üretim yok)

| İş | Çıktı | Süre |
|---|---|---|
| Seviye taraması: 60 paket, üç eksen (kelime/sözdizimi/ima) | Etiket düzeltme listesi | 1 gün |
| Yazım standardı: British English, `Mrs Pike`, tik ifadeler sabit | `Yazım Kılavuzu.md` + toplu mekanik geçiş | 1 gün |
| Bilinen hatalar: Second Chances takvimi (hafta→10 gün), `till` çevirisi, quiz açıklama dili | Düzeltilmiş paketler | yarım gün |
| Raf mimarisi: Ön Sayfa / Seviye Rafları / Edebi Seçki | Katalog v1.1 | yarım gün |

**Çıkış kriteri:** hiçbir pakette yanlış seviye etiketi, karışık yazım standardı ve bilinen mantık hatası kalmaması.

---

## FAZ 1 — Üç pilot (yalnızca E1)

Üç farklı motor, üç farklı duygu, üç farklı seviye. Sezon yazılmaz.

**A · "Room 214" — B1 · con/gerilim · duygu: korku+arzu**
Kahraman: Lena, bir sahil otelinde yeni resepsiyonist — kendisi olmadığı biri olarak. İstek: 214 numaralı odanın kasa anahtarı. Engel: gece müdürü Bay Foss, herkesi tanır ve hiçbir şeyi unutmaz. Saat: misafir altı gün sonra dönüyor. Bölüm sonu: koridorda biri onu gerçek adıyla selamlıyor.
Runner: otelin bozuk asansör zili. B hattı: Foss'un kendi sırrı (fazla mesai kayıtları).

**B · "The Fourth Bake" — A2/B1 · hırs/rekabet · duygu: hırs**
Kahraman: Deniz, 19, fırın çırağı; ulusal yarışmada üç turdan geçti. İstek: dördüncü turu kazanmak. Engel: ustasının oğlu Kerem — daha iyi değil, daha korunaklı. Saat: yarışma cumartesi. Bölüm sonu: gece maltı biri değiştiriyor ve Deniz bunu kimseye söylemiyor.
Runner: jüri üyesinin her seferinde aynı soruyu sorması. B hattı: ustanın kimi seçeceği.

**C · "Night Shift" — B2 · adaletsizlik/thriller · duygu: adaletsizlik**
Kahraman: Sevgi, gece vardiyası hemşiresi. İstek: ilaç kayıtlarındaki örüntüyü kanıtlamak. Engel: kıdemli hemşire Marta — sevilen, güvenilen, dokunulmaz. Saat: denetim yedi gün sonra. Bölüm sonu: eksik ampuller Sevgi'nin dolabında bulunuyor.
Runner: her gece aynı hastanın uyumadan beklemesi. B hattı: Marta'nın evdeki durumu (bir sahne, Sevgi yok).

**Çıktı:** 3 tam teslim paketi + 3 kapak. Süre: 2 gün.

---

## FAZ 2 — Soğuk okur testi

5 okur × 3 pilot. Sorular: bitirdin mi · 2. bölümü ister miydin · aklında kalan cümle.
**Eşik: 5'te 4 "isterim".** Geçen pilot(lar) sezona alınır; geçmeyen arşivlenir.
Üçü de geçmezse: özgün dizi hattı durur, strateji gerçek olay/merak içeriğine döner (§ Story Engine v3 §8).
Süre: 3-5 gün (okur bulma dahil).

---

## FAZ 3 — Kazanan pilotun sezonu

10 bölüm (12 değil — daha sıkı yay, daha az dolgu).
Sezon mimarisi Serial Craft v2 §9'a göre; her bölüm 10 maddelik kontrolden geçer.
Yayın: sezon 10/10 bitmeden yayına açılmaz; sonra haftada 2 bölüm.
Süre: 6-8 gün.

---

## FAZ 4 — Tür genişlemesi (kütüphane mimarisi hedefi)

Sıralama, ticari değeri en yüksek türden başlar:

1. **Gerilim/con** — en yüksek çekim gücü, en yüksek tamamlama oranı beklentisi.
2. **Romantik** — en yüksek dönüşüm; Second Chances v2 revizyonu bu fazda yapılır.
3. **Rekabet/hırs** — A2 seviyesinde en kolay okunan aksiyon; alt seviye boşluğunu doldurur.
4. **Gizem** — Lighthouse zaten uyumlu; S2 aynı motorla yazılır.
5. **Slice-of-life** — Coffee Shop ve New in Town; yas kotası bu iki koleksiyonda tükenir.

**Hedef kütüphane (12 ay):** 5 dizi × 10-20 bölüm + 40 tekil. Ama her adım pilot kapısından geçer.

---

## Seviye dağılımı hedefi (rafların dengesi)

- **A1:** %10 — yalnızca slice-of-life ve rekabet; ima kotası 0.
- **A2:** %25 — slice-of-life, rekabet, hafif gizem.
- **B1:** %30 — con/gerilim, romantik, gizem. **Vitrinin merkezi burası.**
- **B2:** %25 — thriller, dram, romantik.
- **C1:** %10 — Edebi Seçki; ön sayfada görünmez.

---

## Kadans ve para

- Abonelik vaadi: **arşiv değil, yayın akışı** — "her salı yeni bölüm".
- Sürdürülebilir kadans: ayda 8-12 bölüm. Bunun altına düşerse abonelik modeli tutmaz.
- Ödeme duvarı: her dizinin E1-E3'ü ücretsiz (`IsStarterPack: true`), E4'ten itibaren ücretli.
- Churn riski #1: yanlış seviye etiketi (Faz 0 bunu kapatır).
- Kalite riski #1: hacim artınca sesin bozulması. Panzehir: 10 maddelik kontrol pazarlığa açık değildir.

---

## Karar noktaları

1. **Şimdi:** Faz 0 mı, doğrudan Faz 1 (pilotlar) mı? Öneri: pilotlar — çünkü asıl soru "içerik çekiyor mu", temizlik onu değiştirmez.
2. **Faz 2 sonrası:** hangi dizi sezona girer.
3. **Faz 4 başında:** Second Chances revize mi edilir, arşive mi kalkar.
