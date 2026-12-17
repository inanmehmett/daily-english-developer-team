# Atkı görselleri (gözlüksüz) · ekip talimatı · 17 Ara

**Mehmet (17 Ara):** "evet, atkı görsellerini üret". Leonardo jetonu onaylı. Editör oturumunda Leonardo yok; üretim tarayıcı oturumunda (`claude --chrome`).

## Neden
Derleme 54 denemesinde Mehmet: "gözlük ile atkı birbirinden bağımsız olarak takılıp çıkarılabilmeli." Görseller birikimli (`_0` yalın, `_1` gözlük, `_2` gözlük + atkı). "Yalnız atkı" görseli yok. Editör `_2`'den gözlüğü renk maskesiyle silmeyi denedi: her hayvanda elle maske gerekiyor ve kedide bile çerçeve gözle karışıyor. Bu yüzden yeni üretim gerekiyor.

## Ne üretilecek
Her hayvana bir yeni görsel: **`{hayvan}_3` = atkılı, gözlüksüz.**

## Yöntem
Eski atkı üretimiyle aynı yöntem, yalnız referans değişiyor:
- **Referans: hayvanın YALIN görseli (`_0`)**, gözlüklü olan değil. Atkı eskiden gözlüklü görselin üstüne eklendi; şimdi aynı atkı yalın görselin üstüne eklenecek.
- **Ayarlar:** Phoenix 1.0, Illustration, Quality, 1:1, 4 varyant, prompt geliştirme kapalı. **Image to Image, güç MID.**
- **İstem:** o hayvanın eski atkı satırındaki istemin aynısı. "Your Generations"ta "friendly <hayvan>" + "scarf" satırından kopyalanacak. Atkı rengi, örgüsü ve boyundaki yeri `_2`'dekiyle aynı olmalı.
- **"glasses" sözcüğü istemde hiç geçmesin.** "no glasses" yazma: Phoenix olumsuz istemleri yer yer dinlemedi (11 Ara, "daire yok").
- **Seçim ölçütü:** yüz ve poz `_0`'a, atkı `_2`'ye en yakın kare. 56 pt dairede atkı okunmalı.

| Hayvan | Referans (`_0`) | Eşleşecek atkı (`_2`) | Ne zaman |
|---|---|---|---|
| baykus | [baykus_0](https://cdn.leonardo.ai/users/dca886b9-387f-4b07-b91f-b7e9dbfd1e14/generations/1f1f5a25-b7db-6c70-a440-69e0907473e9/phoenix-v1.0_a_stunning_illustration_of_soft_gouache_children_s_book_illustration_portrait_av-1.jpg) | [baykus_2](https://cdn.leonardo.ai/users/dca886b9-387f-4b07-b91f-b7e9dbfd1e14/generations/1f1f5b39-3f69-6d40-9688-23bfc0a9c303/phoenix-v1.0_a_stunning_illustration_of_soft_gouache_children_s_book_illustration_portrait_av-2.jpg) · atkı sırasında 3. kare | şimdi |
| kedi | [kedi_0](https://cdn.leonardo.ai/users/dca886b9-387f-4b07-b91f-b7e9dbfd1e14/generations/1f1f5a26-0137-6130-b160-2ac711f5d15f/phoenix-v1.0_a_stunning_illustration_of_soft_gouache_children_s_book_illustration_portrait_av-1.jpg) | [kedi_2](https://cdn.leonardo.ai/users/dca886b9-387f-4b07-b91f-b7e9dbfd1e14/generations/1f1f5ad0-8c12-68e0-b7f7-1fd610a8009c/phoenix-v1.0_a_stunning_illustration_of_soft_gouache_children_s_book_illustration_portrait_av-2.jpg) · atkı sırasında 2. kare | şimdi |
| marti | [marti_0](https://cdn.leonardo.ai/users/dca886b9-387f-4b07-b91f-b7e9dbfd1e14/generations/1f1f5a26-75b4-6da0-b434-782c71c80d61/phoenix-v1.0_a_stunning_illustration_of_soft_gouache_children_s_book_illustration_portrait_av-2.jpg) | [marti_2](https://cdn.leonardo.ai/users/dca886b9-387f-4b07-b91f-b7e9dbfd1e14/generations/1f1f5ace-9cb2-6260-8a9a-061fad2d00b2/phoenix-v1.0_a_stunning_illustration_of_soft_gouache_children_s_book_illustration_portrait_av-1.jpg) · atkı sırasında 3. kare | şimdi |
| sincap | [sincap_0](https://cdn.leonardo.ai/users/dca886b9-387f-4b07-b91f-b7e9dbfd1e14/generations/1f1f5a6f-d46a-6e00-8042-2a8948ba42b1/phoenix-v1.0_a_stunning_illustration_of_soft_gouache_children_s_book_illustration_portrait_av-2.jpg) | [sincap_2](https://cdn.leonardo.ai/users/dca886b9-387f-4b07-b91f-b7e9dbfd1e14/generations/1f1f5acb-5565-64f0-9a12-6324e65540a9/phoenix-v1.0_a_stunning_illustration_of_soft_gouache_children_s_book_illustration_portrait_av-0.jpg) · atkı sırasında 4. kare | şimdi |
| penguen | [penguen_0](https://cdn.leonardo.ai/users/dca886b9-387f-4b07-b91f-b7e9dbfd1e14/generations/1f1f5a70-bfb5-6400-85e8-6d77e8fa89d7/phoenix-v1.0_a_stunning_illustration_of_soft_gouache_children_s_book_illustration_portrait_av-0.jpg) | [penguen_2](https://cdn.leonardo.ai/users/dca886b9-387f-4b07-b91f-b7e9dbfd1e14/generations/1f1f5ad4-8558-6eb0-a414-66b7a85fa00c/phoenix-v1.0_a_stunning_illustration_of_soft_gouache_children_s_book_illustration_portrait_av-2.jpg) · atkı sırasında 2. kare ("chunky" sırası) | **BEKLE:** kitaplı yeniden çizim (T000000000000000) bitince onun `_0`'ı referans |
| tilki | [tilki_0](https://cdn.leonardo.ai/users/dca886b9-387f-4b07-b91f-b7e9dbfd1e14/generations/1f1f5a26-4f1e-6ec0-9755-07944180d1a1/phoenix-v1.0_a_stunning_illustration_of_soft_gouache_children_s_book_illustration_portrait_av-0.jpg) | [tilki_2](https://cdn.leonardo.ai/users/dca886b9-387f-4b07-b91f-b7e9dbfd1e14/generations/1f1f5b36-fea8-6e70-8554-37aa64ed145a/phoenix-v1.0_a_stunning_illustration_of_soft_gouache_children_s_book_illustration_portrait_av-2.jpg) · atkı sırasında 4. kare | **BEKLE:** kitaplı yeniden çizim (T000000000000000) bitince onun `_0`'ı referans |

## Maliyet
- 11 Ara'da her üretim (4 varyant) 32 jetondu.
- 4 hayvan × 1 üretim = yaklaşık 128 jeton. Tutmayanlar için birer tur daha: en çok 256.
- Penguen ve tilki kitaplı çizimden sonra: +64–128.
- **Tahmin 200–400 jeton.** Kullanılan miktarı bu dosyaya yaz.

## Teslim
- Kesim rembg `isnet-general-use`, WebP 512 px, kare kesim `2026-12-12_avatar_kontrol_sayfasi.md` satır 20'deki değerlerle.
- Dosya: `assets/avatars/{hayvan}_3.webp`.
- **Kontrol sayfası:** 6 hayvan × 4 görünüm (yalın, gözlük, atkı, ikisi) × 4 zemin, 56 ve 150 pt. `raporlar/veri_2026-12-17_atki/` altına. Ekip bakar, Mehmet onaylar.

## Kod (editör, görseller onaylanınca)
- Sunucu #74: `HiddenItem.Normalize` gözlük → atkı bağını kaldırır.
- Uygulama:
  - Avatar 4 hâlde çizilir: 0 yalın, 1 gözlük, 2 ikisi, 3 yalnız atkı.
  - "Eşyalarım"da gözlük ve atkı ayrı ayrı takılıp çıkar.
  - Liderlik tablosu aynı maskeyi kullanır.
  - Kutu: atkı kazanıldığında gözlük takılı değilse "Kullan" yalnız atkıyı takar.
- **Kod hazır (17 Ara, yerel, push bekliyor):** sunucu `feat/avatar-scarf-independent` (c4eeed3f, #75 üstünde), uygulama `feat/item-scarf-independent` (fc791f78, #36 üstünde). Görseller gelmeden birleştirilmez: `_3` yoksa yalnız atkılı okurun dairesi boş çıkar.

## Üretim (17 Ara 17:40, ekip, Chrome'da Leonardo)
- **Harcanan: 128 jeton** (4 üretim × 32; bakiye 25.327 → 25.199). Tutmayan olmadı, ikinci tur gerekmedi.
- İstem: eski atkı istemi, "reading glasses" kısmı çıkarıldı, "with a bare face and clear eyes" eklendi. Negatif istemde "glasses, eyeglasses…" var.
- Referans: hayvanın `_0` görseli, Image to Image MID.
- **Seçilenler:**
  | Hayvan | Üretim | Kare |
  |---|---|---|
  | kedi | 1f1fa26b | av-1 |
  | martı | 1f1fa26f | av-2 |
  | sincap | 1f1fa270 | av-0 |
  | baykuş | 1f1fa273 | av-2 |
  Ölçüt: yüzü `_0`'a en yakın, atkısı belirgin olan kare.
- **Kadraj:** `2026-12-12_avatar_kontrol_sayfasi.md`'deki oranlar. 1536 px kaynaktan kırpılıp 512 px'e indirildi.
- **Kesim:**
  - Kedi ve sincap rembg `isnet-general-use` ile tek geçişte temiz çıktı (`kes.py`).
  - Baykuş ve martıda krem atkıyı ve beyaz gövdeyi arka planla karıştırdı. Bu ikisi rembg maskesinden başlatılan GrabCut ile yeniden kesildi; delikler dolduruldu, en büyük parça bırakıldı (`gc.py`).
  - BiRefNet bulutta bellek yetmediği için denenemedi.
- **Dosyalar:** `veri_2026-12-17_atki/{baykus,kedi,marti,sincap}_3.webp` (512 px). Kontrol sayfası `kontrol_atki.png`: 4 hayvan × (yalın, gözlük, gözlük+atkı, yalnız atkı) × krem ve koyu zemin, 56 pt daire.
- **Ekibin gördüğü:**
  - Kedi `_3`'te baş `_0`'dan biraz büyük; Image to Image kadrajı hafif kaydırmış. Kabul edilebilir.
  - Baykuşta kitap alt kenarda az görünüyor.
- **Kalan:**
  - Penguen ve tilkinin `_3`'ü, kitaplı yeniden üretimden sonra yapılacak.
  - Onaydan sonra editör dosyaları `assets/avatars/`'a koyar; kod dalı `feat/item-scarf-independent`.

## İkinci tur: baykuş ve martı (17 Ara 18:40–19:50, Mehmet 18:37 onayı)
**Neden:** İlk turdaki baykuş ve martı `_3`'ünde atkı, `_2`'dekinden farklıydı: `_2` krem örgü, `_3` çizgili ya da ekose. Gözlük çıkarılınca atkı da değişmiş gibi görünüyordu. Kedi ve sincap `_3` olduğu gibi kabul edildi.
- **Harcanan: 96 jeton** (3 üretim × 32; bakiye 25.199 → 25.103). Önceki turla birlikte toplam 224 jeton.
- **Baykuş:** referans `baykus_0`, istem "thick chunky plain cream cable-knit wool scarf, solid cream color with no stripes and no pattern". Üretim `1f1fa300`, kare `av-3`. Atkı `_2`'deki kalın krem örgüyle aynı.
- **Martı, deneme 1** (`1f1fa305`): düz krem; kazak yakasına döndü, `_2`'deki turuncu çizgiler yok. **Elendi.**
- **Martı, deneme 2:** referans `marti_0`, istem "short cream ribbed knitted wool cowl scarf with a few thin soft terracotta stripes, wrapped snugly around its neck only". Üretim `1f1fa3a7`, kare `av-1`. Krem fitilli örgü, ince turuncu çizgiler.
- **Kalan küçük fark:** martıda çizgiler `_2`'de yatay, `_3`'te dikey. 56 pt dairede ikisi de "krem çizgili örgü" olarak okunuyor.
- **Kesim:** `gc.py` yöntemi (rembg maskesi + GrabCut), kadraj ilk turla aynı. Dosyalar `baykus_3.webp` ve `marti_3.webp`, eskilerin yerine (eski sürümler git geçmişinde).
- **Kontrol:** `kontrol_atki_v2.png`. Sütunlar: gözlük + atkı (`_2`), eski `_3`, yeni `_3`, 56 pt daire. Krem ve koyu zemin.

## İtirazlar
- Nassim (tutarlılık): "Atkı takılıp çıkarılınca değişmemeli." Kabul edildi, ikinci tur bu yüzden yapıldı.
- Dieter (görünüm): "Martıda çizgi yönü farklı." Kısmen kabul. 56 pt'de fark edilmiyor; yeni tur maliyetine değmez. Mehmet isterse tekrar yapılır.

**Durum:** 4 hayvanın `_3`'ü hazır, Mehmet'in onayını bekliyor. Penguen ve tilki, kitaplı yeniden çizimden sonra.
