# Editör görevi – satın alanların profili (salt okuma)

**Tarih:** 30 Kasım 2026 · **İsteyen:** Mehmet (30 Kas 23:06: "satış hangi platformdan hangi kanal ile gelmiş, satın alanların profili ne") · **Sahibi:** Nate, Sean · **Öncelik:** sabah sayımından (kuyruk 14) hemen sonra.
Canlıya salt okunur bağlan; yalnız `AccountKind='customer'`; ad, e-posta, cihaz kimliği yazma. Müşteri başına bir satır, kayıt numarasıyla. Rapor: `raporlar/2026-12-01_alici_profili.md`.

## 1. Alıcılar ve denemeciler (bugüne kadar, gerçek satış kuralıyla)
Ödeyen 6 ve deneme açmış herkes (bitmiş, kapatılmış dahil) için tek tablo:
kayıt no · platform · plan · deneme mi · kayıt tarihi ve saati (TR) · kayıttan denemeye/satın almaya geçen süre · `InstallSource` / `InstallReferrer` (Android'de kanal: Instagram profil / hikâye / organik) · seçtiği ya da ölçülen seviye · seviye ölçümü yaptı mı · satın almadan önce bitirdiği hikâye ve okuduğu kelime · satın almadan önceki okuma günü · defterdeki kelime · satın almanın olduğu an (hangi ekran ya da hangi hikâyenin bitişi, kayıtta varsa) · satın aldıktan sonraki 7 günde okuma günü · bugünkü durum · cihaz modeli ailesi (ör. iPhone 13, yalnız aile) ve dil/bölge ayarı (varsa).

## 2. Karşılaştırma grubu
Aynı dönemde kaydolup satın almayan müşteriler için aynı sütunların ortancası (platform ve kanala göre ayrı). Satın almaya basıp tamamlamayanlar ayrı satır.

## 3. Kanal ve platform
1. Kayıtlar: platform × ay (Ekim, Kasım) ve Android'de kanal × ay.
2. 17 Kasım gibi sıçrama günleri (kayıt ≥ 30) ve o gün/öncesindeki Instagram paylaşımı (ekip saatleri eşleştirir; sen yalnız saatlik kayıt sayısını ver).
3. Azerbaycan ve yurt dışı: kayıtlarda bölge/dil bilgisi tutuluyor mu; tutuluyorsa ülkeye göre kayıt ve satış.

## 4. Bilmediğimiz
Kayıtta olmayan her alanı "tutulmuyor" diye yaz; tahmin etme. iOS'ta kanal tutulmadığını biliyoruz, onu yeniden araştırma.
