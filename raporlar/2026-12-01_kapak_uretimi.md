# Eylül paketi kapakları: Leonardo üretimi (1 Ara 2026)

**Hazırlayan:** ekip (kapak üretimi Claude, Mehmet'in Chrome'unda Leonardo oturumuyla) · **İstek:** Mehmet, 30 Kas: "tüm metinlerin kapakları leonardo ai ile yapılsın … tokenlarımız var, süresi bitmeden kullanalım"; "tamam şimdi kalanların kapaklarını üret".

## Kısaca
- **146 kapak hazır**: `~/DailyEnglish-kapak/eylul/secilen/<slug>.jpg`, hepsi 1248×1704 (2:3 çıktının alttan %9'u kesildi; sahte imza ve yazı kırpıntısı gitsin diye). Kontak sayfaları: `~/DailyEnglish-kapak/eylul/kontak_1.jpg`, `kontak_2.jpg`.
- Kapsam: paketteki 162 tariften 142'si ve dört bölümlü kitap (tarifleri ekip yazdı). 20 metne kapak üretilmedi, aşağıda.
- **Jeton:** 23.163 → 18.171, **4.992 jeton** harcandı (156 üretim × 32; 4 varyant, Phoenix, Illustration, Quality). Kalan 18.171.
- Canlıya hiçbir şey yazılmadı. Yükleme kuyruk 25'te (editör, 18.2 R2 betiğiyle).

## Ayarlar
Phoenix 1.0 · stil Illustration · Quality · 2:3 (1248×1872) · 4 varyant · istem güçlendirme kapalı · kontrast tarifteki gibi (Örnek Levhası / Sessiz Sahne: Medium; Koyu Mürekkep: High, 8 kapak). Her tarifin yasak listesi negatif isteme olduğu gibi girdi.

## Kapak üretilmeyenler (20)
| Grup | Metin | Neden |
|---|---|---|
| Yayına alınmayacak 5 | Onions Are Not Sad, Venice Was Built on Trees, The Clock Is Wrong, The Island That Whistles, When Ice Was a Crop | Ekip kararı (`2026-12-01_paket_canli_cakisma.md`): canlıdaki metinlerle çakışıyor, `IsActive` açılmayacak |
| Big Questions, Small Objects (6) | `bigquestions-*` | Üretim sırasında yoktu: yol haritasında "22 klasik ve Big Questions kararı" bekliyor. Karar çıkarsa tarifler hazır, 6 üretim = 192 jeton |
| One Sitting (9 klasik öykü) | `one-sitting-*` | Aynı karar bekleniyor. Tarifler hazır (Koyu Mürekkep, High), 9 üretim = 288 jeton |

Dizi kapakları (Mill Road, Boat Four) Leonardo'yla yapılmadı: editörün 18.1 raporuna göre `tools/cover-generator/` ile yazılı kapak olarak ücretsiz üretilecek; palet ve motif Dieter'in. Bölüm kapakları (8 + 8) hazır. İki mini kitap (The Bird Who Was Wrong, Four Who Were Too Old) tek kapak kullanıyor, ikisi de hazır.

## Yeniden üretilenler ve tarifi değişenler (Dieter ve Nassim bakmalı)
| Metin | İlk sonuçtaki sorun | Ne yapıldı |
|---|---|---|
| the-ferry-simit | Simit değil, koyu susamlı kalın simit/bagel | İnce halka, açık altın kabuk, açık susam diye yeniden |
| one-tree-a-whole-forest | Hava kökü yerine fidan | Daldan sarkan tek kök diye yeniden |
| boat-four-s1e8-the-last-saturday | 4 varyantta da okunur "CLUBHOUSE" yazısı | Okunmaz tebeşir izli boş kara tahta |
| coffee-was-read-not-drunk | Fincan ters değil | Ters kapatılmış fincan, telvesi tabağa yayılmış |
| the-bridges-that-grow | Yatay kök kiriş yerine dikey kök | Yandan görünen, iç içe geçmiş yatay kök kiriş |
| why-do-they-burn-their-own-statues | Takım elbiseli gerçekçi adam figürleri: gerçek bir kişiye benzeme riski | **Tarif değişti:** hilal ay biçimli, şapkalı kâğıt hamuru şenlik figürü |
| point-and-call | İki denemede de işaret eden eldiven çıkmadı (açık el, bozuk parmak) | **Tarif değişti:** makinist kasketi + katlanmış beyaz eldiven + düdük |

## Kabul edildi ama zayıf (ekip isterse yeniden; tanesi 32 jeton)
- **Tarife tam uymuyor:** the-blue-tongue (dikensiz dal) · the-crow-and-the-mask (halka yok) · learned-helplessness (ara bölme yok) · originals-hoppers-impossible-compiler (delikli şerit yerine bant rulosu) · originals-tambora-took-the-summer (kırağı belli değil) · the-oldest-temple (T biçimi zayıf) · komorebi (tabağa benzeyen daire) · wild-facts-cold-water-feels-warmer (üç kasenin üçü de buharlı) · boat-four-s1e7-lina-in-seat-two (kürek yerine kayık) · the-closed-country (yelpaze ada soyut).
- **Yazı veya rakam izi:** boat-four-s1e3-ottos-own-rate (duvarda büyük okunur rakamlar; 4 varyantın en hafifi seçildi) · where-that-feeling-binets-warning-about-iq (formda küçük sahte başlık) · one-tree-a-whole-forest (altta silik sahte imza kalmış olabilir) · pink-flamingos-are-not-pink (sağ üstte damga benzeri kırmızı işaret).
- **Görünüm:** why-do-they-make-skulls-out-of-sugar (şeker kafatası değil gerçek kafatası gibi duruyor; uygulama rafında ürkütücü olabilir, Dieter baksın).

## Yöntem (tekrar gerekirse)
- Leonardo'ya giriş Mehmet'in Chrome'undaki oturumla; şifre girilmedi. Aynı anda en çok 3 üretim (Leonardo sınırı).
- Her üretimin 4 varyantı kontak tablosunda görüldü, tarifin kontrol satırına göre biri seçildi. Ölçüt: tek nesne, üst üçte bir boş, yazı ve yüz yok, tek vurgu rengi.
- Seçilen varyant sayfa içinde alttan %9 kırpılıp JPEG (kalite 0.92) olarak İndirilenler'e indi, oradan `secilen/` klasörüne kopyalandı.
- Ad = metnin slug'ı (kayıt aracındaki `slug` alanı), uzantı `.jpg`. Canlıdaki mevcut kapaklar `.png`; R2 betiği ikisini de kabul etmeli (18.2).

## İtirazlar
- **Nassim:** "Zayıf" listesi 14 kapak; hepsini yeniden üretmek ~450 jeton, kalan 18.171'in içinde. Kabul: ekip rafta mevcut kapaklarla yan yana görmeden yeniden üretim yok. Önce görüntü, sonra karar.
- **Dieter:** Kontrast ve palet aileleri tarifteki gibi kaldı; rafta iki aile (açık zemin / koyu mürekkep) yan yana nasıl duruyor bilinmiyor. Kabul: 18.3'teki "mevcut kapaklarla yan yana" adımı yükleme öncesi yapılacak.
- **Kent:** Owens ve Zatopek gerçek kişiler; kapakta kişi yok, yalnız nesne (ayakkabı, kronometre). Kabul edildi, gerçek kişi çizilmedi.

## Sıradaki
1. Ekip, "22 klasik ve Big Questions" kararını verince o 15 kapak üretilir (480 jeton, tarifler hazır).
2. Editör: kuyruk 25 (yükleme, yan yana görüntü, dizi kapakları).
3. Mehmet'ten beklenen karar yok.
