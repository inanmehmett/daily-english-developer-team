# Abonelik ödemeleri denetimi (24 Ara 2026)

Kapsam: canlıdaki 68 abonelik, 223 geçmiş kaydı, 128 makbuz, Google bildirim denetim kayıtları. Panelin ödeme hesabı (`/api/AdminSubscription/payments`, abonelik listesi, durum kartları) her kayıt için yeniden hesaplandı ve Apple'ın imzalı işlemleriyle karşılaştırıldı.

## Sonuç
- Bugün panelde yanlış "ücretli" gösterilen kayıt yok. 19 Ara'daki hata (69 numaralı deneme ücretli görünüyordu) düzeltilmiş durumda.
- Kodda aynı türden hatayı yeniden üretecek bir yol bulundu ve düzeltildi: Google'ın "abonelik yeniden başlatıldı" (RESTARTED) bildirimi ödeme gibi işleniyordu.

## Gerçek müşteri ödemeleri (Production, müşteri hesapları)
| Plan | Ödeme | Liste fiyatı | Apple makbuzuyla |
|---|---|---|---|
| Yıllık (denemeden dönen) | 13 ödeme / 13 kişi | 999,99 TL | Makbuzu olanlar tutuyor |
| Aylık | 11 ödeme / 9 kişi | 199,99 TL | Tutuyor (bir kişi 3,99 EUR) |
| Haftalık | 1 ödeme / 1 kişi | 79,99 TL | Tutuyor |

Testçi hesabı 29 (Android, iade edildi) iade olarak görünüyor; müşteri süzgecinde sayılmıyor.

## Kontrol edilenler
- iOS'ta 8 kayıtta panel, saklanan Apple makbuzundan fazla ödeme sayıyor (22, 33, 35, 39, 44, 59, 64, 67). Hepsi gerçek: deneme 7. günde, aylık 1 ay sonra yenilenmiş; bitiş tarihi buna göre uzamış. Yenileme makbuzu saklanmadığı için tutar liste fiyatından (tahmini) geliyor.
- Android 53, 62, 63: Google bildirim kayıtları ödemeyi doğruluyor (63 ödendikten 1 dk sonra yenilemeyi kapattı, iade yok). Tutar Play'den okunamıyor, liste fiyatı kullanılıyor.
- 22 numaralı kayıtta 3 tekrar "Satın alındı" satırı var; panel yalnız ilkini sayıyor, hesaba etkisi yok.
- Deneme olup ödeme kanıtı olmadan ücretli görünen kayıt: 0.

## Düzeltilen hata
Google RESTARTED (iptal edilen yenilemeyi geri açma) bildirimi yenileme yoluna gidiyordu: abonelik Active yapılıyor ve geçmişe "Renewed" yazılıyordu. Denemede iptal edip geri açan bir okur panelde ücretli ve 999,99 TL ödemiş görünürdü. Artık bu bildirim yalnız yenilemeyi açar; deneme denemede kalır, ödeme yazılmaz. Canlıda bu bildirim 19 Kas'ta iki kez gelmiş (test ve promosyon hesapları); ikisinde de sahte ödeme kalmamış, veri düzeltmesi gerekmedi.

## Bilinen sınırlar
- Apple yenileme makbuzları saklanmıyor; tutar tahmini (liste fiyatı). Fiyat değişirse panel eski fiyattan hesaplar.
- Android ödeme tutarı Play'den okunmuyor.
- Tutarlar brüt; Apple/Google kesintisi düşülmüyor.

## Düzeltme canlıda (25 Ara)
Mehmet "yap" dedi. Backend PR #92 (`132a9862`) birleşti; `Subscriptions.StorePrice`/`StoreCurrency` sütunları canlıda. Apple'ın ücretli, Production yenilemeleri artık mağazanın kestiği fiyatı ve para birimini kaydediyor. `Sub39StorePriceUsd_2026_12_25.sql` çalıştı: sub 39 = 19,99 USD (yedek `_Backup_Sub39StorePrice_2026_12_25`, geri alma `_REVERT`). Beklenen panel toplamı: ₺14.079,77 + $19,99 + €3,99.
