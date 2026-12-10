# Mağaza satış mutabakatı (9 Ara 2026, gece)

**İsteyen:** Mehmet, 23:39: "Mağazalardan satışları kontrol et, doğru mu sayıyoruz. İki kez aylık ödeyen vardı, onu aboneliklerde göremiyorum. Eksik var."
**Kaynaklar:**
- Play Console > Sipariş yönetimi: bütün siparişler.
- App Store Connect > Trends: Units ve Sales (USD), ürün bazında. Dönemler 10 Eyl – 16 Kas, 17–24 Kas, 25 Kas – 8 Ara.
- Yönetim paneli `/api/AdminSubscription`: müşteri, testçi ve geliştirici hesapları ayrı ayrı.

## Sonuç
- **Para tutuyor.** Mağazaların aldığı her ödeme panelde var: iOS'ta 12 abonede 13 ödeme, Android'de 1 ödeme. Ücretli müşteri **13**.
- **İki kez ödeyen:** kayıt 22, iOS aylık, 3 Kasım ve 3 Aralık. Panelde "2 ödeme" yazıyor, ama liste varsayılan olarak **son 30 günde açılan** kayıtları gösteriyor. 3 Kasım'da açılan kayıt bu yüzden listede görünmüyor.
  - Editör bugün 22:33'te bunu düzelten dalı hazırladı: liste son harekete göre sıralanıyor (`feat/subscriptions-last-activity`). Dal henüz canlıda değil.

## iOS (Apple Sales, USD)
| Dönem | Yıllık | Aylık | Haftalık | Paneldeki karşılığı |
|---|---|---|---|---|
| 10 Eyl – 16 Kas | 4 adet, 20,06 $ | 2 adet, 8,03 $ | – | Yıllık 21 ödendi + 23 deneme · aylık 22, 24 |
| 17–24 Kas | 4 adet, 0 $ | 1 adet, 4,01 $ | – | Yıllık 34, 35 deneme · aylık 33 |
| 25 Kas – 8 Ara | 79,52 $ (4 ücretli) | 16,20 $ (4 ödeme) | 1,58 $ | Yıllık 31, 32, 35, 39 · aylık 22 yenileme, 50, 51, 58 · haftalık 56 |

**Fark:** Apple'da 8 Kasım–24 Kasım arasında 4 yıllık **deneme** başlangıcı (0 $) panelde yok. Ödeme farkı yok.

## Android (Play siparişleri)
- **Gerçek ödeme:** 1. Aylık, 6 Ara, 199,99 TL; panelde kayıt 53.
- **0 TL deneme başlangıçları:** 25 Kas (kayıt 37, yenilemede iptal), 3 Ara (46), 4 Ara ×2 (47, 48).
- **19 Kas, deneme siparişleri:**
  - 17:06 geri ödendi: paneldeki karşılığı kayıt 29, testçi, "refunded".
  - 16:08, 16:34 (iptal), 16:35 ve 19:09: panelde karşılıkları yok.
  - O gün TL fiyatıyla açılış testleri yapıldı; büyük ihtimalle Mehmet'in hesapları.
- **Kayıt 28:** panelde müşteri, "ödendi" diye görünüyor. Play'de bu tarihlerde para alınmış bir sipariş yok; 0 TL bir deneme. **Panel 1 fazla sayıyor.** (Kayıt 28'in sipariş numarası editörle eşleştirilecek.)
- Kalan 999,99 TL siparişlerin hepsi "Test:" işaretli; para alınmadı.

## Bulunan açıklar
1. **Hesap silinince abonelik, ödeme geçmişi ve makbuz da siliniyor** (`AccountDeletionService.cs:157–161`).
   - Panelde 2, 4, 9, 16, 19, 27 ve 30 numaralı kayıtlar yok.
   - Apple'daki 4 eksik deneme ve Play'deki 19 Kasım siparişlerinin bir kısmı muhtemelen bu.
   - Bugün para kaybı yok. Ama ödeyen biri hesabını silerse yenilemesi mağazada sürer, panelde görünmez.
2. **Liste 30 günlük oluşturma süzgeciyle açılıyor:** eski abonenin yenilemesi görünmüyor (kayıt 22). Düzeltme editörün dalında.
3. **Kayıt 28 yanlış "ödendi"** gösteriyor.

## Kuyruk 49
Editöre gidiyor. Kod işleri ayrı dalda yapılır, yayın için "yap" beklenir.
1. `feat/subscriptions-last-activity` testten geçsin, "yap" ile canlıya çıksın.
2. Hesap silmede abonelik, geçmiş ve makbuz satırları silinmesin. Kullanıcıyla bağı koparılsın (`UserId` boşaltılsın, `DeletedAccount` işareti konsun); mağaza kimliği ve ödeme tarihleri kalsın. Gizlilik metniyle çelişiyorsa önce bildir.
3. Kayıt 28'in Play sipariş numarasını ve gerçek durumunu kontrol et; yanlışsa düzelt.
4. Apple'ın 8–24 Kasım arasındaki 4 yıllık deneme başlangıcının izini bul (App Store Server API, `originalTransactionId`): silinmiş hesap mı, sunucuya hiç ulaşmamış satın alma mı?

## Kuyruk 49.3–49.4 sonuçları (10 Ara, editör; salt okuma)

### 49.3 Kayıt 28: yanlış "ödendi", kök sebep bulundu
- Kayıt 28 = Play'deki 19 Kasım 16:08 deneme siparişi; 16:35 siparişi de aynı kayda yazılmış. İki sipariş de 0 TL deneme, yenileme yok, durum `Expired` (26 Kas).
- **Sebep:** 19 Kasım'da sunucu Android denemesini henüz `TrialStarted/Trial` diye değil `Purchased/Active` diye yazıyordu (25 Kasım'dan itibaren 37, 46, 47, 48 doğru yazılmış). Panelin "ücretli" tanımı (`SubscriptionMetrics.IsPaid`) `Active` geçmiş satırını ödeme kanıtı sayıyor.
- Panelde ücretli sayılan 16 üretim kaydı tek tek kontrol edildi; bu kalıba uyan **yalnız 28**. Kod düzeltmesi gerekmiyor (bugünkü sunucu doğru yazıyor), veri düzeltmesi yeterli.
- **Hazır betik (canlıya yazma, Mehmet'in "yap"ıyla):** `MigrationScripts/Sub28TrialFix_2026_12_10.sql` ve `_REVERT.sql`. Geçmiş satırları 203 ve 206 `TrialStarted/Trial` olur; yedek tablo `_Backup_Sub28History_2026_12_10`. Sonrasında panel ücretli müşteri sayısı 1 düşer, deneme sayısı 1 artar.
- Not: kaydın hesabı `customer`; 19 Kasım açılış testi günü olduğu için Mehmet'in hesabı olabilir, doğrulanmadı. Hesap türüne dokunulmadı.

### 49.4 Apple'ın "eksik" 4 denemesi: eksik yok
Apple Units ile panel kayıtları dönem dönem eşleşiyor. Önceki tablo 31 ve 32'yi ücrete döndükleri döneme yazmış, promosyon kaydı 19'u da saymamıştı.

| Dönem | Apple | Bizdeki kayıt |
|---|---|---|
| 10 Eyl – 16 Kas, yıllık | 4 adet, 20,06 $ | 19 (promosyon kodu denemesi, 31 Eki) · 21 deneme (2 Kas) · 23 deneme (7 Kas) · 21 ilk ücret (9 Kas, 20,06 $) |
| 10 Eyl – 16 Kas, aylık | 2 adet, 8,03 $ | 22 (3 Kas) · 24 (13 Kas) |
| 17–24 Kas, yıllık | 4 adet, 0 $ | 31 (20 Kas) · 32 (22 Kas) · 34, 35 (24 Kas) |
| 17–24 Kas, aylık | 1 adet, 4,01 $ | 33 (23 Kas) |

- Abonelik kimliklerinde 17'den sonra boşluk yok (silinen kayıtlar yalnız 2, 4, 9, 16, hepsi Ekim öncesi). Bu dönemde hesap silmeyle kaybolan abonelik yok.
- Eşleşme adet ve tarihle yapıldı; Apple Trends işlem kimliği göstermediği için kimlik düzeyinde doğrulanmadı. Sunucu kodunda App Store Server API istemcisi yok; sayılar tuttuğu için gerek de kalmadı.
- Yan bulgu: `WebhookEventLogs` tablosu boş; mağaza bildirimleri kaydedilmiyor. Hesap silme düzeltmesi (49.2) sonrası mağaza izinin tek kaynağı abonelik satırları olacak. Ayrı iş olarak önerilir, şimdi açılmadı.
