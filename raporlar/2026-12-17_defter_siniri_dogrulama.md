# T00000000.1 · Ücretsize dönen okurun defteri (koddan doğrulama) + bulunan hata

17 Ara. Salt okuma: Flutter `main`, sunucu `master`, canlı veritabanı. Kod yazılmadı.

## Soru
Denemede 15'ten fazla kelime biriktiren okur ücretsize dönünce ne oluyor?

## Cevap

| | Durum | Kanıt |
|---|---|---|
| Mevcut kelimeler | **Hepsi kalıyor ve görünüyor.** Kırpma, kilit ya da "ilk 15" yok. | `UserVocabularyService.cs:43-90` (liste Premium'a bakmıyor), `vocabulary_bloc.dart:70,87` |
| Çalışma | **Hepsi çalışılabiliyor.** Kart, quiz ve tekrar uçlarında Premium kapısı yok. | `ApiUserVocabularyController.cs:111-169`, `vocabulary_repository_impl.dart:767-856` |
| Yeni ekleme | **Kapalı.** Sınır toplam kelime sayısına bakıyor (günlük değil), hem uygulamada hem sunucuda. | `UserVocabularyService.cs:187-202` (`>= 15` → 403 `word_limit_reached`) |
| Silip yer açma | Sunucuda çalışıyor. Uygulama silmeden sonra sayacı güncellemiyor; bir sonraki yenilemeye kadar ekleme kapalı kalıyor. | `vocabulary_bloc.dart:290-320` |

**Ücretsiz kart için sonuç:** Son cümle kalabilir: "Deftere 15 kelimeden fazlasını eklemek Premium'da."

**Metin sorunu:** Sınır penceresi "Hepsini saklamak istersen Premium'da yer bol." diyor (`notebookFullMessage`). Bu, kelimelerin silineceğini ima ediyor ama hiçbir kelime silinmiyor. Tomris'e: kelimelerin durduğunu söyleyen bir metin gerekiyor.

## Bulunan hata (yayında, ücretsiz okurların hepsini etkiliyor)

**Belirti:** 15. kelimeden sonra okur kelime eklemeye devam edebiliyor ve "eklendi" görüyor. Ama kelime sunucuya hiç yazılmıyor, yalnız telefonda kalıyor. Uygulama silinip kurulursa ya da başka cihaza geçilirse bu kelimeler kayboluyor. Sınır penceresi çoğu zaman hiç çıkmıyor.

**Kök sebep (iki parça, ikisi de uygulamada):**
1. `entitlement_service.dart:404-417` `notifyWordSaved` yalnız `savedWords` sayacını düşürüyor (`canUse`). Uygulamanın kapı olarak baktığı alan ise en üstteki `canSaveWords` (`:139`). Bu alan güncellenmiyor ve bir sonraki sunucu yenilemesine kadar `true` kalıyor. Yani oturum içinde 15. kelimeden sonra kapı kapanmıyor.
2. `vocabulary_repository_impl.dart:504-528` `addWord` sunucunun 403'ünü yakalıyor ve yalnız telefona yazan eski yola (`VocabLearningService.addWord`, Hive) düşüyor. Sonuç başarı gibi dönüyor. Ayrıca `_retry` 403'ü de yeniden deniyor.

**Canlı veri (son 30 gün, `AuditLogs`, vocabulary sınır reddi):**
- 47 okur, 712 red. Her ekleme iki kez denendiği için bu yaklaşık 356 kelime eder; hepsi yalnız telefonda kaldı.
- 45'i hiç abone olmamış ücretsiz okur, çoğu misafir.
- 29 okur sınır penceresini **hiç görmedi**. Uygulamadaki `limit_reached` (vocabulary) olayı aynı dönemde yalnız 66.
- İlk red, okurun 15. kelimesinden ortanca **13 saniye** sonra geliyor (%90'ı 1,4 dakika içinde). Bu, 1. maddeyle birebir uyuyor.

**Düzeltme önerisi (tek PR; kural 3: yayında bozuk çalışan şey, en yakın derleme 53):**
- `notifyWordSaved` üst `canSaveWords` alanını da `newRemaining > 0` yapar.
- `addWord` 403 `word_limit_reached` gelince yerel yola düşmez ve yeniden denemez. Sınır sonucunu bloc'a döndürür, bloc `VocabularyLimitReached` yayar ve pencere açılır.
- Silmeden sonra sayaç bir artar (ya da yetkiler yenilenir).
- Telefonda kalmış kelimelere dokunulmaz, silinmezler. Onları sunucuya taşımak ayrı bir karar: sınırın üstüne yazmak demek.
- Testler: 15. kelimeden sonra kapı kapanır; 403'te yerel kayıt yapılmaz ve pencere açılır; silmeden sonra ekleme açılır.

Mehmet'in "yap"ı ile kodlanır.
