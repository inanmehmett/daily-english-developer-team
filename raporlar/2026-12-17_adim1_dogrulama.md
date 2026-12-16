# Adım 1: canlı doğrulama (17 Ara, gece)

**Birleştirme (Mehmet'in "yap"ı, 17 Ara):**
- Sunucu #71 → `a8e99656`. Railway dağıtımı 01:26:23 TR, SUCCESS.
- Sunucu #72 → `bd06dc11`. Railway dağıtımı 01:26:43 TR, SUCCESS.
- Göç `20261215230141_AddFreeUnlockAllowanceFlag` canlıda uygulanmış (`__EFMigrationsHistory`). Yalnız sütun ekliyor, varsayılan değeri `true`. Eski açılmalar günlük haktan sayılmaya devam ediyor.

## H1: 1. durak günlük haktan düşmüyor (canlı API, misafir hesap)
- Test hesabı: misafir `aec7d2ce-e113-4540-a6ee-4e96fb72ea67`. **Veride bu hesabı hariç tutun.**
- Adımlar ve sonuçlar:

| Adım | Sonuç |
|---|---|
| 1. Yeni misafir, `GET /api/FreeUnlocks` | `remainingToday: 2` (ilk gün hakkı), açılan yok |
| 2. `GET /api/Journey` (starter-a1) | 1. durak (1275) `Open`, 2. durak `Upcoming` |
| 3. `GET /api/FreeUnlocks` | `unlockedIds: [1275]`, **`remainingToday` hâlâ 2**. 1. durak açıldı ama haktan düşmedi |
| 4. Havuzdan 116 ve 118'i aç | İkisi de `Unlocked`. 1. durak hak harcasaydı 118 `DailyUsed` dönerdi |
| 5. 120'yi aç | `409 DailyUsed`, hak bitti |
| 6. Hak bittikten sonra `POST /api/Journey/stops/1275/open` | `200 AlreadyOpen` |
| 7. `GET /api/Journey` | `canUnlockToday: false`, 1. durak hâlâ `Open` |

- Veritabanı (salt okuma): 1275 için `CountsTowardDailyAllowance = false`, 116 ve 118 için `true`.
- **Gerçek okur:** Dağıtımdan sonraki ilk 6 dakikada test hesabı dışında 1 okurun 1. durağı haktan düşmeden açıldı (22:28 UTC).

## Açık kalan doğrulamalar
- **Cihaz görüntüleri (iOS ve Android, 50 ve 52):** Burada yapılamadı. Mağaza sürümleri simülatöre kurulamıyor.
  - Sunucu eski sürümlere de durağı `Open` olarak gönderiyor; uygulama bu durumda "Oku" çiziyor.
  - Görüntü için Mehmet'in telefonunda yeni bir misafir hesap ya da bir okur görüntüsü gerekiyor.
- **24 Ara:** Dağıtımdan sonraki 7 günde yeni okurlarda 1. durakta `paywall_shown` {kaynak: journey} olmamalı.
- **31 Ara:** 1. durağı bitirme oranı, dağıtım öncesi ve sonrası 14 gün.
- **#72 (seçilen saatte push):** Rapordaki doğrulama listesinde yok. Önerim: 18 Ara akşamı, saatini 23:00 seçen okurlara giden push'ların gönderim saati salt okumayla kontrol edilsin.
