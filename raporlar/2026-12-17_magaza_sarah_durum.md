# Mağaza demo hesabı Sarah · durum · 17 Ara

Kuyruk T00000000000000 B.1. Canlıdan salt okuma (`de-prod-psql-ro`), 17 Ara ~17:45.

| Alan | Değer | Mağaza görseli için |
|---|---|---|
| Profil | Id 68, "Sarah" | — |
| Seri | **0** (en uzun 23), son etkinlik **12 Ara 22:09 UTC** | Görselde seri ≥ 3 isteniyor: Günün Quizi 17, 18, 19 Ara oynanır |
| Defter | 71 kelime | Yeterli |
| Rozet | 42 | Yeterli |
| Okuma | 91 başlanan, 24 biten metin; son bitiş 11 Ara | — |
| Yolculuk | `starter-a2` (20 Kas'tan beri, bitmedi), `coffee-shop-stories` (11 Ara'dan beri, bitmedi) | Atkı için bir yolculuğun bitmesi gerekir; şu an yalnız gözlük |
| Avatar | Aşama 1 (gözlük); hayvan seçilmemiş (`AvatarAnimal` boş, uygulama otomatik atar) | Görselden önce hayvan ve zemin seçilmeli (ekip kararı) |
| Premium | `PremiumExpiresAt` boş | Premium ekranları gerekiyorsa ayrı karar |

## Seri planı
- Günün Quizi `critique_daily_quiz_test` ile simülatörde (iPhone 17 Pro Max) gerçekten oynanır.
- 1. gün 17 Ara (bu oturum), 2. gün 18 Ara, 3. gün 19 Ara. Gün atlanırsa seri sıfırlanır; plan baştan başlar.
- Mehmet'in 13 Ara onayı ("onayladım", T0000000) bu oynatmayı kapsıyor; yayına yazma yok.
- Ekran çekimi 53 cihazda doğrulandıktan sonra, 53 derlemesinden (ekip kararı).

## 1. gün · 17 Ara
- Günün Quizi oynandı (`critique_daily_quiz_test`, test geçti; 11 ekran, editörün geçici klasöründe).
- Canlı: seri 0 → **1**, son etkinlik 17 Ara 15:31 UTC.
- Sıradaki: 18 Ara ve 19 Ara'da aynı test. Simülatör derlemesi ~7 GB geçici yer kullanıyor; bitince DerivedData temizlenir.

## 2. gün (18 Ara, editör)
- Seri 2. 53 doğrulama testindeki okuma (00:13 TR) günü saydı.
- Günün Quizi no. 79 da oynandı: 00:49 TR, 4 doğru. Simülatörde `critique_daily_quiz_test`.
- Sunucu Sarah'yı Premium sayıyor: günlük hak isteği `premium` döndü. Yukarıdaki "Premium yok" bilgisi bu yüzden eksik; mağaza görsellerinde Premium ekranları farklı görünebilir.
- 3. gün: 19 Ara.

## Premium (18 Ara, salt okuma)
- `UserProfiles`: `IsPremium = false`, `PremiumExpiresAt` boş.
- `Subscriptions` Id 3:
  - Yearly, iOS, `com.dailyenglish.premium.yearly.launch`, işlem kimliği `store-demo-sarah-2026` (elle konmuş demo kaydı).
  - Durum `Cancelled`, `EndDate` 2027-08-10, `IsFreeGrant = false`.
- **Sonuç:** Sunucu, iptal edilmiş ama süresi dolmamış aboneliği Premium sayıyor; günlük hak isteği `premium` dönüyor. Bu yüzden Sarah kilitli metinleri okuyabiliyor. Profil bayrağı ise Premium değil diyor.
- **Mağaza görsellerine etkisi:** Uygulamanın Premium rozeti ve kilit gösterimi hangi kaynaktan okuyorsa ona göre görünür. Çekimden önce Premium'lu mu Premium'suz mu görüneceğine ekip karar versin. Değiştirilmedi.
