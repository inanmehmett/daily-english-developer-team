> **DÜZELTME (10 Ara 02:00, Nate):** Editörün sunucu tablolarıyla yaptığı ölçüm (`raporlar/2026-12-10_tutunma_olcumleri_45.md`) iki bulgumu düzeltiyor.
> 1. **"Yolculuğun ilk durakları en az bitirilenler" yanlış.** Olay bazlı hesabım her açılışı saydı. Sunucu kaydına göre ilk metni bitirme %69; 1. duraklar 124 %79, 1037 %67, 1032 %74. Genelden belirgin farkları yok. 916 ve 1023'ün düşük oranı da olay sayımından geldi; doğrulanmadı.
> 2. **"Bırakanların çoğu çok kelimeye bakıyor" yanlış.** Kişinin bütün metinlerindeki bakışlarını topladım. Metin başına bakınca bırakan ortanca **1** kelimeye bakıyor, bitiren 13'e.
> 3. **Bırakanların ilerleme kaydı olanların %75'i 1. sayfada kalmış** (52/69). Bu bir üst sınır.
>
> **Doğru okuma:** Bırakma metnin zorluğundan çok ilk sayfada, ilk dakikada oluyor (ortanca 51 sn). Bölüm 3'teki metin tablosu ve 5.2'deki "<%55 duraklar içerik ekibine" maddesi geri çekildi. İlk metin konusu Mehmet'in isteğiyle metin kontrolünden sonra konuşulacak.

# Kullanıcı nerede kayboluyor? Döngü ve kayıp radarı (10 Ara 2026, gece)

**İsteyen:** Mehmet, 01:10. "Kitap okusun, deftere eklediği kelimeyi öğrensin, günlük quiz çözsün, düzenli gelsin. Kullanıcı hangi aşamada kayboluyor? Değer görmüyor mu, bağını mı kesiyor? Verilerden test edebilir miyiz? Uygulamaya bunu yakalayacak bir sistem koyabilir miyiz?"
**Masada:** Nate (veri), Charles (ölçme), Don (akış), BJ (davranış), Steve (ürün), Nassim (şüpheci).

**Kaynak:**
- Yönetim paneli `/users`: hesap, aktif gün ve okuma günü. Sunucu tarafı, olay kaybından etkilenmez.
- `/events`, 11 Kas – 9 Ara, 75.677 olay. Olayların ~%20–25'i kayıp; oranlar geçerli.

**Kohort:** 11 Kas – 2 Ara arasında açılan 366 müşteri hesabı (en az 7 gün geçmiş). "Kayıp" = son görülmesi 7 Ara'dan önce: 335 kişi, %91,5.

## 1. Döngüde nereye kadar geliyorlar
| Adım | Kişi | % |
|---|---|---|
| Hesap (onboarding sonu) | 366 | 100 |
| Bir metin açtı | 271 | 74,0 |
| Kelimeye baktı | 253 | 69,1 |
| 1 metin bitirdi | 171 | 46,7 |
| Quiz çözdü (günün quizi ya da metin quizi) | 141 | 38,5 |
| 2+ metin bitirdi | 122 | 33,3 |
| 2+ farklı gün geldi | 179 | 48,9 |
| 2+ farklı gün okudu | 106 | 29,0 |
| 4+ gün geldi | 66 | 18,0 |
| 7+ gün geldi | 19 | 5,2 |

**Deftere kelime ekleme** ölçülemiyor: olayı yok (aşağıda 51.2).

## 2. Kaybolanlar hangi basamakta kalmış (335 kişi)
| Son basamak | Kişi | Kayıpların % | Ne gösteriyor |
|---|---|---|---|
| Hiç metin açmadı | 92 | 27,5 | Son olay çoğunlukla onboarding'in bitmesi ya da yolculuğun atanması. 37 kişinin hiç olayı yok: onboarding'de ya da hemen çıktı, bir kısmı olay kaybı. |
| Metin açtı, bitirmedi | 94 | 28,1 | Ortanca 2,3 dakika okudu (çeyreklikler 49 sn – 4,8 dk). Ortanca 8 kelimeye baktı; 45'i 10+ kelimeye baktı. Son olay çoğunlukla okuma sırasında. |
| Bir metin bitirdi, başka gün gelmedi | 50 | 14,9 | 30'u quiz de çözdü. Bir kısmının son olayı kilitli dizi bölümü ya da kitap ödeme ekranı (7). |
| 2–3 gün geldi, bıraktı | 61 | 18,2 | Döngüyü denemiş: 46'sı quiz çözmüş. |
| 4+ gün geldi, bıraktı | 56'nın bir kısmı | – | Alışkanlık kurulmuş ama sürmemiş. |

**Okumak:**
- **"Değer görmeden gidiyor" (ilk iki satır) kaybın %55'i.** Ya hiç okumadan ya da ilk metni yarıda bırakıp gidiyor.
- **"Değer gördü, bağ kurulmadı" (üçüncü satır) %15.** Bir metin bitirdi ama ertesi gün gelmedi.
- Kalan %30 döngüyü denedi ama alışkanlık oluşmadı.

## 3. İlk metinler eşit değil
Bitirme oranı = başlatan kişilerin bitirme oranı, 15+ başlatan.

| Metin | Başlatan | Bitirme |
|---|---|---|
| 116 Breakfast in New York (A1) | 31 | %84 |
| 118 | 16 | %81 |
| 127 Ali's First Snow | 35 | %74 |
| 124 First Ramadan in London | 115 | %72 |
| 1032 | 33 | %61 |
| 916 Two Cups (A1, 217 kelime) | 155 | %59 |
| 1023 Rabbit Island | 136 | %58 |
| 1037 Eyfel | 75 | %55 |
| 1083 Thirty-One Mornings | 104 | %54 |
| 1070 | 47 | %49 |
| 1045 Baba Yaga (A2, 446 kelime) | 35 | %40 |
| 120 Penguen Neden Uçamaz? | 48 | %33 |

**Yarıda bırakan 100 kişinin 53'ü yalnız 916 ve 1023'te.** Yolculuğun ilk durakları en az bitirilen metinler arasında; 116, 118 ve 127 ise %74–84.

**Bu bir hipotez** (metin başına tek ölçüm, ses sorunu karıştırıcı):
- 1037 Google sesindeydi; 5 Ara'da başlangıç metinleri ElevenLabs'e geçti.
- 5 Ara sonrası ayrı ölçülecek (45.1).

## 4. Bildirimle ulaşılamayanlar
Onboarding'deki bildirim sorusunda 415 kişinin 132'si (%32) "hayır" demiş (`notif_choices[0]=false`). Bu kişilere hiçbir hatırlatma gitmiyor. Bitiş ekranındaki "yarın hatırlatalım mı" sorusuna 1 ayda yalnız 5 dokunuş var.

## 5. Ekibin önerisi: döngü ve kayıp radarı
### 5.1 Radar (ölçüm sistemi)
Sunucu her gece her hesaba tek bir basamak yazar:
- `yeni_okumadı` · `ilk_metin_yarıda` · `ilk_metin_bitti` · `döngüde` (2–3 gün) · `alışkanlık` (4+ gün, son 7 günde 3+) · `riskte` (alışkanlıktaydı, 2 gündür yok) · `kayıp` (7+ gün yok).

Panelde iki görünüm:
- haftalık kohortun basamak hunisi;
- basamaktan basamağa geçiş oranları.

Kayıp sayısı ve **hangi basamaktan kaybedildiği** her hafta toplantıda okunur. Ayrıca her basamakta "değer gördü mü" göstergesi tutulur: bitirdiği metin, baktığı ve deftere eklediği kelime, quiz puanı.

### 5.2 Her basamağa tek hamle (ürün kararı ekibin, Steve)
| Basamak | Hamle |
|---|---|
| Hiç okumadı | Onboarding ve ödeme ekranı kapanınca ana sayfaya değil, doğrudan ilk metne gidilsin. İlk metin en çok bitirilenlerden ve kısa olsun (seviyeye göre 116 / 124 / 127 çizgisinde). |
| Yarıda bıraktı | Bir sonraki açılışta en üstte "Kaldığın yer" kartı. Yarıda bırakılan metin 2. kez açılmazsa yerine daha kısa bir metin önerilsin. Bitirme oranı %55'in altındaki yolculuk durakları (916, 1023, 1037, 1083) içerik ekibine (Paul) gider: kısaltma ya da değiştirme. |
| Bitirdi, gelmedi | Bitiş ekranında, bildirime "hayır" diyene, "Yarın bu saatte hatırlatalım mı?" bir kez sorulsun. Hayır dediyse sistem izni hiç istenmemiştir, şimdi istenebilir. Kabul edene ertesi gün "Dün başladın" bildirimi gider. |
| Döngüde | Bitiş ekranı tek akış: metin bitti → bu metinde baktığın 3 kelime deftere (tek dokunuş) → 3 soruluk mini quiz → seri. Kitap, defter ve quiz ayrı ayrı adalar değil, bir zincir olsun. |
| Riskte | Seri bildirimi ve dondurma (Mehmet'in kararı bekleniyor). |

### 5.3 "Neden bıraktın?" tek soru (Charles)
Yarıda bırakılan metin bir dahaki açılışta tek satırlık soru gösterir:
- seçenekler: "Zor geldi" / "Sıkıldım" / "Vaktim yoktu" / "Başka";
- bir kez sorulur, kapatılabilir;
- onboarding'e soru eklenmiyor (Mehmet'in kuralı); bu, okuma sonrası.

Değer görmeme ile bağ kopmasını bu cevaplar ayırır.

## 6. İtirazlar
- **Nassim:** "Doğrudan ilk metne atmak, ödeme ekranını kapatan kişiyi zorlamak gibi durabilir." **Kısmen kabul:** metin açılır, üstte "Ana sayfaya geç" bağlantısı olur. Onboarding'den sonraki ödeme ekranı yerinde kalır.
- **Nassim:** 37 kişinin hiç olayı yok; olay kaybı mı, gerçek çıkış mı ayrılamıyor. **Kabul:** basamak sunucuda hesaplanır (okuma ilerlemesi, aktif gün, abonelik tabloları). Olay düzeltmesi (sürüm 51) sonrası yeniden okunur.
- **Paul:** metin değişikliği içerik kararı. 916 ve 1023'te ses ve sayfa bazlı bırakma bilgisi (45.1) gelmeden metin değişmez.
- **BJ:** tek akış bitiş ekranını uzatır. **Kabul:** kelime ve quiz adımları atlanabilir, toplam 60 saniyeyi geçmez.

## 7. Kararlar
1. Kayıp radarı (5.1) ve eksik olaylar: kuyruk 51. Sunucu ve panel işi; uygulama tarafı sürüm 51'e.
2. Hamleler (5.2): "ilk metne doğrudan geçiş", "kaldığın yer kartı" ve "bitişte hatırlatma sorusu" sürüm 51'e alınabilirse alınır. Uygulamada var olanlar önce koddan kontrol edilir (51.0). "Tek akış bitiş" bir sonraki sürüme, tasarım önce.
3. "Neden bıraktın?" sorusu: sürüm 51'e.
4. İlk metin bitirme oranları 45.1 ile sayfa bazında; içerik kararı 15 Ara toplantısında.
