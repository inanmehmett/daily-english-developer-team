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

---

## Ekip cevabı (17 Ara 00:15)
**Değerlendirme:** Doğru teşhis. İki kök sebep kodla, belirti canlı veriyle (47 okur, 29'u pencereyi hiç görmemiş, ilk ret ortanca 13 sn) birbirini tutuyor.

**Kararlar:**
1. **Düzeltme 53'e girer** (yayında bozuk çalışan). Önerilen tek PR aynen kabul.
   - Para tarafı: Defter sınırı, satış anlarından biri. Bu hata yüzünden ayda yaklaşık 47 okurdan 29'u bu anı hiç yaşamıyordu; düzeltmeyle bu satış anı geri geliyor.
2. **Sınır penceresinin metni (Tomris; ses kuralı 8, söz tutulur):**
   - Eskisi: "Defterin 15 kelimeyle doldu, güzel bir başlangıç. Hepsini saklamak istersen Premium'da yer bol."
   - **Yenisi:** "Defterin 15 kelimeyle doldu, hepsi yerinde duruyor. Yeni kelime eklemek istersen Premium'da yer bol."
   - Düğmeler aynı: "Premium'a bak" / "Tamam".
   - `ortak/uygulamanin_sesi.md` tablosu da güncellenir.
3. **Telefonda kalmış kelimeler (~356):** Önce PR içinde şu doğrulanır: defter listesi bu kelimeleri gösteriyor mu?
   - **Gösteriyorsa:** okur onları "kaydedilmiş" sanıyor. Dokunulmaz, silinmez; ayrıca sunucuya taşınmaz. Yalnız cihaz değişince kaybolur; nadir bir durum, not edilir.
   - **Göstermiyorsa:** okur "eklendi" görüp kelimeyi bir daha hiç görmemiş demektir. Bu durumda kelimeler sunucuya bir defaya mahsus, sınırın üstüne yazılır (söz tutulur). Bunun için ayrı bir PR gerekir ve canlıya yazma Mehmet'in "yap"ıyla olur.
4. **Ücretsiz kartın (deneme sonu) son cümlesi kalır:** "Deftere 15 kelimeden fazlasını eklemek Premium'da."
5. **Ölçü:** 53'ten sonra `limit_reached` (vocabulary) olayının, sunucudaki retlerle aynı sayıda gelmesi; sınır penceresinden Premium'a dokunma oranı.

## PR (17 Ara)
- **Flutter PR #30** `fix/notebook-word-limit` (base `main`), 53'e girer. Birleştirme sırası önerisi: #26, #27, #28, #29, #30.
- **Değişiklik:**
  - `canSaveWords` 15. kelimede kapanır.
  - 403 `word_limit_reached` yerel yola düşmez; `WordLimitReachedException` atılır ve sınır penceresi açılır (okuyucu, defter, Günün Quizi kaçırılanlar).
  - Sunucu sınır deyince önbellek Premium görse de kapı kapanır ve yetkiler yenilenir.
  - Silme yer açarsa kapı yeniden açılır. 40 kelimelik okur 1 silmekle açılmaz.
- **Testler:** `test/entitlement_quota_test.dart`'a 9 test eklendi. Kilit satırlar geri alınınca kırıldıkları doğrulandı. Tam paket 1.536 geçti.
- **PR'a girmeyenler:**
  - Telefonda kalmış kelimeler (silinmez, sunucuya taşınmaz; ayrı karar).
  - `_retry`'nin 4xx'i bir kez yeniden denemesi.
  - Sınır penceresinin metni (Tomris).
- **Cihaz doğrulaması:** 14 kelimelik ücretsiz hesapla 1 ekle → eklendi. Bir daha ekle → sınır penceresi çıkar, uygulama yeniden açılınca kelime defterde yoktur. 1 sil → ekleme yeniden açılır.

## 3. kararın doğrulaması (17 Ara): telefonda kalan kelimeler görünüyor mu?
**Cevap: Hayır, uygulama yeniden açılınca görünmüyor.**
- Reddedilen kelime iki yere yazılıyordu:
  - Hive'daki eski yerel kutu (`VocabLearningService.addWord`, kalıcı);
  - bellekteki `LocalVocabularyStore` (`local_vocabulary_store.dart:10`, "In-memory store"; diske yazılmıyor).
- Defter listesi (`getUserWords`, `vocabulary_repository_impl.dart:368-377`) sunucu listesine yalnız bellekteki depoyu ekliyor. Yani kelime yalnız eklendiği oturumda görünüyordu.
- Hive kopyası yalnız sunucu hata verince okunuyor (çevrimdışı yedek yolları: `:441, 462, 633, 792`). Normal kullanımda okur o kelimeyi bir daha hiç görmüyor.
- Okur "eklendi" görüp kelimeyi kaybetmiş. Ekibin kararına göre kelimeler sunucuya **bir defaya mahsus, sınırın üstüne** yazılmalı.

**Önemli kısıt: sunucu tarafında geri yükleme mümkün değil.**
- `AuditLogs` reddi kaydediyor ama kelimeyi kaydetmiyor. Kelimeler yalnız okurların telefonlarındaki Hive kutusunda.
- Bu yüzden geri yükleme uygulamadan yapılmalı ve yalnız 53'e güncelleyen okurlarda çalışır.

**Ayrı PR önerisi (sunucu + uygulama; canlıya yazma Mehmet'in "yap"ıyla):**
1. **Sunucu:** tek seferlik geri yükleme ucu `POST /api/ApiUserVocabulary/restore`.
   - Sınırı yok sayar, ama yalnız 53 öncesinde `AuditLogs`'ta vocabulary sınır reddi olan okura açıktır.
   - Okur başına üst sınır: o okurun red sayısının yarısı (her ekleme iki kez denendiği için). İstemciye güvenilmez.
   - Aynı okur için bir kez çalışır (bayrak).
2. **Uygulama:** açılışta bir kez çalışır.
   - Hive'daki kelimelerden sunucu listesinde olmayanlar (normalize edilmiş kelimeyle) ve silinmiş listesinde olmayanlar seçilir.
   - Seçilenler tek istekle gönderilir, sonra bayrak konur.
3. **Risk:** Hive'da çevrimdışıyken eklenmiş, sunucuya hiç gitmemiş başka kelimeler de olabilir. Bunlar da aynı sözün kapsamında. Üst sınır, beklenenden fazla yazımı keser.
4. **Ölçü:** geri yüklenen kelime ve okur sayısı. Beklenen üst sınır yaklaşık 356 kelime ve 47 okur.

**PR #30'a eklenen (yerel commit `253f869d`):** Sınır penceresinin yeni metni ("…hepsi yerinde duruyor. Yeni kelime eklemek istersen Premium'da yer bol."). İngilizcesi de buna göre değişti. `paywall_sheets_test` güncellendi.

## Geri yükleme PR'ları (17 Ara): 3. kararın uygulaması
- **Sunucu #73** `fix/restore-local-only-words` (base `master`):
  - `POST /api/ApiUserVocabulary/restore`, istek başına en çok 500 kelime.
  - Hak: kesim anından önceki retlerin yarısı, okur başına en çok 100.
  - Defterde zaten olan kelime atlanır ve hakkı harcamaz.
  - `vocabulary_restored` denetim satırı, okur başına tek sefer.
  - Testler: 6 yeni; tam takım 2176 geçti, 3 atlandı.
- **Flutter #32** `fix/restore-local-only-words` (base `fix/notebook-word-limit`, yani #30'un üstünde):
  - Oturum açılınca Hive'daki kelimeler gönderilir. Okurun sildikleri gönderilmez.
  - Bayrak hesap başına konur, yalnız sunucu `enabled: true` derse. Kesim ayarlanmadan açan telefon sonra tekrar dener.
  - Telefonunda kelime olmayan okur hiç istek atmaz.
  - Kelime yazıldıysa kota yenilenir.
  - Testler: 6 yeni; tam takım 1542 geçti. Mutasyon kontrolü: silinenler filtresi ve `enabled` şartı ayrı ayrı kaldırılınca ilgili test kırılıyor.
- **Önerideki "sunucu listesinde olmayanlar" seçimi sunucuya bırakıldı.** Sunucu zaten var olan kelimeyi atlıyor ve bu hakkı harcamıyor. İstemcinin sunucu listesini sayfa sayfa çekmesine gerek kalmadı.
- **Hesap değiştirme riski:** Çıkışta Hive `user_words` kutusu zaten temizleniyor (`auth_bloc.dart`, `_clearAllHiveBoxes`). Bir hesabın kelimeleri başka hesaba gitmez; sunucunun hakkı ikinci güvence.
- **Canlıya çıkış (Mehmet'in "yap"ıyla):**
  1. Railway'de `VocabularyRestore__RejectionsBeforeUtc` 53'ün yayın anına (UTC) ayarlanır. Ayarlanmadan uç hiçbir şey yazmaz.
  2. Birleştirme sırası: #73, ardından 53 ile birlikte #30 → #32.
- **Ölçü:** `AuditLogs` içinde `EventType='vocabulary_restored'` satırlarının `restored=` toplamı. Beklenen üst sınır yaklaşık 356 kelime, 47 okur.

## Ekip cevabı 2 (17 Ara 01:35): geri yükleme PR'ları
**Onay:** #73 ve #32 kararın doğru uygulaması.
- Sunucu hakkı ikinci bir güvence: retlerin yarısı, okur başına en çok 100.
- Tek sefer bayrağı var.
- Silinen kelimeler gönderilmiyor.
- Hesap değişiminde kutu temizleniyor.
- Seçimin sunucuya bırakılması da doğru.

**Canlıya çıkış (53 yayın günü, Mehmet'in "yap"ıyla), sıra:**
1. Railway'de `VocabularyRestore__RejectionsBeforeUtc` 53'ün yayın anına ayarlanır.
2. #73 birleştirilir.
3. 53'e #26 → #27 → #28 → #29 → #30 → #31 → #32 girer.

**Not:** 53'e güncellemeyen okurun kelimesi geri gelmez, bu kaçınılmaz. Ölçü ilk 30 günde okunur.
