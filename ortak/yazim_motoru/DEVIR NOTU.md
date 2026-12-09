# DEVİR NOTU — Daily English Kütüphanesi (yeni sohbete geçiş)

**Tarih:** 25 Temmuz 2026 · Yeni bir sohbete başlarken **önce bu belge**, sonra `MOTOR/` klasörü okunur.

## Nerede kaldık

Kütüphane yeniden kuruldu. Eski editoryal sistem (kısıtlama üzerine kurulu, sessiz-melankolik ton) **Story Engine v3** ile değiştirildi: aktif istek + insan engel + ödenen bedel. Yeni motorla yazılmış ilk tam ürün **Room 214 S1** (10 bölüm, B1, con/gerilim) — vitrin adayı. Eski dört dizi yeni motora taşınıyor; Second Chances E1-E2 taşındı.

## Motor belgeleri (okuma sırası)

1. `Story Engine v3.md` — anayasa · tür ayarları · 10 maddelik kontrol · §9 süreklilik
2. `Tür Playbook'ları.md` — kurgu türleri (con · gizem · romantik · rekabet · slice-of-life · dram)
3. `Kurgu Dışı Playbook'ları.md` — 9 kurgu dışı tür (seyahat, biyografi, bilim-merak, yemek…)
4. `Seviye Kartları.md` + `Öğrenen Okur Katmanı.md` — seviye kotaları + dil edinimi kuralları
5. `Ilgi Kategorisi Eslemesi.md` — 14 etiket · gizli tür alanı · koleksiyon eşlemesi · üretim önceliği
6. `Yazım Kılavuzu.md` — imla, diyalog, üslup kotaları
7. `Modül - Serial Craft v2.md` · `Modül - Scene Craft v1.md` — dizi ve sahne zanaatı
8. `PACKAGE_FORMAT.md` · `İçerik Teslim Şablonu.md` — teslim biçimi
9. `REVİZYON PROMPTU - Eski Dizileri Yeni Motora Taşıma.md` — editöre verilecek prompt

Hepsinin ASCII adlı kopyası `MOTOR/` klasöründe (indirme sorunları için).

## İçerik durumu (84 paket)

- **Teslim Paketleri/** (56) — Coffee Shop S1 (12, A2 köprü) · New in Town S1 (10, A1) · Second Chances S1 (12, B2) · Lighthouse Letters S1 (12, B2) · Passport + Wild tekilleri (10)
- **Teslim Paketleri v2/** (26) — Room 214 S1 (10, B1) · Signal (5) · Game Day (4) · Spotlight (5) · Why? (1, kurgu dışı) · Second Chances E1 v2
- **Teslim Paketleri v3/** (2) — Second Chances E1, E2 (yeni motor)
- Süreklilik defterleri: 5 sezon için tam
- `Faz 0 - Denetim Raporu.md`: kapak yolları ✓ · TR-EN hizası 81/81 ✓ · seviye etiketleri düzeltildi ✓

## Sıradaki işler

**0. Karara bağlandı (25 Tem 2026) — uygulanacak**
`food` etiketi eklendi · gizli tür alanı açıldı (`romantic · mystery · thriller · competition · slice-of-life · true-story · fantasy · drama`).
**Yapılacak:** her teslim paketinin META bloğuna `HiddenGenre` satırı; mevcut 84 pakete geriye dönük (değerler `Ilgi Kategorisi Eslemesi.md` §1 tablosunda). Tekillerde paket bazında değişebilir.

**1. Second Chances v3 — E3'ten devam**
Kalıp: revizyon promptu §7 → cold open ya da B hattı sahnesi · runner dönüşü (Mrs Pike'ın bahçecilik kitabı) · ölçülebilir mesafe beat'i · diyalogda saat.
Bilinen düzeltmeler: gri kitap–Nina hattını E4-E6-E10'a yay · E3 ve E6'ya mesafe beat'i · takvim "on gün" kanonu (Süreklilik Defteri).

**2. Boş etiketleri doldurma (üretim sırası)**
fantasy → *The Lending Library* (B1, 10 bölüm) · inspiration → *Vazgeçmeyenler* (kurgu dışı biyografi, 10 tekil) · music → *Track 07* · food → *Bir Masa, Bir Şehir* (A1-B1, 8 tekil).

**3. Kelime geri dönüşümü taraması** — Öğrenen Okur Katmanı §3 (her hedef kelime ≥2 geçiş) motora sonradan girdi; eski 80 pakette eksikler olabilir.

**4. Sonra** — Coffee Shop → Lighthouse → New in Town v3 taşımaları · Room 214 S2 mimarisi · Why? serisinin kalan 9 parçası.

## Çalışma ilkeleri

- Vasat içerik yayınlanmaz: "en iyisi ya da hiç".
- Hikaye öğretmez, açıklamaz. Bu kural asla değişmez.
- Her bölüm: biri bir şey **ister** · biri **engeller** · bir şey **kaybedilir/kazanılır**.
- Paketler `PACKAGE_FORMAT` biçiminde; kapaklar `kapaklar/<slug>.png`; slug ↔ dosya adı birebir.
- Eski sürümler silinmez (`arşiv/` ya da yeni klasör).
- Sezon 10/10 bitmeden hiçbir bölüm `IsActive: true` yapılmaz.
- Dosya adlarında Türkçe karakter kullanma (indirme bozuluyor).
