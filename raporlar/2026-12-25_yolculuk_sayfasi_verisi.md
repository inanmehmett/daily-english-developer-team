# Yolculuk sayfası: veri ve son değerlendirme (25 Aralık 2026)
**İsteyen:** Mehmet, 25 Ara 00:05. **Kaynak:** panel olayları (yalnız okuma, müşteri), 1–25 Aralık; kod `chore/release-1.0.6-53`; görünüş 20 Kasım ekran görüntüleri (güncel görüntü istenecek).

## İlk açılış (onboarding sonu, 270 kişi)
| Adım | Kişi | Oran |
|---|---|---|
| Hikâyeye dokundu (24 saat) | 234 | %87 |
| Okumaya başladı (24 saat) | 234 | %87 |
| Bir hikâye bitirdi (24 saat) | 129 | %48 (başlayanın %55'i) |

İlk dokunuşa kadar ortanca 4,3 saniye. Sayfa okura ilk hikâyeyi açtırıyor; kayıp okuma sırasında.

## Sonraki günler
Ana sayfa kartını gören 394 kişinin 74'ü (%19) sayfayı ana sayfadan açtı. 158 açılışın 110'unda (%70) bir hikâyeye dokunuldu, 108'inde (%68) 5 dakika içinde okuma başladı.

## 1.0.4'te dizi yolculuğunun ilk durağı açılmıyordu (bilinen hata, 1.0.5'te düzeldi: Flutter #9)
New in Town (829) ve Coffee Shop Stories (817), 1. durak:
| Sürüm | Deneyen | Dokunuş | O sürümde durak başlatan |
|---|---|---|---|
| 1.0.4 | 15 | 473 | 2 |
| 1.0.5 | 4 | 18 | 3 |
| 1.0.6 | 4 | 5 | 3 |

- 15 kişinin 9'u durağı hiç açamadı (sonraki sürümlerde de açmadı); 7'sinin son izi hâlâ 1.0.4'te, bir daha dönmediler. En çok deneyen 108 kez dokundu.
- Bu yüzden "köprüyü açan 0/18" metin uzunluğunun kanıtı sayılamaz. Yeni sürümlerde örnek küçük (4 + 4 deneme). **Köprü yolculuğu yapılmadan önce 1.0.5+ verisi beklenir.**
- Son 7 günde etkin 113 hesabın 6'sı hâlâ 1.0.4'te.

## Değerlendirme
1. İlk açılışta çalışan bir sayfa: düğme her zaman ekranda. Yeni tasarımda düğme kartın içine girdiği için ilk açılışta tam görünmesi ŞART. Örnekte 390×800, 375×647, 360×568 alanda görünüyor; en küçükte 22 pt pay var, kart boyu ekrana göre kısalmalı.
2. Zayıf yanlar aynı: ad yalnız İngilizce, küçük ve soluk kapaklar, tek ton zemin, turuncu üstüne beyaz yazı.
3. "Yola çıktın, ilk kelimeni öğrendin" satırı kaldırıldı: yolun dolu ilk parçası söylüyor.
4. Sıra: ana sayfa ve ilk yolculuk → bitiş ekranı → yolculuk sayfası.
Ölçü: ilk açılışta okumaya başlama %87'nin altına inerse yeni sayfa geri alınır.
