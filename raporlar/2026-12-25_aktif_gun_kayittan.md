# 20: Aktif gün kayıt gününden sayılıyor; "bugün aktif" neden düşüyor (25 Ara 2026)

**Bildiren:** Mehmet, 25 Ara. Yeni kullanıcı önce 1, biraz sonra 3 aktif gün gösterdi; dün kaydolan birinde de 3. "Bugün aktif" 28'den 27'ye düştü.

## 1. Aktif gün bir süre sonra artıyor
**Neden (veriyle doğrulandı, 2 hesap):** onboarding'de hesap yok. O günlerde atılan `app_open` ve `first_experience` olayları telefonda bekliyor, hesap açılınca telefonun saatiyle sunucuya gidiyor.

| Hesap | Kayıt (TR) | Kayıttan önceki olay günleri | Panelin gösterdiği |
|---|---|---|---|
| 7b8a5f1d (Android, 1.0.5) | 25 Ara | 21, 22 Ara | 3 |
| 776681fd (iOS, 1.0.6) | 24 Ara | 22, 23 Ara | 4 |

Sayının birden artması, bekleyen olayların toplu gönderilmesinden: önce kayıt gününün olayları gelir, sonra eskiler.

**Düzeltme, backend PR (aşağıda):**
- Kullanıcılar listesi ve kullanıcı ayrıntısı: aktif gün kayıt gününden (TR) sayılır. Önceki açılış varsa sayının altında "ilk açılış: 21 Ara" yazar. Olaylar silinmez; ayrıntıdaki gün gün liste aynı kalır.
- (b) Kayıp Radarı (`LifecycleStageRules`) da aynı günleri sayıyordu; aynı kural uygulandı. Canlıda 880 müşterinin **22'sinde** kayıttan önceki gün var. Kaba hesapla **1 hesap** "döngüde"den düşer, alışkanlık basamağı etkilenmez (yalnız olay + okuma günleriyle sayıldı, tahmin).
- Tutma hesabı (`RetentionCalculator`) kayıttan önceki günleri zaten saymıyor (`indeks >= 0`). Değişiklik yok.

## 2. "Bugün aktif" 28 → 27
- Günü olan bir hesabın sayımdan çıkmasının tek yolu **hesap silinmesi**: `AccountDeletionService` olayları, okuma günlerini ve paywall kayıtlarını siliyor. Kayıt sonradan yanlış güne taşınmıyor, tür değişikliği de yok: bugün aktif 27 hesabın hepsi müşteri.
- Silmeler: 24 Ara 00:05, 09:18 ve 22:27. **25 Ara'da 18:25'e kadar silme yok.** 28 → 27 dün akşam görüldüyse 22:27'deki silme açıklıyor. Bugün görüldüyse neden henüz bulunamadı; saat bilinirse aynı sorgu tekrar çalışır.
- Diğer olasılıklar: TR gece yarısı (sayı sıfırdan başlar, 1 değil çok düşer) ve panelde misafir ya da tür kutusunun değişmesi.

## (c)
Firebase sayımı bu turda yapılmadı (salt okuma, ayrı iş).
