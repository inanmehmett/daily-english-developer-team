# İlgi Kategorisi Eşlemesi — Uygulama Etiketleri ↔ Kütüphane

**Uygulamadaki etiketler (14 — `food` eklendi):** culture · sport · daily life · entertainment · family · famous people · fantasy · **food** · literature · inspiration · music · nature · technology · travel

**Gizli tür alanı (karar verildi — kullanıcıya görünmez, öneri motoru kullanır):** romantic · mystery · thriller · competition · slice-of-life · true-story · fantasy · drama

---

## 1. Mevcut koleksiyonların eşlemesi

| Koleksiyon | Birincil etiket | İkincil | Gizli tür |
|---|---|---|---|
| Coffee Shop Stories | daily life | family | slice-of-life |
| New in Town | daily life | family | slice-of-life |
| Second Chances | family | daily life | romantic |
| The Lighthouse Letters | literature | culture | mystery |
| Room 214 | entertainment | daily life | thriller |
| Signal (tekil) | technology | daily life | slice-of-life / mystery |
| Game Day (tekil) | sport | family | competition |
| Spotlight (tekil) | famous people | entertainment | drama |
| Passport (tekil) | travel | culture | slice-of-life |
| Wild (tekil) | nature | — | slice-of-life |
| Why? (kurgu dışı) | technology | nature | true-story |

**Not:** Tür ekseni artık gizli alanda tutuluyor — böylece Room 214 (thriller) ile Second Chances (romantic) aynı kutuda ezilmiyor. Her yeni pakette META'ya `HiddenGenre` satırı yazılır.

**`food` etiketi açıldı** — ilk koleksiyon: **"Bir Masa, Bir Şehir"** (Kurgu Dışı Playbook §7) · A1-B1 · 8 tekil. Yemek, A1 rafının en somut türü.

## 2. Karşılığı boş kalan etiketler — koleksiyon önerileri

Beş etiketin hiç içeriği yok. Öncelik sırasıyla:

**fantasy** (hiç içerik yok · genç kitlede en yüksek çekim)
→ **"The Lending Library"** · B1 · 10 bölüm. Bir kütüphanede bazı kitaplar ödünç alındığında geri gelmiyor — okuyan kişinin *bir gününü* alıyor. Kahraman: kaybolan günleri geri isteyen stajyer. Motor: sayılabilir kaynak (11 kitap) + insan engel (kütüphaneci, kuralı biliyor).
→ Alternatif A2: **"The Door in the Hill"** · 8 bölüm, düşük fantezi, sıcak ton.

**music** (hiç içerik yok · Spotlight'ın "The Piano Upstairs" parçası buraya taşınabilir)
→ **"Track 07"** · B1 · 10 bölüm. Bir plakçıda bulunan isimsiz kayıt; sesi kime ait? Motor: gizem + sayılabilir kaynak (albümdeki 12 parça).
→ Kurgu dışı seri: **"Bir Şarkının Doğuşu"** (8 parça, B1-B2) — telifsiz, olgu temelli; şarkı sözü **kullanılmaz**, yalnızca hikaye.

**inspiration** (hiç içerik yok · biyografi playbook'u hazır)
→ **"Vazgeçmeyenler"** · B1-B2 · 10 tekil, kurgu dışı biyografi. Her parça tek dönüm anı (Kurgu Dışı Playbook §3). Gerçek kişi kuralı uygulanır.

**culture** (yalnızca ikincil etiket olarak var)
→ **"Dünyada Kahvaltı"** · A2-B1 · 10 tekil (Kurgu Dışı §2). Tema sabit, ülke değişir; sayaçlı koleksiyon. *(Not: `food` etiketi açıldığı için bu koleksiyon artık birincil `food`, ikincil `culture` olarak etiketlenir.)*

**literature** (yalnızca Lighthouse)
→ **"Kitabın Arkası"** · B2 · 8 tekil. Ünlü kitapların yazılma hikayeleri — deneme değil, sahne.

## 3. Zayıf kalan etiketler

- **sport:** 4 tekil var, dizi yok → **"The Fourth Bake"** yerine sporda bir sezon düşünülebilir (rekabet playbook'u hazır, A2 rafını da doldurur).
- **famous people:** 5 tekil (Spotlight) → biyografi serisiyle (`inspiration`) çakışmadan büyütülebilir: Spotlight = kurgu, Vazgeçmeyenler = gerçek.
- **travel:** 5 tekil (Passport) → Kurgu Dışı §1 ile "Gece Yarısı Şehirleri" (8 parça) eklenebilir.
- **nature:** 5 tekil (Wild) → Kurgu Dışı §8 "Kışı Nasıl Geçirirler?" (A1-B1, en somut tür).

## 4. Karara bağlanan iki değişiklik (25 Tem 2026)

1. **`food` etiketi eklendi.** İlk koleksiyon: "Bir Masa, Bir Şehir" (A1-B1, 8 tekil, Kurgu Dışı §7). Mevcut içerikten taşınacak parça yok — sıfırdan üretilecek.
2. **Gizli tür alanı açıldı.** Kullanıcıya gösterilmez; öneri motoru kullanır. Değerler: `romantic · mystery · thriller · competition · slice-of-life · true-story · fantasy · drama`.

**Pipeline etkisi:** her teslim paketinin META bloğuna `HiddenGenre` satırı eklenir. Mevcut 84 pakete geriye dönük yazılacak; değerler §1 tablosunun "Gizli tür" kolonundan alınır. Tekil koleksiyonlarda paket bazında değişebilir (örn. Signal → The Group Chat = mystery, Followers = slice-of-life).

**İleride değerlendirilecek:** `history` etiketi — şu an `culture` altında; ayrı playbook'u (Kurgu Dışı §4) ve ayrı okur iştahı var.

## 5. Üretim önceliği (bu eşlemeye göre)

1. **fantasy** — boş, yüksek talep, motoru hazır (The Lending Library)
2. **inspiration** — boş, kurgu dışı playbook hazır, üretimi hızlı (Vazgeçmeyenler)
3. **music** — boş (Track 07)
4. **food** — yeni etiket, A1 rafını doldurur (Bir Masa, Bir Şehir)
5. **sport** dizisi — A2 rafında aksiyon boşluğu
