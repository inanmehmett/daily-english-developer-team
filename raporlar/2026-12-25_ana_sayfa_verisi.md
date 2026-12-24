# Ana sayfa: kart verisi ve küçük telefon ölçüsü (25 Aralık 2026)

**İsteyen:** Mehmet, 25 Ara 00:00. **Kaynak:** yönetim paneli `/api/AdminAnalytics/events` (yalnız okuma, müşteri hesapları), 1–25 Aralık (TR günü). Birim "kullanıcı-gün". İlk gün hariç: o gün kart, yolculuk sayfasının altında çizildiği için görülmeden "gösterildi" sayılıyor olabilir.

## Dönen okurun günü (575 kullanıcı-gün, 229 kişi)
| Ne oldu | Gün | Oran |
|---|---|---|
| Yolculuk kartına dokundu (düğme ya da gövde) | 335 | %58 |
| Düğmeye bastı | 295 | %51 |
| Düğmeye bastı ve aynı gün bir durak başlattı | 246 | düğmeye basanın %83'ü |
| Herhangi bir hikâyeye başladı | 427 | %74 |
| Aynı gün bir hikâye bitirdi | 236 | %41 (başlayanın %55'i) |
| Hiç okumadı | 148 | %26 (53'ünde açılış dışında kayıtlı hareket yok) |

En az bir kez karta dokunan: 156 / 229 kişi.

## Vitrin (Timbuktu alanı)
| Dönem | Gün | Karta dokunan | Vitrine dokunan |
|---|---|---|---|
| İlk 7 gün (vitrin yok) | 185 | %70 | - |
| Sonrası (vitrin var) | 390 | %53 | 32 gün, %8 (23 kişi) |

43 vitrin dokunuşunun 22'si 3 dakika içinde okumaya döndü. Satın alma sonrası ekranı gören 23 kişiden 1'i önceki 30 dakikada vitrine dokunmuş. %70 → %53 düşüşü vitrine bağlanamaz: 7 günden sonra yolculuk ve kilit durumu da değişiyor.
**Karar: vitrin kalkar.**

## Yazı boyu (419 kişi, son açılış)
Normal 346 · 1,15'e kadar 58 · daha büyük 15 (%4). Ekran ölçüsü Google Analytics'te gelmiyor (727/754 "not set").

## Küçük telefon (çizimle ölçüldü, gerçek cihaz değil)
Kart boyu ekrana göre 340–452 pt. Alt menü 76 + 10 pt.
| Ekran | Kart boyu | Son düğmenin altı | Menünün üstü |
|---|---|---|---|
| 375×667, ilk hafta | 451 | 475 | 581 |
| 360×640, 3 düğmeli Android, hak bitti | 372 | 400 | 506 |
| Aynı, yazı 1,3 | 366 | 400 | 506 |

Sabit 452 pt kart 360×640'ta yol şeridini menünün altına iter; boy ekrana göre hesaplanmalı. İki satırlık ad ve üstte ek şerit (haftalık hedef, uyarı) çizilmedi; cihazda sınanacak.

## Düzeltme
İlk haftanın yedi dairesi güncel kodda yok (15 Kasım görüntüsünden kalmıştı). Bugünkü `WeekPlanStrip` tek satır: "İLK HAFTAN · 1/7 hikâye". Öneri: yeni kartta kalksın; yol şeridi varken ikinci sayaç.

## Yeni sürümle karşılaştırılacak ölçü
Dönen kullanıcı-günde hikâyeye başlama (%74) ve aynı gün bitirme (%41); destek ölçü kart dokunuşu (%58).
