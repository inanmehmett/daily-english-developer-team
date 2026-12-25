# T-İÇERİK 15: Başlangıç yolculuğu beklemesiz olsun mu? (24 Ara 2026, gece)

Kaynak: canlı veritabanı, salt okuma. Kapsam yalnız müşteri hesapları. Gün sınırı TR. Kişi adı yok.

## Sonuç
- Başlangıç yolculuğunda "yarın açılır" bekleyişi hiç satış getirmedi: **82 bekleyiş, 78 kişi, 0 abonelik.** Ertesi gün dönüp sıradaki durağı açan yalnız 11 kişi.
- (b) sunucu değişikliği hazır, birleştirilmedi. Uygulama sürümü gerekmiyor. Canlıya almak Mehmet'in "yap"ını bekliyor.

## (a) "Yarın açılır"da bekleyenler (13–24 Ara)
Bekleyiş: başlangıç yolculuğunun 1–3. durağı bitti, sıradaki durak aynı gün açılmadı.

| Sonra ne oldu | Bekleyiş | Kişi |
|---|---|---|
| Ertesi gün sıradaki durağı açtı | 13 | 11 |
| Daha sonra açtı | 17 | 16 |
| Hiç açmadı | 52 | 51 |
| (Karşılaştırma) Aynı gün açtı, hakkı vardı | 42 | 33 |

- Bekleyiş sırasında ya da sonrasında abonelik başlatan: **0.**
- Ödeme ekranında da durum aynı. "Sıradaki durak" tetikleyicisiyle ödeme ekranı 6 kişiye gösterildi, 3'ü satın almaya bastı, satın alan olmadı. Bu sayıda testçiler de olabilir.
- Okuma: bekletmek satış getirmiyor. Bekleyenlerin üçte ikisi sıradaki durağa hiç dönmedi.

## (b) Hazırlanan sunucu değişikliği (dal `feat/starter-journey-no-daily-wait`, birleştirilmedi)
- Başlangıç yolculuğunun ücretsiz durakları (1–4) günlük hak harcamadan açılıyor. Aynı gün art arda okunabiliyor.
- Havuz hakkı değişmedi: ilk gün 2, sonra günde 1. Seviye yolculukları da eski kuralda kalıyor (1. durak serbest, 2. durak hakla, 3.'den sonrası Premium).
- **Uygulama sürümü gerekmiyor.** Uygulama "sıradaki durak bugün açık mı" bilgisini sunucunun yolculuk cevabından alıyor. Sunucu başlangıç yolculuğunda bunu "açık" diye dönünce eski sürümler de beklemesiz çalışıyor.
- Testler: 4 yolculuk testi yeni kurala göre güncellendi. Tam takımın sonucu PR'a yazılacak.
- Ölçüm: aynı sorgu iki hafta sonra yeniden çalıştırılır. Bakılacaklar:
  - ilk gün 2'den fazla durak bitiren oranı;
  - başlangıç yolculuğunu bitiren oranı;
  - yolculuk bitince ödeme ekranı ve satış;
  - 2. günde dönme (bekleme kalkınca "yarın gel" sebebi de kalkıyor; düşerse geri alınır).

## (c) Hiç okumadan kaybolan 179 kişi, onboarding'de son gördükleri adım
- 150'si onboarding'i bitirmiş görünüyor (`HasCompletedOnboarding`).
- Adım olayı olan 87 kişi:
  - 66'sı son ekranda (plan özeti) kalmış;
  - 9'u seviye seçiminde;
  - 6'sı arada bir yerde;
  - 4'ü quiz girişinde;
  - 2'si başlangıçta.
- 92 kişide adım olayı yok (adım ölçümü sonradan eklendi).
- Okuma: kayıp onboarding'in ortasında değil, **plan özetinden sonra**, yani ödeme ekranı ve ana sayfaya geçişte. Yeni soru ya da ekran önerisi yok (Mehmet'in kararı). Bakılacak yer, plan özetinden ilk metne geçiş.

## (d) 14 Ara haftasındaki düşüş (kayıt gününe göre)
| Kayıt haftası | Hesap | Metin açtı | İlk metni bitirdi (açanlardan) |
|---|---|---|---|
| 7–13 Ara | 127 | 83 (%65) | 63 (%76) |
| 14–20 Ara | 80 | 48 (%60) | 34 (%71) |

İlk açılan metne göre (açan → bitiren):

| Metin | 7–13 Ara | 14–20 Ara |
|---|---|---|
| A1 1275 | 15 → 11 | 16 → 11 |
| A2 1070 | 10 → 8 | 12 → 11 |
| B1 960 | 8 → 3 | 12 → 8 |
| Diğer (eski başlangıç metinleri, çoğu sürüm 50) | 50 → 41 | 8 → 4 |

- Sürüm: 7–13 Ara'da çoğunluk 50 (71 açan, 59 bitiren). 14–20 Ara'da çoğunluk 52 (34 açan, 24 bitiren) ve 53 (9 açan, 8 bitiren).
- Platform: iOS 58 açan / 47 bitiren'den 27 / 20'ye; Android 23 / 16'dan 19 / 14'e.
- Okuma:
  - Düşüşün çoğu metinden değil hacimden ve karışımdan geliyor. 7–13 Ara'da "diğer" metinlerle (eski başlangıç seti) başlayan 50 kişi %82 bitirmişti.
  - Yeni sette A1 1275 en zayıfı: %69. A2 1070 iyi: 11/12.
  - B1 960 düzeldi: 3/8'den 8/12'ye.
  - Her hücre 8–16 kişi: hipotez, ders değil.
- Not: Panel 14 Ara haftasında hesap başına %44 gösteriyor; bu tabloda 34/80 = %43. Fark tanımdan geliyor.

## Mehmet'ten beklenen
1. (b) değişikliği canlıya alınsın mı? Sunucu yayını yeterli, sürüm gerekmiyor.
2. A1 1275 ilk metin olarak kalsın mı? Bitirme oranı en düşük olan bu (%69); 1070 %92.

## (b) Canlıda, 25 Ara (PR #91, `836a844d`)
**Geri alma yolu:** tek commit, veri değişikliği yok. `git revert 836a844d` → PR → testler → birleştir; Railway otomatik yayınlar. Bu arada yazılan `FreeTextUnlocks` satırları (`CountsTowardDailyAllowance=false`) geçerli kalır: hak sayacı bu satırları zaten saymıyor, geri almada silinmesi gerekmez. Uygulama sürümü gerekmez.

**İlk canlı veri (25 Ara 03:30 TR):** yayından sonra 2 açılış, ikisi de müşteri, ikisi de `starter-b1` 1. durak (960), ikisi de `CountsTowardDailyAllowance=false`. Bu doğru: 1. durak eskiden de hak harcamıyordu. **1→4 aynı gün henüz görülmedi**; 2.–4. durak açan kimse yok. Canlıda test hesabı açılmadı (canlıya yazma). Kontrol: 26 Ara akşamı aynı sorgu, sonra iki hafta sonra (8 Oca) bitiren sayıları.
