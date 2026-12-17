# Mehmet'in telefon denemesi: bulgular (18 Ara 2026, editör)

**Kaynak:** kuyruk T00000000000000000000 (madde 1, 2, 4, 5, 6, 7).
- Telefondaki derleme: `test/build54-device`. İçinde `main`, #35, #36 ve #37 var.
- Hepsi salt okuma. Kod henüz yazılmadı.

## 1. Ekran erken kararıyor: HATA, nedeni bulundu
- 10 dakika kararı kodlandı: Flutter #35 (`feat/reader-screen-10min`, d5cef355). Henüz birleşmedi, ama telefondaki derlemede var. Yani Mehmet 10 dakikalı kodu denedi ve ekran yine erken karardı.
- **Neden:** Bitiş sahnesinden sıradaki hikâyeye geçiş `_replaceWithReader` ile oluyor (`advanced_reader_page.dart:3631`).
  1. Yeni okuyucu açılıyor ve ekran kilidini alıyor (`WakelockPlus.enable`).
  2. Ardından eski okuyucu rotası kaldırılıyor. Onun `dispose`'u `_release()` ile kilidi bırakıyor (`WakelockPlus.disable`). Kilit uygulama genelinde tek.
  3. Yeni okuyucunun denetleyicisi `_held = true` sandığı için dokunuşlarda kilidi yeniden almıyor.
  4. Ekran, telefonun kendi kilitlenme süresiyle (30 sn – 1 dk) kararıyor.
- **Kimi etkiliyor:** Yolculukta ya da dizide "sıradaki hikâye" ile ilerleyen herkes. Mehmet tam bunu yaptı: 00:58 durak 4, 01:00 yolculuk bitişi.
- **Düşük güç modu değil:** Mehmet'in 01:00 ekran görüntüsünde pil yeşil.
- **Arka plana geçiş de değil:** wakelock_plus iOS'ta kilidi koruyor (`UIApplication+idleTimerLock.m`).
- **Önerilen düzeltme:** #35'e bir commit. Kilit, açık okuyucu sayısıyla tutulur: ilk okuyucu alır, son okuyucu bırakır. Eski sayfanın kapanması yenisinin kilidini bırakamaz. Test: iki denetleyici, eskisi kapanınca kilit açık kalmalı.

## 2 ve 6. İkinci yolculuk 4 durak: HATA DEĞİL, karar gereği
- Mehmet'in ilk yolculuğu `starter-b1` (B1, 4 durak): The Good Plates, The Tin Teapot, The Frame, Why Italians Love Talking. 19 Kas'ta atanmış, 18 Ara 01:00 TR'de bitmiş.
- Sıradaki `starter-a1` (A1, 4 durak): Show Me Your Dinner, One More Story, Who Ate My Biscuits?, Lights Out. 1. durak daha önce okunduğu için ekranda "1/4" görünüyor.
- **Neden A1:** Mehmet'in ölçülen seviyesi şu an A1 (`CurrentCefrLevel = 1`). 22 Kas kararı (`JourneyService.NextJourneyAsync`): seviye yolculuğun seviyesinden farklıysa sıradaki yolculuk yeni seviyenin başlangıç yolculuğudur. B1 zinciri (`world-cities-b1`, 10 durak) seçilmedi.
- "Köprü 6 durak" planı bu hesapta devreye girmedi. Canlıdaki A1 başlangıç listesi, `2026-12-11_yolculuk_plani.md`'deki listeden farklı (Don't Go Into the Kitchen ve Very Short yok; Who Ate My Biscuits? ve One More Story var). Ekip, planın mı canlının mı geçerli olduğuna karar versin.

## 4 ve 7. Yolculuk sonunda gözlük geldi, atkı gelmedi: HATA DEĞİL, sunucu #75 canlıda yok
- Canlı sunucu (`master`) eski kuralla çalışıyor: aşama = bitirilen yolculuk sayısı (`ReaderAvatar.RaiseStageAsync`, tavan 3). İlk yolculuk bitince aşama 1 oluyor, yani gözlük.
- "2. durakta gözlük, yolculuk sonunda atkı" kuralı sunucu #75'te (`feat/avatar-item-thresholds`). Açık, birleşmedi. Telefondaki uygulama yeni merdiveni gösteriyor, sunucu eskisini uyguluyor.
- Olay oluştu: 01:00:14 `avatar_item_earned {asama: 1, yolculuk_id: 3}` (UserEvents, `user_action`).
- **Aynı durumda:** canlıda aşama 1'de 13 okur var. #75 açılışta geriye dönük betikle bunları yeni kurala göre 2'ye çıkarır; ayrıca canlıya yazma gerekmez.
- **Yine de açık bir uygulama sorunu var:** aşama 0'dan 2'ye birden çıkarsa `AvatarStore.applyServerStage` kutuda yalnız son eşyayı (atkı) gösteriyor; gözlük sessizce takılıyor (`AvatarItem.earnedLastAt`). Kuyruğun ilkesi "hak edilen her eşya verilir". Dieter karar versin: iki kutu art arda mı, tek kutuda iki eşya mı? Sonra kodlanır.

## 5. Kutu açılmadan eşya görünüyor: HATA, nedeni bulundu
- `item_box_opening.dart:439-460`: kapalı kutunun üstünde silik eşya çizimi (`_ItemArt(ghost: true)`) ve eşyanın adı (`GÖZLÜK`) duruyor. Açılış başlayınca `_Beat.hintOut` (0,65–0,90 sn) ile kayboluyor. Bu "ipucu" ilk prototipten kalma.
- **Önerilen düzeltme:** İpucu bloğu tamamen kalkar; `ghost` çizimi, `hintSize`, `hintOut` ve `_Stage.hintTop` da kalkar. Eşya ancak kapak açılınca yükselir (`_risingItem`), adı başlıkta gelir. #37'nin üstünde ayrı PR.
- Kabul: kapalı kutu ekranında eşya ve adı yok (widget testi).

## Ekip kararı (T0000000000000000000): çıkışta kaydetme
- Raf yalnız tek metin gösteriyor (`_continueCandidate`, `firstOrNull`). Kalabalıklaşma olmaz, eşik gerekmez.
- Önerilen düzeltme: okuyucu kapanırken ve uygulama arka plana geçerken `_persistLastRead` bir kez daha çağrılır. `main`'den ayrı PR, 53'e girer.
- `build53_verify_test`'e "10 sn içinde çık" senaryosu eklenir.

## Sarah Premium (salt okuma)
- Ayrı bakılacak; bu raporda yok.
