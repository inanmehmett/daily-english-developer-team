# Kahve eşyası: 7 günlük seri eşiği tutuyor mu? (17 Ara, editör; salt okuma)

> **Geçersiz (17 Ara 14:50 kuyruk tanımı):** Kahve artık seriden değil, 3. yolculuk bitince gelir; rozet ve eşya ayrı tutulur. Sayılar yalnız kayıt için duruyor.

**Soru (kuyruk, kahve maddesi 1. adım):** Son 30 günde seriyi 7 güne ulaştıran kaç okur var? Ayda 5'in altındaysa eşik 3 gün olarak yeniden önerilecekti.

**Cevap:** Son 30 günde 15 ile 22 arasında okur. Bu sayı 5'in çok üstünde, yani **7 gün eşiği kalır.**

## Nasıl sayıldı
- Canlı veritabanı, salt okuma (`de-prod-psql-ro`), 17 Ara sabah.
- Test misafiri `aec7d2ce-…` dışarıda tutuldu.
- Seri geçmişi tutulmuyor: ne seri olayı var ne de günlük seri tablosu. Bu yüzden sayı iki sınırla verildi.
- Bulunan şunlar: `UserProfiles` tablosunda anlık seri (`CurrentStreak`), en uzun seri (`LongestStreak`), son kırılan seri (`BrokenStreakValue`, `StreakBrokenAt`) ve `LastActivityDate`.

| Ölçü | Okur |
|---|---|
| Şu an serisi 7 ya da üstü, son 2 günde etkin | 9 |
| Son 30 günde 7 ya da üstü bir seriyi kırmış | 6 |
| **Alt sınır** (iki grubun birleşimi) | **15** |
| **Üst sınır** (en uzun serisi 7 ya da üstü ve son 30 günde etkin) | **22** |
| Karşılaştırma: aynı tanımla 3 gün eşiği | 49–75 |
| Son 30 günde etkin okur | 442 |

- Şu an serisi 7 ya da üstü olan 9 okurun en uzun serisi 18 gün. Hepsi 7'ye son 30 gün içinde ulaşmış.
- Alt sınır eksik sayıyor olabilir: bir okur 30 günde iki kez 7'yi geçip kırdıysa yalnız sonuncusu görünür.
- Üst sınır fazla sayıyor olabilir: en uzun seri 30 günden eski olabilir.

## Not
- Kahve, son 30 günde etkin okurların yaklaşık %3–5'ine gider. Çay ise yolculuk bitirene gider. İki eşyanın kitlesi farklı; kuyruktaki gerekçeyle uyumlu.
- Geriye dönük işlem: daha önce 7'ye ulaşmış okurlar `LongestStreak >= 7` ile bulunur. Canlıya yazma Mehmet'in "yap"ıyla.
- Sıradaki adım (2): kahve fincanı çizimi ve kontrol sayfası.
  - Çaydaki yöntem: biçim koddan çizilir (`cay_cizim.py`), Leonardo'da Image to Image MID ile guaj dokusu verilir. Çay ~130 jetona çıkmıştı (`2026-12-11_profil_resmi.md:233`).
  - Jeton harcadığı için Mehmet'in "yap"ını bekliyor.
