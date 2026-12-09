# İlk Deneyim — Keşif Tablosu

Kaynak talimat: *İlk Deneyim — 7 Dokunuş · v1 · 13 Eyl 2026*
Doldurulma: 2026-09-13 · Uygulanan dokunuşlar: **ortak sistem + D2 + D3**

Bu tablo talimatın §0 şartıdır: kod yazmadan önce gerçek değerler okunur, mock'un
değerleri değil. Mock ile uygulama çeliştiğinde uygulama kazanır.

---

## Genel keşif (bir kez)

### (a) Mevcut ipucu/balon bileşeni var mı?

**Yeniden kullanılabilir bileşen YOK.** Üç yakın örnek bulundu, hiçbiri genel
amaçlı değil:

| Ne | Yer | Neden yetmiyor |
|---|---|---|
| `ToastOverlay` / `context.showToast` | `lib/core/widgets/toasts.dart:12`, uzantı `:264` | Uygulamanın gerçek geçici mesaj altyapısı: overlay, otomatik kapanma, kanal kısıtlama, `SemanticsService` duyurusu, `SceneSuppression` erteleme. Ama **ekranın TEPESİNE** sabit; bir karta ya da sekmeye işaret edemiyor. |
| Okuma ekranı satır içi bandı | `advanced_reader_page.dart` (eski `_buildWordTapHint`) | Metnin üstünde satır içi kutu: içeriği AŞAĞI İTİYOR, kapatma çarpısı var, 💡 emojisi var, cümlesi 16 kelime. Talimatın kuralları (düğme yok, ≤9 kelime, yerleşimi bozmaz) hiçbiri tutmuyor. |
| Kart modu kaydırma ipucu | `flashcard_widget.dart:41,55` | Düz `Text`, ham `SharedPreferences` sayacı, yalnız o ekrana özel. |

Yanlış pozitifler: `Tooltip` (Material'in uzun basma ipucu, `page_header.dart:149`),
`WordBalloon` (çeviri balonu), onboarding adımına özel `_WordTooltip`.

**Karar:** `HintCard` yeni yazıldı (`lib/core/widgets/hint_card.dart`) ama
`ToastOverlay`'in deseni örnek alındı: overlay katmanı + `SceneSuppression`
kapısı. Kalıcılık için yeni bir mekanizma yazılmadı, `FirstExperienceFlags`
kullanıldı.

### (b) Haptic kullanımı ve şiddeti

Depoda sarmalayıcı yok, her çağrı ham `HapticFeedback.*`. Yerleşik anlamlar:

| Şiddet | Anlam | Örnek |
|---|---|---|
| `selectionClick` | seçenek seçme / **kelimeye dokunma** | `advanced_reader_page.dart:2424`, `quiz_question_view.dart:252` |
| `lightImpact` | hafif onay, kart çevirme | `flashcard_widget.dart:122` |
| `mediumImpact` | onaylanmış birincil eylem / **uzun basma** | `advanced_reader_page.dart:2451`, `paywall_components.dart:138` |
| `heavyImpact` | tamamlama, kutlama zirvesi | `vocabulary_study_page.dart:268` |

**Uygulanan:** D2 ödülünde `lightImpact` (talimat böyle diyor ve kelime
dokunuşunun kendi `selectionClick`'inden ayrışıyor). D3'te **hiç haptic
eklenmedi** — uzun basmanın kendi `mediumImpact`'i var, ikincisi çift titreşim
olurdu.

### (c) Animasyon süre/eğri sabitleri

**`AppAnimations`** var: `lib/core/theme/app_animations.dart:20`.
Süreler `instant 100 / fast 200 / normal 300 / medium 400 / slow 500 …`,
eğriler `easeOutCurve (easeOutCubic)`, `springCurve (easeOutBack)`, …

- **Eğri:** mock `cubic-bezier(.2,.8,.2,1)` diyordu; `AppAnimations.easeOutCurve`
  görsel olarak aynı işi yapıyor ve zaten tek kaynak → **uygulamanın eğrisi
  kullanıldı**.
- **Süreler:** 450 ms sette yok (400 ve 500 var). Talimatın kabul kriteri
  450/300/250'yi şart koştuğu için bu üç süre `HintCard` içinde tek yerde
  tanımlandı.

Uyarı: `AppAnimations` depoda yaygın olarak **yok sayılıyor**; ekranlar
`Duration(milliseconds: 220/240)` gibi değerleri satır içi yazıyor.

### (d) Yerel bayraklar nereye yazılır?

- **SharedPreferences** = basit bool/int bayraklar (29 dosyada 83 doğrudan çağrı).
- **Hive** = yapılandırılmış veri (`StorageManager`, `CacheManager`).

**Kritik bulgu:** çıkışta (`auth_bloc.dart:625` sekiz adımlı temizlik) Hive ve
kasa temizleniyor ama **SharedPreferences hiç temizlenmiyor**. Yani düz bir
bayrak yazılsa ikinci kullanıcı ilk kullanıcının gördüğü ipuçlarını hiç
görmezdi.

**Uygulanan çözüm:** `FirstExperienceFlags`
(`lib/core/services/first_experience_flags.dart`) bayrakları
`fx_<userId>_<ad>` biçiminde **kullanıcı kimliğiyle isim alanına** yazıyor →
"hesap değişince sıfırlanır" şartı kurgu gereği sağlanıyor, silme kancası
gerekmiyor. Kapsam `auth_bloc.onChange` içinde her kimlik değişiminde
güncelleniyor.

---

## D2 · Okuma — kelimeye dokun ✅ uygulandı

| Alan | Bulgu |
|---|---|
| Ekran + route | `lib/features/reader/presentation/pages/advanced_reader_page.dart`, route `/reader` (`main.dart`) |
| Zemin | `ReaderPalette.of(themeManager.currentTheme).page` — okuma ekranı kendi paletini kullanıyor (açık/sepya/koyu), krem sistemine bağlı değil |
| Kelime vurgu rengi | `ReaderPalette.wordHighlight`: açık `#FCE0BC`, sepya `#F7D3A4`, koyu `#4A3927` (`reader_palette.dart:31,53,76`) |
| Gövde fontu | `themeManager.fontType.fontFamily` — kullanıcı seçiyor (serif seçeneği `FontType.serif` = Lora). Bitiş ipucunda sabit `'Lora'` (`:1656`) |
| Kelime dokunma | Tek `Text.rich`; kelimeler ayrı widget DEĞİL. `GestureDetector(onTapUp)` → `ReaderPageBodyState.hitTest(globalPosition)` → `ReaderHit(wordIndex, sentenceIndex, isWord)` |
| Kelime kutusu | `ReaderPageBodyState.rectFor(pageStart, pageEnd)` (`reader_page_body.dart:150`) — balon kuyruğu için yazılmış, nokta da bunu kullanıyor |
| Mevcut ipucu | Satır içi bant + `word_tap_hint_seen` bayrağı → **kaldırıldı**, bayrak KORUNDU (kapatmış kullanıcıya tekrar gösterilmiyor) |
| Animasyon sabitleri | `ReaderMetrics.balloonOpen 180ms`, `balloonClose 120ms`, `balloonLifetime 6s` (`reader_palette.dart:180+`) |

**Plandan sapma (gerekçeli):** hedef kelime kuralı "metnin vocabulary setinde
olan" kelimeyi istiyordu. O küme okuma ekranına **hiç gelmiyor** — `BookModel`
taşımıyor, bloc'ta yok. Bu yüzden planın yedek kuralı birincil kural olarak
uygulandı: ilk paragrafta 5+ harfli, cümle başı olmayan, büyük harfle
başlamayan ilk kelime; yoksa ikinci paragrafın ilk 6+ harfli kelimesi. Küme
ileride gelirse filtre tek satır.

**Nokta nerede çiziliyor:** kaydırma içeriğinin içindeki `Stack`'te
(`_hintStackKey`). Böylece (1) yerleşimi hiç değiştirmiyor, (2) kaydırmada
kelimeyle birlikte gidiyor — talimatın iki şartı da yerleşim değişmeden
karşılanıyor. Kutu ancak ilk kare çizildikten sonra var olduğu için bir kare
sonra yeniden çizim tetikleniyor.

---

## D3 · Okuma — cümleye basılı tut ✅ uygulandı

| Alan | Bulgu |
|---|---|
| Tetik | `GestureDetector(onLongPressStart)` → `_gestureArbiter.onLongPress` → `SpeakSentence` komutu (`:1496`, `:2442`) |
| Cümle sınırı | `parsed.layout.sentences[hit.sentenceIndex]`; sayfa sınırını aşan cümlede `bloc.computeSentenceIndex` + `sentenceTextAt` ile BÜTÜN cümle alınıyor |
| Çeviri UI | `_showSentenceOverlayPremium(...)` — overlay, sheet değil |
| Mevcut haptic | `HapticFeedback.mediumImpact()` (`:2451`) — ipucu ikincisini EKLEMİYOR |
| Kota | `EntitlementService().canTranslate` kontrolü var; kota dolmuşsa `_showTranslationLimitDialog` |

**Tetik kararı:** talimatın 1. seçeneği uygulandı — aynı cümlede **ikinci**
kelime dokunuşu, anlam paneli kapandıktan 400 ms sonra. Bir kelimeye dokunmak
merak, aynı cümlede ikincisi zorlanma işareti; ipucu tam o an isabetli. D2
tamamlanmadan gösterilmiyor. Tekrar tavanı `hint_long_press_count < 2`.

**Uygulanmayan:** cümlenin arkasına vurgu zemini + genişleyip sönen çerçeve.
Sebep: okuma ekranındaki vurgu boyaması `ReaderHighlightPainter` üzerinden
metnin ölçülmüş span'iyle yapılıyor ve o boyayıcı ses eşzamanlamasıyla
paylaşılıyor; oraya geçici bir çerçeve eklemek sesle senkron vurgu yolunu
riske atıyor. İpucu kartı + mevcut uzun basma geri bildirimi mesajı taşıyor.
Çerçeve istenirse ayrı iş olarak `ReaderHighlightPainter`'a eklenmeli.

---

## D1 · Ana sayfa — ölçüm kartı (bekliyor)

| Alan | Bulgu |
|---|---|
| Ekran + route | `lib/features/home/presentation/pages/home_page.dart:54`; `/home` → `AppShell(initialIndex: 0)` (`main.dart:434`), kabukta `HomePage(showBottomNav: false)` ve **Scaffold döndürmüyor** (`:1259`) |
| Zemin | `AppColors.backgroundCream` (#FAF3EA) + `AppGradientBackground` (220 px üst gün ışığı, `#FDE6C4`) |
| Kart | `Colors.white` (token DEĞİL) + `AppColors.warmBorder` #EDE2D2, gölge `AppShadows.warmCardShadow` |
| Köşe | Ham sayılar: HomeHeader 16, FirstReadCard 22, DailyWordTaskCard 20, LevelMeasureOfferCard 18 |
| Vurgu | `AppColors.primary` #FF9500 — **mock'un #FF9500'ü ile aynı**, uyarlama gerekmiyor. Sıcak türevler: `warmAccent #FF8A00`, `warmAccentDeep #C86A18`, `warmAccentSoft #FFF1DC` |
| Fontlar | Global `Inter` (`app_design_system.dart:114`); serif `'Lora'` ana sayfada da var (`first_read_card.dart:312`, `level_measure_offer_card.dart:109`) |
| Greeting altındaki ilk kart | Yeni kullanıcıda **`FirstReadCard`**, geçmişi olanda `ContinueReadingCard` |
| Mevcut teklif kartı | **`LevelMeasureOfferCard`** — `level_measure_offer_card.dart:19`; kapısı `_minReadTexts = 3`, reddedilince `level_measure_offer_dismissed_until` ile 14 gün susuyor, ayrıca sunucu `remeasureAvailability()` kontrolü |
| Boş durum | Sayfa düzeyinde yok; raf başına `_buildEmptySection` (`noRecommendedBooks`) |

**D1 için karar notu:** talimat "koyu kart varsa kullan, yoksa açık kart" diyor —
uygulamada koyu kart dili YOK, açık kart + vurgu renkli tek düğme kullanılacak.
Ayrıca **mevcut `LevelMeasureOfferCard` ile aynı iş**: yeni kart yazmak yerine o
kartın eşiği (3 metin) yeni kullanıcı için 0'a indirilip metni değiştirilecek —
talimatın "mevcut widget'ı yeniden kullan" kuralı bunu gerektiriyor.

---

## D4 · Defter — boş durum (bekliyor)

| Alan | Bulgu |
|---|---|
| Ekran + route | `vocabulary_notebook_page.dart:30`; `/vocabulary` → `AppShell(initialIndex: 2)` |
| Kart | `VocabularyWordCard` — köşe 18 (`_radius`), `AppShadows.warmCardShadow` |
| Serif | **Var**: kelime `'Lora'` 20 `w700`, örnek cümle `'Lora'` 14 (`vocabulary_word_card.dart:71,166`) → talimatın serif şartı karşılanıyor, yeni font paketi gerekmiyor |
| Mevcut boş durum | **Var**: `_EmptyState` (`vocabulary_word_list.dart:288`). Metinler: `vocabWelcomeTitle` "Kelime Defterine Hoşgeldin!", `vocabWelcomeDesc`, `vocabEmptySrsHint`, CTA `startByReading` |
| Liste animasyonu | `AnimatedListItem` (mevcut), kart giriş gecikmeleri satır içi 220/240 ms |

**Not:** 1–9 kelime aralığındaki serif satır, mevcut `_EmptyState`'in yanına
DEĞİL, listenin son öğesi olarak eklenecek (talimat böyle diyor); 0 kelimede
mevcut boş durum aynen kalıyor, yalnız metni gözden geçirilecek.

---

## D5 · Quiz sekmesi — boş durum + rozet (bekliyor)

| Alan | Bulgu |
|---|---|
| Ekran | `vocabulary_quiz_page.dart:19` — **adlandırılmış route YOK**; sekme 3 `IndexedStack`'te `SizedBox.shrink()`, dokunuşta `MaterialPageRoute` ile PUSH ediliyor (`main.dart:1149`) |
| Mevcut boş durum | **Var**: `_buildEmptyNotebookView` (`:147`), state `VocabularyQuizEmptyNotebook`. Kapı **0 kayıtlı kelime** (0 bitirilen metin değil) |
| Metinler | `quizEmptyNotebookTitle` "Defterin henüz boş", `quizEmptyNotebookBody`, CTA `quizEmptyNotebookCta` "Okumaya başla" → `openShellTab(booksTabIndex)` |
| Serif | Bu ekranda yok (kart ve sonuç ekranında var) |
| Alt bar rozet desteği | **KISMİ**: yalnız profil sekmesinde tek sabit kırmızı nokta — `_ProfileAvatar(showDot:)` (`main.dart:1412`, nokta `:1468`, 11×11, `AppColors.error`, 2 px beyaz kenar). Diğer dört sekme çıplak `Icon` (`:1332`) → `_buildItem` genelleştirilmeli |
| Alt bar | `_GlobalBottomNav` (`main.dart:1219`), sekmeler: Ana sayfa · Kitaplar · Kelime · Quiz · Profil. Aktif `AppColors.primary`, pasif `textPrimary @0.55`, seçili pil `white @0.85` r22, bar `#BFFFFFFF` + blur 18, r32 |

---

## D6 · Profil — seri boş durumu (bekliyor)

| Alan | Bulgu |
|---|---|
| Ekran + route | `profile_page.dart:60`; `/profile` → `AppShell(initialIndex: 4)` |
| Zemin | **Krem sistemi DEĞİL**: `colorScheme.primary @0.05 → colorScheme.surface` gradyanı (`:971`). Kartlar `colorScheme.surface`, köşe 16, satır içi gölge |
| Serif | **Hiç yok** — talimatın serif satırı burada italik gövde fontuna düşecek (talimat bunu zaten öngörüyor) |
| 7 günlük halka | **YOK.** Profildeki tek seri göstergesi `_StatsStrip` içindeki pil (`:2344`): r24, `primary @0.07`, alev ikonu, seri metni + en uzun seri. `streakProgress` çağrı yerinde sabit `0` (`:1179`) ve bar dalı boş blok (`:2398`, ölü kod). Depoda hafta/halka widget'ı aranmış, yalnız `XPProgressRing` ve `study_empty_state.dart:513`'teki `_RingPainter` var → **halkalar sıfırdan yazılacak** |
| "Yeniden ölç" | `_settingsTile` (`:1584`), `levelRemeasureButton` "Seviyeni yeniden ölç" → `_openRemeasure` → `showLevelRemeasureSheet` |
| Katılma tarihi | Profilde YOK; `/profile-details` sayfasında `_formatJoinDate` (`profile_details_page.dart:624`) |

---

## D7 · Sabah tekrarı — ilk kart yönergesi (bekliyor)

| Alan | Bulgu |
|---|---|
| Ekran | `vocabulary_study_page.dart:34` — route YOK, hep push |
| Zemin | `AppColors.backgroundCream` + `StudyBackdropLetter` (320 px Lora harf) |
| Kart | `StudyScene.cardRadius = 28`, `StudyScene.cardShadow` (blur 40, offset 0,18) |
| Serif | **Yoğun**: `StudyScene.serif = 'Lora'` — kelime 52 `w600`, bağlam cümlesi 16 |
| Etkileşim | **Kaydırma VAR** (bu turda eklendi): kart parmağı takip ediyor, sağ = Biliyorum, sol = Bilmiyorum, eşik `genişlik × 0.28` veya hız 500 px/sn, eşiğe ulaşmazsa `easeOutBack` ile yaylanıyor |
| Niyet etiketi | `_SwipeIntent` (`flashcard_widget.dart:445`) — kaydırma yönünün cevabını gösteren çip zaten eklendi |
| Düğmeler | `_AnswerButton` ×2: "Bilmiyorum" (beyaz/`warmBorder`), "Biliyorum" (`warmAccentSoft`/`warmAccentDeep`) |
| Mevcut ipucu | `vocabSwipeToAnswer` "Cevaplamak için kaydır" — düz `Text`, `vocab_swipe_hint_shown_count` sayacı, 3 gösterim |

**D7 notu:** kaydırma var, dolayısıyla talimatın uyarlama dalı gerekmiyor.
Mevcut düz metin ipucu `HintCard`'a çevrilecek ve yön etiketleri ilk kartta
kalıcı gösterilecek.

---

## Kabul kontrolü — ortak sistem + D2 + D3

| Kriter | Durum |
|---|---|
| 1. Keşif tablosu dolu, gerçek değerler kullanıldı | ✅ mock rengi/fontu kopyalanmadı; accent zaten aynı çıktı |
| 2. Tek cümle ≤ 9 kelime, düğme yok | ✅ D2 "Bilmediğin kelimeye dokun — anlamı açılır." (6), D3 "Cümle mi takıldı? Basılı tut, tamamı çevrilir." (7) |
| 3. Karartma/overlay yok, altı dokunulabilir | ✅ testle kilitli (`hint_card_test.dart`: düğme dokunuşu alıyor, `ModalBarrier` eklenmiyor) |
| 4. 450/300/250 ms, tek eğri | ✅ `HintCard` sabitleri + `AppAnimations.easeOutCurve` |
| 5. Haptic yalnız ödül anında | ✅ D2 `lightImpact`; D3 mevcut uzun basma haptic'ini ikilemiyor |
| 6. Bayrak yazılıyor, hesap değişince sıfırlanıyor | ✅ `fx_<userId>_` isim alanı + `auth_bloc.onChange` kapsam yazımı |
| 7. Analitik olayları düşüyor | ✅ `hint_shown` / `hint_dismissed{reason}` / `hint_action_done{seconds_after_show}` |
| 8. Tek nefes alan öğe, tek HintCard | ✅ `HintCard.show` öncekini kapatıyor; nokta yalnız ilk sayfada tek kelimede |

**Ek koruma (talimatta yoktu, ölçümde çıktı):** bitiş sahnesi/kutlama açıkken
ipucu hiç gösterilmiyor (`SceneSuppression.isActive`) ve ERTELENMİYOR — sahne
kapanınca "kelimeye dokun" diyecek kelime ekranda olmuyor. Bayrak
işaretlenmediği için ipucu sonraki metinde yeniden deniyor.

**Testin yakaladığı gerçek hata:** ipucu açıkken ekran kapanırsa 5 saniyelik
sayaç sökülmüş `AnimationController`'a `reverse()` çağırıp uygulamayı
düşürüyordu. Katman söküldüğünde kayıt siliniyor.

---

## Gizli geliştirici komutu

Talimat §3 bayrakları sıfırlayan gizli komutu istiyor (profil → sürüm numarasına
5 dokunuş). `FirstExperienceFlags.instance.resetAll()` hazır; profil sayfasındaki
dokunuş sayacı D6 ile birlikte eklenecek.
