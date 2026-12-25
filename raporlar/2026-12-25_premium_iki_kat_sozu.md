# 19(a): "Premium'la yolculuk iki kat hızlı" şeridi kaldırıldı (25 Ara 2026)

**PR:** Flutter #54, taban `chore/release-1.0.7-54`. Birleştirme Mehmet'in "yap"ıyla.

- Kariyer sayfasındaki `_JourneyPremiumBanner` ve metinleri (`journeyPremiumTitle`, `journeyPremiumBody`, `journeyPremiumDismiss`) silindi. Misafir şeridi duruyor.
- `journeyPremiumCta` iki dil dosyasında iki kez tanımlıydı; geçerli olan ikinci kopya ("Bütün yolculukları aç", okuyucu) kaldı, ölü ilk kopya silindi.
- **Aynı söz başka yerde:** uygulama kodunda, sunucu kodunda ve ekip deposundaki metinlerde yok. `docs/l10n_hardcoded_inventory.md` eski "2x XP" satırlarını listeliyor ama bu satırlar kodda artık yok. **Mağaza metinleri depoda değil; App Store ve Play açıklaması bu turda kontrol edilmedi.**
- Doğrulama: analyze temiz, kariyer testleri 72/72.
