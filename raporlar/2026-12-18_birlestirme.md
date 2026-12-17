# Birleştirme (18 Ara 2026, Mehmet'in "evet, birleştirmeleri yap"ı)

## CI çalışmıyor
- GitHub Actions işleri başlamıyor: "recent account payments have failed or your spending limit needs to be increased".
- #74 ve #76'daki kırmızı işaret bundan; test koşmadı.
- Mehmet: GitHub → Settings → Billing & plans.
- Bu yüzden iki depoda da birleşik ağaç yerelde test edildi.

## Sunucu (canlıya dağıtıldı)
- **Yerel birleşik ağaç:** `master` + #74, #75, #77 + #76. Çakışma yok.
  - `has-pending-model-changes`: değişiklik yok.
  - Testler: 2208 geçti, 3 atlandı, 0 kaldı.
- **Birleştirme:** #77 → #75 → #74 → `master`, sonra #76. `master` = `bb83a9e0`; test edilen ağaçla fark 0 satır.
- **Canlı:**
  - Üç migration yaklaşık 2 dakikada uygulandı (AddAvatarHiddenItems, BackfillAvatarStageItemThresholds, AddReadingTextRatings).
  - Backfill, birleştirmeden önce salt okumayla yapılan önizlemeyle aynı sonucu verdi: 54 okur 0→1 (gözlük), 13 okur 1→2 (atkı). Kutlama yok.
  - Mehmet: aşama 2, gizli eşya yok.
  - `GET /api/StoryRatings/1` → 401 (uç yayında).

## Uygulama (`main`, sürüm 53 ve 54 içeriği)
- **Yerel birleşik ağaç:** `main` + #33, #34, #36, #37, #38 + #35 + #39.
  - `AppDelegate.swift` çakıştı (#35 cihaz kanalı, #36 ses kanalı); ikisi de korundu.
  - Tam test takımı geçti. Analyzer: 4 bilgi notu, hata ya da uyarı yok.
- **Birleştirme:**
  - #38 → #37 → #36 → #34 → #33 → `main`, sonra #39.
  - #35'e `main` aynı çözümle birleştirildi, sonra #35 birleşti.
  - `main` = `63bb32ec`; test edilen ağaçla fark 0 satır.
- **Açık:**
  - #39'un simülatör turu disk korumasıyla sonuna yakın durdu; görüntü yok. Birim testi var.
  - Telefondaki derleme (`test/build54-device`) #38'i, #39'u ve #35'teki kilit düzeltmesini içermiyor.
- Railway `VocabularyRestore__RejectionsBeforeUtc`: 53 yayın günü (değişmedi).
