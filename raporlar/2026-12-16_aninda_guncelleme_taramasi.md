# Anında güncelleme taraması

16 Ara 2026. Salt okuma, kod okuyarak; cihazda doğrulanmadı.
Depo: `Flutter`, dal: `main` (son kayıt c8863ba5). Kod değiştirilmedi.

## 1. Profil iddiası: `profile_page.dart:546–552`

İddia kısmen doğru, kısmen yanlış.

**Doğru olan:**
- `profile_page.dart:544–552`: `build` her çalıştığında `FutureBuilder`'ın verisi `_lastLevelGoal`'ın üstüne yazılıyor (`_lastLevelGoal = snapshot.data;`, satır 552).
- `ProfilePage` `main.dart:719` içinde `const` listede ve `IndexedStack` (`main.dart:1236`) tüm çocukları baştan kuruyor. `initState` (`profile_page.dart:107`) oturumda bir kez çalışıyor, ilk `_levelGoalFuture` (`:112`) bir daha çekilmiyor.

**Yanlış olan (kodda görünen):**
- `snapshotStream` dinleyicisi her yayında `_lastLevelGoal`'ı yeniliyor ve aynı `setState` içinde `_levelGoalFuture = Future.value(_lastLevelGoal!)` yapıyor (`profile_page.dart:141–172`, özellikle `:172`). Yani Future eski kalmıyor, her yayından sonra taze değere dönüyor.
- Eski sonuç yalnız bir kare yazılıyor: Future nesnesi değişince `FutureBuilder` önceki veriyi tutuyor, o karede `:552` eski veriyi yazıyor, ardından Future bir sonraki mikro görevde bitip taze veriyle yeniden çiziyor. Sonuç kalıcı eski seri değil, en fazla bir kare titreme. (Flutter `FutureBuilder` davranışından çıkarım; cihazda görülmedi.)
- `:1167` (`_fetchLevelAndGoals` bitişinde `_lastLevelGoal = result`) `snap`'i `:1141`'de, `getProjection` beklemesinden ÖNCE okuyor; arada gelen taze yayını bir an ezebilir. Aynı kare düzeltmesi geçerli (build yine Future'dan okuyor).

**Sonuç:** Profil "uygulamanın açıldığı andaki seriyi gösteriyor" tarifi `:546–552` ile açıklanamıyor. Kalıcı bayatlık yukarı akışta (XPStateService) aranmalı. Güçlü adaylar:

1. Akışa hiç yayın düşmüyor. Günün Quizi / metin quizi / kelime çalışması seriyi yalnız sunucu cevabında `streak > 0` ise yazıyor (`xp_state_service.dart:342`, `applyXpEvent` içindeki `streak > 0` koşulu). Cevapta seri yoksa (kelime çalışması: `vocabulary_repository_impl.dart:902–908`, `streakData` null olabilir) yayın olmaz.
2. İlerleme çubuğu ve rütbe yayını `levelProgress` yalnız `/level` çekiminden geliyor (`xp_state_service.dart:467`). Quiz ve kelime yolları `applyXpEvent` ile yalnız toplam XP yazıyor. XP sayısı değişir, çubuk eski kalır. Profil çubuğu `levelInfo?.xpProgress`'tan (`profile_page.dart:559`), ana sayfa kartı ise XP'den hesaplıyor (`home_header.dart:147–169`): iki ekran farklı davranır.
3. `/streak` ve `/level` okumaları önbellekli (5 dk, `cache_interceptor.dart`); `ApiReadingSession`, `ApiQuiz`, `ApiReadingQuiz`, `ApiUserVocabulary` yazmaları bu uçları düşürmüyor (`cache_interceptor.dart:37–61`). Önbellek atlayan tek yol `syncAfterActivity` / `refreshIfStale`. Genel `fetchFromAPI()` (profil `initState:116`, ana sayfa `home_page.dart:543`, `auth_bloc.dart:917`, okuyucu çıkışı `advanced_reader_page.dart:5519`) eski seriyi geri getirebilir; koruma yalnız 60 sn (`xp_state_service.dart:495–496`).
4. Okuma yolunda `_creditCompletion` `xpEarned <= 0` ise hiç senkron yapmıyor (`reading_session_service.dart:156`). XP vermeyen bitişte (tavan, tekrar) seri tazelenmez.

## 2. Yüzey x olay tablosu

Gösterim: **e** = 2 sn içinde dokunmadan yenilenir, **h** = yenilenmez, **b** = belirsiz, **–** = olayla ilgisiz. Hepsi kod okumasından; cihazda sınanmadı. "e" ağ gecikmesi hariç (okuma yolunda iki istek gerekir).

Olaylar: OK okuma bitişi, GQ günün quizi, MQ metin quizi, KW kelime çalışması, RZ rozet kazanma, YD yolculuk durağı bitişi, AV avatar aşaması, PR Premium satın alma.

| Yüzey | Kaynak | OK | GQ | MQ | KW | RZ | YD | AV | PR |
|---|---|---|---|---|---|---|---|---|---|
| Ana sayfa üst bilgi: seri, XP, rütbe, çubuk | akış: `snapshotStream` (`home_header.dart:102`); rütbe/çubuk XP'den hesap (`:147–169`) | e | e | e | e | – | – | – | e (`:258`) |
| Ana sayfa seri şeridi: sayı | akış: `streakStream` (`home_page.dart:145`) | e | e* | e* | b | – | – | – | – |
| Ana sayfa seri şeridi: hafta noktaları | `ValueNotifier streakWeek` (`home_page.dart:1669`); yalnız `_fetchFromAPI` yazıyor (`xp_state_service.dart:503`) | e | h | h | h | – | – | – | – |
| Profil: seri | akış `snapshotStream` (`profile_page.dart:141`) | e | e* | e* | b | – | – | – | – |
| Profil: en uzun seri | aynı akış (`:160–164`) | e | e* | e* | b | – | – | – | – |
| Profil: XP | aynı akış (`:144–152`) | e | e | e | e | – | – | – | – |
| Profil: rütbe adı | tek seferlik: `_lastProfile.levelName` (AuthBloc, `profile_page.dart:570–584`) | b | b | b | b | – | – | – | – |
| Profil: ilerleme çubuğu | akış ama `levelProgress` yalnız `/level` çekiminden (`:153–155`) | e | h | h | h | – | – | – | – |
| Profil: rozet şeridi | `_badgesFuture`, rozet sayısı akışıyla yenilenir (`:173–175`) | – | – | – | – | b | – | – | – |
| Profil: avatar | `AvatarStore` ChangeNotifier (`:697–703`) | – | – | – | – | – | – | e | e (`:119`) |
| Rozetler sayfası | `badgeCountStream` ile `_refreshData` (`badges_page_v2.dart:53–58`); liste 30 dk önbellek (`features/game/services/game_service.dart:173–177`) | – | – | – | – | b | – | – | – |
| Yolculuk kartı (ana sayfa) | `JourneyService.state` ValueNotifier (`journey_service.dart:40`); `load()` okuma kaydı yayınında (`journey_home_card.dart:54–57`) ve bitiş sahnesi kapanınca (`advanced_reader_page.dart:2958`) | b | – | – | – | – | b | – | – |
| Yolculuk sayfası | aynı notifier (`journey_page.dart:96`, `:193`) | b | – | – | – | – | b | – | – |
| Avatar: ana sayfa | `AvatarStore` (`home_header.dart:375`); aşama yalnız ilerleme POST cevabından (`reading_session_service.dart:257`) | – | – | – | – | – | – | e | – |
| Kariyer sayfası: XP, seri | `StreamBuilder snapshotStream` (`career_page.dart:286`) | e | e | e | e | – | – | – | – |
| Kariyer sayfası / şeridi: tahmin (ETA), seviyeler | tek seferlik Future (`career_page.dart:196–197`, `career_strip.dart:58`) | h | h | h | h | – | – | – | – |
| Haftalık özet sayfası | tek seferlik Future, açılışta çekilir (`weekly_summary_page.dart:85`) | e** | e** | e** | e** | – | – | – | – |
| Haftalık özet hazır kartı (ana sayfa) | `streakWeek` + tamamlanma tarihleri (`weekly_ready_card.dart:78–95`) | e | h | h | h | – | – | – | – |
| Günün Quizi seri satırı | akış `streakStream` (`daily_quiz_landing.dart:111`) | e | e* | e* | b | – | – | – | – |
| Keşfet devam rafı | akış `LastReadManager.updates` (`book_list_page.dart:104`), IndexedStack'te canlı | e | – | – | – | – | – | – | – |

`*` Yalnız sunucu cevabı seriyi döndürürse. Quiz cubit'leri döndürüyor (`reading_quiz_cubit.dart:143–148`, `vocabulary_quiz_cubit.dart:496–501`); kelime çalışması (`vocabulary_repository_impl.dart:902–908`) için sunucu `streak` veriyor mu bilinmiyor, o yüzden "b".
`**` Sayfa her açılışta yeniden çekiyor; açıkken yenilenmez (kullanıcı zaten başka sekmeden gelir).

## 3. Yalnız "hayır" ve "belirsiz" satırlar için notlar

- **Hafta noktaları ve hazır kart (GQ/MQ/KW: h).** `streakWeek` yalnız `/streak` çekiminde yazılıyor (`xp_state_service.dart:503`). Quiz ve kelime yolları sayıyı akıtıyor ama hafta şeridini tazelemiyor; bugünün noktası ancak sekme dokunuşunda `refreshIfStale` ile (30 sn kısıtı, `xp_state_service.dart:381`) dolar.
- **Profil çubuğu (GQ/MQ/KW: h).** Yukarıda 1.2. `levelProgress` yalnız `/level`'dan. Ana sayfa XP'den hesapladığı için doğru, profil yanlış gösterir.
- **Profil rütbe adı (b).** `_lastProfile` AuthBloc'tan. Rütbe atlama yalnız SignalR `levelUp` ile (`main.dart:1048`) AuthBloc yenilemesi tetikliyor. SignalR gelmezse eski ad kalır.
- **Rozet (RZ: b).** Rozet kazanımı iki yoldan: SignalR `badgeEarned` ve `xpChanged` sonrası 1,5 sn'lik yoklama (`main.dart:1040–1046`). İkisi de SignalR'a bağlı; bağlantı yoksa yoklama 300 ms. Sayfa/şerit yeniden çekimi `badgeCountStream` yayınına bağlı (`incrementBadgeCount`, `main.dart:1137`). Liste 30 dk önbellekli, yama `markBadgeEarnedInCache` ile.
- **Yolculuk (OK/YD: b).** `load()` iki tetikte: okuma kaydı yayını ve bitiş sahnesi kapanışı. Birincisi anlık olabilir, ikincisi kullanıcının sahneyi kapatmasına bağlı. Cihazda sürelendirilmeli.
- **Ana sayfa seri sayısı, KW (b).** Kelime çalışmasında sunucu `streak` döndürmüyorsa akışa yayın düşmez.
- **Kariyer ETA (h).** Sayfa/şerit açıkken `getProjection` bir daha çekilmiyor; ana sayfadaki `career_strip` IndexedStack içinde kalıcı, orada oturum boyunca eski kalır.

## 4. En küçük düzeltme noktaları

1. `xp_state_service.dart:323` `applyXpEvent` sonu: XP değiştiyse `levelProgress`, `levelLabel`, `xpForNextLevel` tek kaynaktan türetilsin ya da `/level` önbelleksiz çekilsin (çubuk ve rütbe quiz/kelime sonrası).
2. Seri artıran her yol (`reading_quiz_cubit.dart:143`, `vocabulary_quiz_cubit.dart:496`, `vocabulary_repository_impl.dart:904`) cevaptan sonra `syncAfterActivity` (veya en az `/streak` önbelleksiz + `streakWeek` yazımı) çağırsın. Hafta şeridi için `xp_state_service.dart:503` tek yazar.
3. `reading_session_service.dart:156`: `xpEarned <= 0` erken dönüşü kalksın veya yalnız XP kısmı atlansın.
4. `profile_page.dart:546–552`: `_lastLevelGoal` yazımı yalnız ilk dolumda (örn. `_lastLevelGoal == null`) olsun; böylece tek kare titreme ve `:1167` yarışı da kapanır. Asıl kök neden değil, ek güvence.
5. `profile_page.dart:570–584`: rütbe adı `snapshot.levelLabel`'dan veya `resolveLevel`'dan (ana sayfa gibi) gelsin.
6. `xp_state_service.dart:381` `refreshIfStale` kısıtı: etkinlik sonrası (`lastActivityAt` bugün ve son çekimden yeni) kısıt atlansın; profil sekmesine her girişte tazeleme (`main.dart:1279`) zaten var, 30 sn kısıtı ona takılıyor.
7. `xp_state_service.dart:413` `_fetchFromAPI`: önbellekli genel çekim, 60 sn korumadan sonra eski seriyi geri yazabilir; `/streak` her zaman `skipCache` ile çekilsin ya da `ApiProgressStats` önbelleği quiz/okuma yazmalarında düşsün (`cache_interceptor.dart:37–61`).
8. `career_strip.dart:58` ve `career_page.dart:197`: ETA için `snapshotStream`'e bağlı yeniden çekim (düşük öncelik).

Cihazda doğrulanması gerekenler: tablodaki tüm "e" ve "b" hücreleri, 2 sn ölçümü, SignalR'ın gerçekte ne kadar sıklıkla ulaştığı.
