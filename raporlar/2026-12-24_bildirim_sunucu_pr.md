# Bildirim Adım 2: tek sunucu PR'ı (24 Ara 2026)

**Sonuç:** kod hazır, testler yerelde geçti, PR açıldı: inanmehmett/DailyEnglish#86. Birleştirme, yayın ve kanca betiğinin canlıya çalışması Mehmet'in ayrı "yap"ını bekliyor. Kilit ekranı görüntüleri cihazda Mehmet'te.

- Dal: `feat/push-hooks-k-bildirim` (`feat/push-voice-k66-k67` + güncel `master`, tek birleştirme)
- Metin sürümü: **`copy_v7`**. Dalın `copy_v6`'sı hiç yayına girmedi; kayıtlarda karışmasın diye yeni ad verildi. "Son hatırlatma" anahtarları v4, v5, v6 kayıtlarında da tanınıyor.
- Migration: `AddPushHooksAndStoryOnPushLog`. Üç sütun ekliyor ve hiçbir veriye dokunmuyor: `ReadingTexts.PushHookTitle` (≤24), `ReadingTexts.PushHookBody` (≤60), `PushNotificationLogs.ReadingTextId`.
- Kanca betiği: `MigrationScripts/SetPushHooks_2026_12_24.sql` ve `_REVERT.sql`. **Çalıştırılmadı.**
  - 18 metne kanca yazıyor: listedeki 7 eski metin, 9 yeni ilk durak kancası (`raporlar/2026-12-24_ilk_durak_kancalari.md`), ayrıca 1083 Tilki ve 120 Penguen.
  - Metinleri Slug ve İngilizce başlıkla eşliyor; 18'inden biri bile yoksa durur.
  - Önce yedek tablo alıyor (`_Backup_PushHooks_2026_12_24`) ve uzunluk sınırını CHECK ile koruyor.

## Yapılanlar (iş tanımındaki sırayla)

| # | İş | Durum |
|---|---|---|
| 1 | Dal `master`'a taşındı (8 çakışma) | Yapıldı. `master`'dan korunanlar: seçilen saatin gece sessizliğinden muaf olması, haftalık W1/W2 (hiç okumayana giden W3 kalktı), tanıtım izni ayrımı. `copy_v5` metinleri düştü. |
| 2 | Hikâye kancası alanları | Yapıldı. Alan, migration ve betik hazır. `NextHook`'un 43 cümlesi doğrudan kullanılmıyor (aşağıda "Açık"). |
| 3 | A/B, okura göre sabit | Yapıldı. Kol, eski E1 denemesiyle aynı karma (`e1-p1:` + kullanıcı); denemedeki okurun kolu değişmiyor. Türler: dün okudu, ilk hikâye (1. ve 3. gün), okuma saati, yeni hikâye, ara veren (3. gün). Kayıttaki anahtar `copy_v7:E1h.B` / `copy_v7:E1a.A` biçiminde. Kancası olmayan ya da daha önce açılmış hikâyede sade metin gider ve kol eki yazılmaz, deneme sayımına girmez. |
| 4 | Seri saati | Yapıldı. Sıra: seri saati, okuma saati (`ReminderHours.Chosen`), 20:00. Test: serisi 1 ve 5 olan, saati 8 olan okur 08'de alıyor, aynı gün ikinci bildirim gitmiyor. |
| 5 | "Son hatırlatma" / "Bundan sonra yazmayacağız" | İkisi de koddan kalktı. Susma kuralı aynen duruyor. |
| 6 | Uzunluk | Bütün türler başlıkta ≤24, gövdede ≤60 karakter. En uzun canlı adla denendi: "İskenderiye’nin Kayıp Kütüphanesi" (33 karakter). Sığmayan parça düşüyor; kesilmiyor. İstisna yalnız deneme (D) metinleri. |
| 7 | Günü tamamlama ve ilk 72 saat | Yapıldı. Ayrıntı aşağıda. |
| 8 | Teslim | Bu rapor. Kilit ekranı görüntüleri bekliyor (Mehmet, cihazda). |

### Kural 2-3 ve tekrar freni, kodda
- **Sıra:**
  1. deneme bitiyor
  2. ilk 72 saatteki yeni gelen
  3. seri kırıldı
  4. ara verenin 3. ve 7. günü
  5. seri
  6. haftalık
  7. yeni gelen (72 saatten sonra)
  8. kelime tekrarı
  9. quiz
  10. yeni bölüm
  11. yeni hikâye
  12. okuma saati

  Test: `Types_follow_the_24_december_order`.
- **Günü tamamladı** sayılan okur bugün şunlardan birini yaptı: bir hikâye bitirdi, Günün Quizi'ni ya da bir kelime çalışmasını bitirdi, ya da günlük hedef süresini doldurdu. O gün ona yalnız haftalık özet ve deneme uyarısı gider. Açıp çıkan okur günü tamamlamış sayılmaz.
- **Yeni gelen koşulu:** "hiç hikâye bitirmedi" (eski koşul `LastActivityDate < CreatedAt` idi). 20 saniye okuyan yeni okur artık düşmüyor.
- **Tekrar freni:** aynı hikâye için en çok 2 bildirim gider; %50'nin altında bırakılmış hikâye için 1. Frene takılan aday düşer ve hak bir alttaki türe geçer. Bunun için kayda hikâye kimliği (`ReadingTextId`) yazılıyor.
- **Okuma saati çay metni (E11b):** haftada en çok 2 kez.

## Kural ile kod çelişkisi ve verdiğim kararlar
1. **İlk 72 saatte "kaldığın yer" yalnız 1., 3. ve 7. günde gidiyordu.**
   - Sorun: 2. gün 30 saniye okuyan yeni okur ertesi gün seri bildirimi alıyordu. Bu, kural 2 ve 3 ile kuyruktaki testle çelişiyor.
   - Düzeltme: ilk 72 saatte yarım hikâyesi olan okura her gün "kaldığın yer" aday oluyor. Tekrar sınırını hikâye başına fren tutuyor (yarıyı geçmemiş hikâyeye 1, geçmişe 2 bildirim).
   - Doğrulama: düzeltme kaldırılınca üç senaryo testi kırılıyor.
2. **Gövdede iki bilgi (dalın `SecondLine` özelliği) kalktı.** Gövde ≤60 kuralıyla iki cümle sığmıyor.
3. **E4s, quiz serisi.**
   - Kod "Quizde {s+1}. gün" yazıyor; örnek: 3 gündür çözen okur "Quizde 4. gün" görüyor. Başlık bugün çözülecek günü sayıyor.
   - Listedeki örnek aynı sayıyı kullanıyor. Ekip tersini isterse tek satırlık bir değişiklik.
4. **1083 Tilki ve 120 Penguen kancaları ortak listede yok.** Eski deneme kodundan betiğe taşındı. Ekip listeye eklesin ya da betikten çıkarayım.
5. **Kural 8'in "daha kısa, aynı ya da düşük seviyede başka hikâye" seçeneği yazılmadı.**
   - Frene takılan hikâyenin yerine yolculuğun sıradaki durağı geliyor; durak yoksa hak alttaki türe geçiyor.
   - Seviye ve uzunluğa göre seçim ayrı bir sorgu ister; Adım 3'e bırakıldı.
6. **E1 denemesinin ayrı kodu (`E1StoryPilot`) kalktı.**
   - Deneme, aynı karma ve aynı kollarla A/B'nin içinde sürüyor.
   - Eski anahtarlar (E1P1A/B) kayıtta kalıyor. Yeni anahtarlar `h.B` / `.A`.
   - Önce/sonra okumasında iki anahtar ailesi ayrı sayılmalı.

## Açık (Mehmet'e değil, ekibe)
- **`NextHook` 43 cümlesi:** her biri bir SONRAKİ metni anlatıyor. Kanca olarak kullanılması için anlattığı metne eşlenmesi ve her birine ≤24 karakterlik başlık gerekiyor; başlıkları ekip yazar. Başlıklar gelince eşleme betiğini hazırlarım.
- **Kilit ekranı görüntüleri** (iPhone ve Android; kapalı ve açılmış hâl; küçük ekran): sunucu kodundan çıkarılamıyor, cihazda çekilmesi gerekiyor.
- Telefon bildirimlerinin yeni metinleri ayrı uygulama PR'ı (54'ün birinci işi). Adım 3 de ayrı PR.

## Test sonuçları (yerel; GitHub CI kapalı)
- Tam takım: 2.364 geçti, 3 atlandı. İlk turda kırılan 6 test eski beklentiydi (yansımayla çağrılan imza ve kola göre değişen gövde); düzeltilip tekrar koşuldu, tam takım sonra yeniden koşulmadı.
- Kuyruktaki senaryolar: `NotificationQueueScenarioTests`, 8 test, hepsi geçti.
  - 30 sn okuyan yeni okur "kaldığın yer" alıyor, seri bildirimi almıyor.
  - Hikâye bitiren o gün başka bildirim almıyor.
  - Pazar günü 48 saatlik okura haftalık özet değil yeni gelen bildirimi gidiyor.
  - İlk hikâyesi yarım, bugün quiz çözmüş okur: bugün bildirim yok, yarın "kaldığın yer".
  - Aynı hikâye için üçüncü bildirim gitmiyor, hak kelime tekrarına geçiyor.
  - Hikâyeyi önceden bitiren okura "yarım" bildirimi gitmiyor.
  - Serisi 1 ve 5, saati 8 olan okur 08'de bir kez alıyor.

## Mehmet'ten beklenen kararlar
1. PR'ın birleşmesi ve sunucu yayını: "yap".
2. `SetPushHooks_2026_12_24.sql`'nin canlıya çalışması: "yap". Yayından sonra çalışmalı; yayından önce çalışırsa zararsızdır ama kanca gitmez.
3. Kilit ekranı görüntüleri: iPhone ve Android'de çekilmesi.

## Turlarda elenenler
- Gövdede iki bilgi (`SecondLine`): ≤60 kuralına sığmadığı için elendi.
- Dalın `copy_v6` adı: yayına girmemiş bir adın kayıtta iki anlama gelmemesi için `copy_v7` seçildi.
- Kancası olmayan metinde de kol eki (`.A`) yazmak: deneme sayımını şişireceği için elendi.

## İtirazlar
- Metinlerin kendisi `ortak/bildirim_metinleri.md`'den alındı; o liste ekip turlarından geçmişti. Kodlamada yeni metin yazılmadı, yalnız sığmayan parçaların düşme sırası belirlendi. Bu sırada itiraz çıkmadı.
- Kendi itirazım (kabul edildi ve koda girdi): yukarıdaki çelişki 1.
