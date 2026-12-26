# 41 · Başlangıç hikâyelerinin gerilemede payı (26 Ara 2026, editör, salt okuma)

Kaynak: canlı veritabanı salt okuma. Müşteri hesapları, kayıt 24 Kas – 25 Ara, kimlik yok. Okurun **gerçekten açtığı ilk metne** göre gruplandı (ilk `reading_started`). Sürüm o ilk açılışın sürümü.

## Sonuç (tek cümle)

**Hikâyelerin payı görünmüyor: aynı sürümde (50) yeni 1. duraklar eskiler kadar, hatta biraz daha iyi tuttu; düşüş hikâyeyle değil sürümle (52+) geliyor.** Yeni setle 50'de ertesi gün dönüş %36, aynı yeni setle 52+'da %16.

Sayılar küçük (yeni set + 50: 25 kişi): hipotez, ders değil.

## Değişikliğin canlıya çıktığı an

1. durak olarak açılan metinler (`journey_stop_started`, sıra 1, TR saati):

| Seviye | Eski | Eski son açılış | Yeni | Yeni ilk açılış |
|---|---|---|---|---|
| A1 | 124 First Ramadan in London (137 kelime) | 11 Ara 01:11 | 1275 Show Me Your Dinner (176) | 11 Ara 17:36 |
| A2 | 1037 The Tower Paris Wanted Gone (156) | 10 Ara 23:48 | 1070 The Cat Knows the Time (291) | 11 Ara 12:01 |
| B1 | 1032 Say No to the Tea in Egypt (177) | 11 Ara 02:23 | 960 The Good Plates (364) | 11 Ara 10:25 |

Değişiklik 11 Ara 02:23 ile 10:25 arasında. Sürüm 52 ilk kez 13 Ara'da görüldü; 52+ ile eski seti açan kimse yok. Bu yüzden "eski set + 52+" grubu yok.

## Asıl karşılaştırma: aynı sürüm (50), değişen yalnız hikâye

| Grup | Kişi | 1. sayfayı geçti | Bitirdi | Aynı gün 2. metin | Ertesi gün | 7 gün içinde |
|---|---|---|---|---|---|---|
| Eski set, 50 | 155 | 116 (%75) | 95 (%61) | 57 (%37) | 40 (%26) | 70 (%45) |
| Yeni set, 50 | 25 | 20 (%80) | 16 (%64) | 11 (%44) | 9 (%36) | 12 (%48) |

Platforma göre:

| Grup | Kişi | Bitirdi | Ertesi gün | 7 gün |
|---|---|---|---|---|
| Eski, 50, iOS | 100 | 64 | 30 (%30) | 48 |
| Yeni, 50, iOS | 21 | 13 | 7 (%33) | 9 |
| Eski, 50, Android | 55 | 31 | 10 (%18) | 22 |
| Yeni, 50, Android | 4 | 3 | 2 | 3 |

## Ters kontrol: aynı yeni hikâye, 50 ile 52+

| Grup | Kişi | 1. sayfayı geçti | Bitirdi | Aynı gün 2. metin | Ertesi gün | 7 gün içinde |
|---|---|---|---|---|---|---|
| Yeni set, 50 | 25 | 20 (%80) | 16 (%64) | 11 (%44) | 9 (%36) | 12 (%48) |
| Yeni set, 52+ | 77 | 48 (%62) | 38 (%49) | 28 (%36) | 13 (%16) | 29 (%37) |
| — 52+ iOS | 42 | 28 | 21 | 19 | 8 (%19) | 14 |
| — 52+ Android | 35 | 20 | 17 | 9 | 5 (%14) | 15 |

Hikâye aynı kalınca düşüş yine var: 1. sayfayı geçme %80 → %62, ertesi gün %36 → %16.

## Seviyeye göre

| Seviye | Eski, 50 (bitirdi / ertesi gün) | Yeni, 50 | Yeni, 52+ |
|---|---|---|---|
| A1 (124 → 1275) | 72: 51 (%70) / 19 (%26) | 12: 8 / 6 | 29: 14 (%48) / 4 (%13) |
| A2 (1037 → 1070) | 55: 28 (%50) / 13 (%23) | 9: 6 / 2 | 30: 15 (%50) / 4 (%13) |
| B1 (1032 → 960) | 28: 16 (%57) / 8 (%28) | 4: 2 / 1 | 18: 9 (%50) / 5 (%27) |

## Hikâye başına okuma (ilk 24 saat)

| Metin | Kişi | Etkin okuma (ortanca) | Sözlüğe bakma (ortanca) | Bitirmeyenin bıraktığı sayfa |
|---|---|---|---|---|
| 124 | 72 | 222 sn | 14,5 | ölçülmüyordu |
| 1275 | 41 | 244 sn | 6 | 1. sayfa: 7 |
| 1037 | 55 | 180 sn | 8 | ölçülmüyordu |
| 1070 | 39 | 222 sn | 6 | 1. sayfa: 5, 2. sayfa: 1 |
| 1032 | 28 | 126 sn | 6 | ölçülmüyordu |
| 960 | 22 | 304 sn | 13,5 | 1. sayfa: 4, 2: 2, 3: 1 |

`reading_abandoned` 11 Ara'dan sonra akmaya başladığı için eski sette bırakılan sayfa yok. 960 en uzun (364 kelime) ve en çok sözlük isteyen metin; B1'de bitirme 52+'da da %50 kaldı.

## Tanım notları

- "1. sayfayı geçti": bitirdi, ya da bırakırken 2. sayfa ve sonrasındaydı, ya da sunucudaki ilerleme 2. sayfa ve sonrasında.
- "Bitirdi": o metin için herhangi bir zamanda `reading_completed`. Ekibin elindeki 45/58 – 52/73 farklı pencereyle sayılmıştı; yön aynı (fark küçük).
- Ertesi gün: ilk açılış gününün ertesi TR günü herhangi bir olay.

## Öneri (metin değişikliği yok)

- Yeni hikâyeleri geri almak için dayanak yok: aynı sürümde eskilerden kötü değiller.
- 960 uzun ve zor görünüyor (304 sn, 13,5 bakma). B1'de daha kısa bir 1. durak denenebilir, ama B1'de dönüş zaten en iyi (%27); acelesi yok.
- 52+'daki düşüş için 39 (#57) ve 39f yayından sonra ölçülmeli. 1. sayfayı geçmenin de düştüğüne dikkat (%80 → %62): sorun ilk sayfada da var, yalnız ertesi günde değil. 52 ile gelen okuma ekranı değişiklikleri (ilk sayfa ipuçları, çeviri, ses) ayrıca bakılmaya değer. Ayrı madde önerisi.

## 39f'nin salt okuma kısmı: açılış ödeme ekranının satışı

1 Kas'tan beri, kayıttan en az 1 gün sonra, "onboarding" etiketli tam ekran ödeme sayfası (açılıştaki ekran):

| Gören kişi | Gösterim | Düğmeye basan | Satın almaya başlayan | 30 dk içinde abonelik | Ödeyen |
|---|---|---|---|---|---|
| 135 | 175 | 10 | 10 | 0 | 0 |

Açılış ekranının bilinen satışı yok. Kaldırılması (39f) satışı düşürmez.
