# Kuyruk 64: Seri kutlama ekranı, karar sayfası (11 Ara 2026, ekip: Don, Dieter, BJ; itiraz Nassim; takvim Kent)
Girdi: kuyruk T0000, `raporlar/2026-12-11_surum51_cihaz_testi_degisiklikler.md` §2, §7, §8. **Geçerli tasarım: tur 7** (`veri_2026-12-11_k64/alev_kutlama_v3.mp4`, kare `kare3.jpg`, prototip `alev3.html`). Alev çizimi ve hareketi tur 5'teki gibi; ekran tur 7'deki gibi. Damga (v1) ve halkalı v2 geride kaldı. (kaynak `mock.html`; tasarım taslağı, uygulama ekranı değil).
Mehmet'in sözü: "Kutlama ekranları pek kutlama ekranlarına benzemiyor." Değişmeyenler: her artışta günde bir kez, PR #17 metinleri, Premium kartı yok, özgün, "Devam et" ilk karede basılabilir.

## SON HÂL (Mehmet 11 Ara 20:36: "A iyi. Bu sayfa oldu, yapalım. Sol üste belki çıkış için çarpı işareti.") — EDİTÖR BUNU UYGULAR
Görüntü `veri_2026-12-11_k64/kutlama_son.png`, prototip `alev_son.html` (hareket için `render(t)`), hareket videosu `alev_koz_karsilastirma.mp4` sol taraf.
1. **Zemin:** rozet kutlamasıyla aynı: kâğıt #FFFBF4 + `streakEmber` tonlu 5 eş merkezli halka, merkez alevde. Dönüm günü tonları 0,06/0,14/0,23/0,34/0,46 (rozet ekranıyla aynı), sıradan gün 0,04–0,20. `_CelebrationPalette` ortak kullanılır, kopyalanmaz.
2. **Sol üstte çarpı:** kapatır (Devam et ile aynı iş). 44×44 pt dokunma alanı, mürekkep rengi #231F1A, rozet ekranındaki kapatma düğmesiyle aynı stil; güvenli alanın içinde.
3. **Canlı alev (küçük):** konum: halkaların merkezi ve alev ~16 pt aşağıda (Mehmet 20:59: "alev çok hafif aşağıda olsun"); prototipte 390×844 ekranda alev tabanı y=336, halka merkezi y=286. kodla çizilir (`CustomPainter`, üç katman, tur 5'teki çizim ve titreme). Boy ~105 pt (prototipte tur 5 alevinin %46'sı); dönüm gününde ~%13 büyük + yukarı süzülen kıvılcımlar. Arkada nefes alan yumuşak ışık. Tutuşma 100–650 ms (`easeOutBack`) + titreşim (dönüm `mediumImpact`, sıradan `lightImpact`); sonra ekran açık kaldıkça yanar. Hareketi azalt: durgun alev, 150 ms solma.
4. **Başlık:** Lora 34 pt yarı kalın, #231F1A, ortalı; 600 ms'de belirir. "Serin başladı." / "Serin {n} gün oldu." / "Serin bir hafta oldu." (PR #17 metinleri).
5. **7 günlük şerit:** bugünün halkası 950 ms'de dolar (`selectionClick`); 7. günde halkalar 60 ms arayla sırayla.
6. **"Devam et":** çerçeveli kapsül (`OutlinedButton`, rozet ekranındaki gibi), ilk karede görünür ve basılabilir.
7. **Dönüm günü:** 1, 3, 7, 14, 30, her 30'un katı, 50, 100, 365: koyu halkalar + mevcut `_CalmConfetti` (bir kez) + büyük alev ve kıvılcım.
8. **Yok:** damga, tarih, "DAILY ENGLISH", alt satır ("Yarın da okursan"), alevin altındaki sayı, döngüde alevden başka hareket.
9. **Akış:** bitiş düğmesinden (okuma) / sonuçtan çıkışta (quiz) sonra, günde bir kez; ardından rozetler, 1. günde en çok 1 rozet penceresi; `streakRepaired` ise 1. gün kutlaması yok.
10. **Olay:** `streak_celebration_shown {day, day_type, reduced_motion}`, `streak_celebration_closed {ms_on_screen, via: continue|close, skipped_animation}`.
11. **Test:** gün tipi hesabı, hareketi azalt, SE 3 + 1,3× yazıda ve büyük ekranda 1., 4., 7. gün görüntüsü Mehmet'e; alev `RepaintBoundary` içinde, ekran kapanınca denetleyici durur.

## Fikir: "okuma damgası"
Kütüphane kartına vurulan tarih damgası. Her okunan gün bir damga; seri, damgaların arka arkaya dizilmesi. Ateş ve sayı damganın içinde (profil kartındaki ateşle aynı dil). Maskot, konfeti, yanıp sönen alev yok; Duolingo'nun alev karakteri ya da EWA'nın kartları değil.

## Ekran (Dieter)
**İki tip gün, aynı iskelet:**
| | Dönüm günü (1, 3, 7, 14, 30, sonra her 30 ve 50, 100, 365) | Sıradan gün |
|---|---|---|
| Üst alan (ekranın ~%55'i) | Dolu turuncu alan: ortası `primary` #FF9500, kenarlar `streakEmber` #E8590C | Açık şeftali alan (#FFE9CF → #FBD3A6) |
| Damga | Beyaz mürekkep, iç dolgu %14 beyaz, dışta noktalı ikinci halka | Turuncu mürekkep (#E8590C), krem dolgu |
| Halka yazısı (üst) | "İLK GÜN", "3 GÜN", "1 HAFTA", "2 HAFTA", "1 AY"… | Tarih: "11 ARALIK" |
| Halka yazısı (alt) | ★ DAILY ENGLISH ★ | aynı |
| Damga içi | Ateş (iki katman) + sayı 36 pt, 800 | aynı |
| Devam et | Koyu (#1D1D1F) dolgu, beyaz yazı | Turuncu dolgu |
- Damga 236 pt çap, −6° eğik (elle vurulmuş his), üst alanın ortasında.
- Alt krem bölüm: başlık 27 pt kalın, alt satır 16 pt `textSecondaryStrong` (kontrast ≥4,5:1; İ3 dersi), 7 günlük şerit, "Devam et" altta sabit (`FitOrScroll`).
- Bugünün halkası koyu turuncu + çift çerçeve; önceki dolu günler `primary`.
- Büyük harf: halka yazısı Türkçe yerelle büyütülür ("İLK", "ARALIK"); `toUpperCase()` dil ayarsız kullanılırsa "ILK" çıkar.
- Küçük ekran (SE 3, 1,3× yazı): damga 180 pt'ye iner, üst alan %45; şerit tek satır kalır, gün adları 11 pt. "Devam et" her durumda ilk karede görünür.
- Beyaz sayı turuncu üstünde ~3,6:1: 36 pt kalın büyük yazı için WCAG eşiği 3:1, geçer.

**Hareket (toplam ≤ 1,1 sn; ekrana dokunmak animasyonu atlar, son kareye geçer):**
| Zaman | Ne | Süre, eğri |
|---|---|---|
| 0 ms | Üst alan ve alt bölüm açılır; "Devam et" görünür ve basılabilir | 200 ms solma |
| 120 ms | Damga iner: ölçek 1,6→1,0, saydamlık 0→1, açı −14°→−6° | 380 ms, `easeInCubic` (vuruş) |
| 500 ms | Değme anı: dönüm gününde `mediumImpact`, sıradan günde `lightImpact`; damga 1,0→1,04→1,0 | 160 ms |
| 560 ms | Sayı n−1'den n'ye yukarı kayar (1. günde 0→1) | 240 ms, `easeOutCubic` |
| 700 ms | Şeritte bugünün halkası damgalanır (0→1 ölçek) | 200 ms, `selectionClick` |
| 7. gün | 700 ms'den itibaren 7 halka sırayla dolar (her biri 60 ms arayla), sonda `mediumImpact` | ~620 ms |
- "Hareketi azalt" açıksa: yalnız 150 ms solma, son kare, tek `lightImpact` (titreşim ayarı kapalıysa hiç).
- Döngüde süren hiçbir şey yok; ekran 1,1 sn'den sonra durgun.

## Tur 3 (Mehmet 11 Ara 19:35: "Bu uygulama dili ile uyumlu mu?") — **GERİ ALINDI (tur 4)**
Ölçüt: uygulamadaki mevcut kutlama ekranı (`core/widgets/badge_celebration.dart`, rozet kutlaması). İlk taslak bu dilden üç yerde ayrılıyordu:
| | Uygulamanın kutlama dili | İlk taslak | v2 |
|---|---|---|---|
| Zemin | Kâğıt #FFFBF4, rozetin renginden içten dışa koyulaşan eş merkezli halkalar (5 ton: 0,06–0,46) | Doygun turuncu düz alan | Kâğıt + `streakEmber` tonlu halkalar. Dönüm günü mevcut tonlar (0,06–0,46), sıradan gün yarı tonlar (0,04–0,20) |
| Başlık | Ortalı, Lora 34 pt yarı kalın, mürekkep #231F1A; alt satır 15,5 pt #4A443C | Sola yaslı, sans 27 pt | Ortalı Lora 34 pt; alt satır aynı |
| Düğme | Çerçeveli, kapsül, mürekkep rengi (`OutlinedButton`) | Koyu/turuncu dolu | Çerçeveli kapsül, "Devam et" |
| Konfeti | Sakin konfeti (`_CalmConfetti`), rozet renginden | Yok | Yalnız dönüm günlerinde, mevcut `_CalmConfetti` |
| Titreşim | `mediumImpact` | aynı | aynı (sıradan günde `lightImpact`) |
- Damga, ateş, halka yazısı, hareket tablosu ve şerit aynı kalır; damganın içi kâğıt rengi, mürekkep `streakEmber`.
- "BUGÜN OKUDUN" üst satırı denendi, çıkarıldı: seri quizle de artıyor, okumadığı gün yanlış olur.
- Metinler PR #17'deki gibi (uygulamanın sesi kuralından geçmişti); damgadaki "DAILY ENGLISH" uygulamanın adı, çeviri değil.
- Sonuç: yeni bir renk dünyası açılmıyor; rozet kutlamasıyla aynı aileden, rengi seriye ait.
- Editöre: `_CelebrationPalette` ortak kullanılsın (kopyalanmasın); sıradan gün için ton listesi parametre.

## Tur 7 (Mehmet 11 Ara 20:25): "Rozet kazanım tarzında yaptığına geri dönelim. İçinde 11 Aralık yazan iki kırmızı halkayı kaldır. 'Yarın da okursan 5. gün' yazısını da kaldır. Alevin hemen altındaki 4 rakamını da kaldır." — **GEÇERLİ**
**Ekran (yukarıdan aşağı):**
1. Zemin rozet kutlamasının dili: kâğıt #FFFBF4, `streakEmber`'dan içten dışa koyulaşan 5 eş merkezli halka (merkez alevde). Dönüm günü tonları 0,06/0,14/0,23/0,34/0,46 (rozet ekranıyla aynı), sıradan gün 0,04–0,20. Halkalar açılışta 450 ms'de belirir.
2. Canlı alev (tur 5 çizimi, tur 5'in %72'si; dönüm gününde %12 büyük + kıvılcım). Damga, halka yazısı, tarih, "DAILY ENGLISH" yok.
3. Başlık: Lora 34 pt, #231F1A, ortalı. "Serin başladı." / "Serin {n} gün oldu." / "Serin bir hafta oldu." (PR #17). 600 ms'de yumuşak belirir.
4. 7 günlük şerit (tur 1'deki gibi; bugünün halkası 950 ms'de dolar, 7. günde halkalar sırayla).
5. "Devam et": çerçeveli kapsül, mürekkep rengi (rozet ekranındaki `OutlinedButton`). İlk karede görünür ve basılabilir.
- Alt satır ("Yarın da okursan…") ve alevin altındaki sayı yok.
- Dönüm günü: koyu halkalar + mevcut `_CalmConfetti` (2,4 sn, bir kez) + büyük alev ve kıvılcım.
- Editöre: `_CelebrationPalette` ortak kullanılsın (rozet ekranından kopyalanmasın); halka tonları parametre.

## Tur 6 (Mehmet 11 Ara 19:52): "Çok büyük oldu. Hafta günleri, 'Serin 4 gün oldu' yazısı olmasın. 'Yarın da okursan' yazısı da olmasın. Söylemeyelim, hissettirsin; bağ kursun, anlasın, çıkarım yapsın." — tur 7 ile değişti
- Ekranda yalnız: alev (tur 5'in %62'si; dönüm gününde %12 büyük ve kıvılcımlı), altında sayı (52 pt) ve küçük "günlük seri", altta "Devam et". Başlık, alt satır ve haftalık şerit yok.
- Bu, T0000'daki "metinler PR #17'de" kararını değiştirir: kutlamada metin yok. PR #17'deki başlıklar kullanılmaz (dondurma ve "gelirsen" sorunları da kendiliğinden kalkar).
- "günlük seri" etiketi kaldı: profil kartında da aynı ifade var ("5 günlük seri"), sayıyı oraya bağlıyor; 1. günde tek başına "1" ne olduğu belirsiz kalırdı. Mehmet istemezse çıkar, tek satırlık iş.
- Hareket tur 5'teki gibi; şerit adımı düştü. Sayı n−1'den n'ye kayıyor, kullanıcının "arttı" çıkarımını yapacağı tek ipucu bu.
- Dönüm günü farkı yalnız görsel (büyük alev, kıvılcım); metinle söylenmez.

## Tur 5 (Mehmet 11 Ara 19:44): "Biraz sadeleştirsek… 11 Aralık yazısı, madalyon gibi gerek yok. Asıl olay alevin canlı, hareketli olması." — **GEÇERLİ TASARIM**
**Ekran:** sıcak krem zemin (üstte #FFF1DF → #FBF4EA), ortada büyük alev, altında sayı (56 pt, 800) ve "günlük seri", başlık 27 pt, alt satır, 7 günlük şerit, turuncu "Devam et". Damga, halka yazısı, tarih, marka yazısı yok.
**Alev (kodla çizilir, dosya yok):** `CustomPainter`, üç katman (dış `streakEmber`→#FF7A1A, orta #FF8A00→#FFA726, çekirdek #FFC24D→#FFE08A), her biri dört Bézier eğrisi. Uç, yanlar ve boy üç sinüsün toplamıyla (farklı hız ve faz) hafifçe oynar: uç sağa sola ±%16, boy ±%5, genişlik ±%6. Arkada nefes alan yumuşak ışık (3,2 rad/sn).
**Hareket:**
| Zaman | Ne |
|---|---|
| 0–100 ms | Ekran açılır, "Devam et" görünür ve basılabilir |
| 100–650 ms | Alev küçük bir korla tutuşur: ölçek 0→1, `easeOutBack` (hafif taşma); tutuşmada `mediumImpact` (dönüm günü) / `lightImpact` |
| 200–800 ms | Titreme genliği 0'dan tam değere çıkar (tutuşur, sonra yanar) |
| 550–850 ms | Sayı n−1'den n'ye yukarı kayar |
| 850 ms | Şeritte bugünün halkası dolar (`selectionClick`); 7. günde yedi halka 60 ms arayla |
| sonra | Alev ekran açık kaldıkça yanmaya devam eder (döngü); başka hiçbir şey hareket etmez |
**Dönüm günü (1, 3, 7, 14, 30…):** alev %12 büyük, ışık biraz güçlü, alevden yukarı süzülen birkaç kıvılcım. Başka fark yok.
**Hareketi azalt açıksa:** alev durgun, tutuşma yerine 150 ms solma; titreşim tek `lightImpact`.
**Performans:** tek `AnimationController` (`repeat`), `RepaintBoundary` içinde; yalnız alev katmanı yeniden çizilir. Ekran kapanınca durur.
**Elenen (tur 5):** Lottie/Rive dosyası (özgün animasyon çizdirmek gerekir, 13 Ara'ya yetişmez; kodla çizilen alev özgün ve hafif); damga ve tarih (Mehmet: gerek yok).
**Kent:** damgadan daha az iş (halka yazısı yok). Yarım gün; 12 Ara sabahı "yap" gelirse 51'e sığar.
**Nassim:** Döngüde yanan alev Dieter'in "her hareketin işi olsun" ilkesine aykırı mı? Hayır: işi "seri canlı, yanıyor" demek, ekranın tek mesajı bu. Şart: alev dışında hiçbir şey döngüde hareket etmez.

## Tur 4 (Mehmet 11 Ara 19:43): "Önceki daha iyiydi. Bu yenisinde streak alevinden başka dikkat çeken çok şey var. Odak biraz kayıyor."
- **Karar: ilk taslak (v1) geçerli.** "Ekran (Dieter)" bölümü ve hareket tablosu olduğu gibi uygulanır; tur 3'teki halkalar, konfeti, Lora başlık ve çerçeveli düğme uygulanmaz.
- Ders (Dieter, 1 veri noktası, hipotez): kutlamada göz tek öğeye gitmeli; rozet ekranının halka ve konfeti dili, ortada tek bir rozet resmi varken işler, damga + sayı + şerit varken dikkati dağıtır. Uyum, ekranları birbirine benzetmek değil; renk (turuncu/ateş) ve hareket (iniş + titreşim) ortak kalsın yeter.
- Editöre: `_CelebrationPalette` notu düştü.

## Akış (Don)
- Yer: okuma bitiş görünümünde kullanıcı bitiş düğmesine bastıktan sonra; quizde sonuç ekranından çıkarken. Bitiş görünümünün ortasında açılmaz (okuduğunu görme anını bölmez).
- Sıra: önce seri kutlaması, sonra rozet pencereleri. 1. günde (ilk okuma) rozetlerden en çok biri pencere olarak gösterilir, kalanlar profile sessiz düşer: ilk bitişte bitiş + kutlama + 2–3 rozet = 4–5 tam ekran, yığılma bu.
- Dönüm ve sıradan gün ayrımı yukarıdaki tabloda; ölçüt İ5 (ertesi gün dönüş, ekranda kalma süresi) 52'de bağlanır.
- İ6 (telafi çakışması) geçerli: `streakRepaired` gelirse 1. gün kutlaması gösterilmez.

## His (BJ)
- Gören ne hisseder: "Bugünün damgasını vurdum." Ödül sayı değil, damganın inişi ve şeritte bugünün dolması; sahiplik ve biriktirme.
- Ne yapar: 1 sn içinde "Devam et". Sıradan günde ekran kısa ve hafif (açık alan, hafif titreşim); dönüm gününde dolu renk ve halkada "1 HAFTA": fark gözle anlaşılır, 8. günden sonra her gün aynı tören yok.
- Damganın altındaki "DAILY ENGLISH" yazısı ekran görüntüsü paylaşılırsa markayı taşır; paylaş düğmesi eklenmedi (tek ana eylem).

## İtirazlar (Nassim, tur 2) ve sonuçları
1. **Sıradan gün yine "bilgi sayfası" gibi kalırsa Mehmet'in şikâyeti sürer.** Kabul: sıradan gün krem değil, şeftali renk alanı; damganın inişi ve titreşim her gün var. Tören farkı renk ve halka yazısında, hareket her gün aynı.
2. **Her gün tam ekran 2. haftada sıkar.** Kabul edilmedi (Mehmet'in kararı: her gün); 1,1 sn sınırı, dokununca atlama ve İ5 ölçümü bağlandı. Ölçü kötüleşirse tam ekran dönüm günlerine iner.
3. **"Damga" resmî, bürokratik bir his verebilir.** Kısmen kabul: köşeli resmî mühür yerine yuvarlak, eğik, içi ateşli; renk sıcak. Mehmet görünce karar verir.
4. **Halka yazısının çizimi zaman alır, 51'i kaçırır.** Kabul: Kent'in yedeği aşağıda.
5. **Dondurma günü:** seri +1 olduğu gün kutlama açılır; şeritte dünkü gün `protected` (🧊) çizilir, metin PR #17'deki gibi doğru kalır. Halka yazısı tarih.

## Takvim (Kent)
- İş: yeni bir widget (damga `CustomPainter`: iki halka, halka üstünde harf harf yazı, ateş yolu), mevcut `StreakMilestonePage` yerine; animasyon `AppMotion` ve `AppHaptics` ile; gün tipi hesabı; 3 test (gün tipi, yerel büyük harf, hareketi azalt) + altın görüntü testi 3 karede.
- Tahmin: editörde yarım gün + cihaz denemesi. 12 Ara sabahı "yap" gelirse **13 Ara kesimine sığar, 51'e girer.**
- Yedek: halka üstünde yazı yetişmezse damganın üstünde düz yazı ("İLK GÜN" / "11 ARALIK"); geri kalanı aynı. Bu yedek de 51.

## Turlarda elenenler
- Konfeti, maskot, döngüde yanan alev (özgünlük ve Dieter'in "her hareketin işi olsun" ilkesi).
- Sayının büyük sayaç olarak tek başına durması (bugünkü hâl; Mehmet'in şikâyeti).
- Her gün dolu turuncu alan (dönüm günleri değersizleşir).
- Kutlamada paylaş düğmesi (ikinci eylem; ileride ölçülerek).
- Kutlamayı bitiş görünümünün içine gömmek (okuma anını böler).

## Editöre iş tanımı (kod Mehmet'in "yap"ıyla)
1. `StreakMilestonePage`'in yerine `StreakStampPage`: yukarıdaki iki gün tipi, ölçüler, renkler (`AppColors.primary`, `streakEmber`, yeni şeftali tonları tema dosyasına), `FitOrScroll`.
2. Damga: `CustomPainter`; dış halka 4 pt, iç halka 2 pt, dönüm gününde noktalı üçüncü halka; halka yazısı üstte gün tipi metni, altta "★ DAILY ENGLISH ★"; Türkçe yerelle büyük harf.
3. Hareket ve titreşim tablodaki gibi; ekrana dokunma animasyonu bitirir; "hareketi azalt" ve uygulamanın titreşim ayarı.
4. Akış: bitiş düğmesinden sonra açılır; sonra rozetler; 1. günde en çok 1 rozet penceresi; `streakRepaired` ise 1. gün kutlaması yok.
5. Dönüm günleri: 1, 3, 7, 14, 30, her 30'un katı, 50, 100, 365. Halka metinleri: İLK GÜN, 3 GÜN, 1 HAFTA, 2 HAFTA, 1 AY, {n/30} AY, 50 GÜN, 100 GÜN, 1 YIL.
6. Olay: `streak_celebration_shown {day, day_type, reduced_motion}` ve `streak_celebration_closed {ms_on_screen, skipped_animation}` (İ5 ölçümü; 51'e girerse 52'yi beklemez).
7. Test: gün tipi hesabı, yerel büyük harf ("İLK"), hareketi azalt; SE 3 + 1,3× ve büyük ekranda 1., 4., 7. gün görüntüsü Mehmet'e.

## Tur 8 (Mehmet 11 Ara 20:28): "Alev fazla büyük. Bizim yanma efektli bir alevimiz vardı, başka bir tür bir şeydi. Onu mu kullansak?"
- Koddan bakıldı (`core/widgets/brand_motif.dart`): uygulamadaki "yanan" motif **köz** (`BrandMotifKind.ember`): nefes alan turuncu çekirdek + ışıltı (2,4 sn, `AppMotion.breath`). Ana sayfa seri sayacında kullanılıyordu; sürüm 51'de editör "küçükte turuncu nokta gibi görünüyor" diye ateş simgesine geçti.
- Aynı dosyanın notuna göre daha önce **hazır (stok) Lottie alev** de vardı; "çizgi film tarzı, uygulamanın kitapsı diliyle çelişiyor" diye köze çevrilmiş. Dosyası artık `assets/animations/` içinde yok (yalnız `confetti.json`). Mehmet'in hatırladığı bu olabilir; git geçmişinden geri getirilebilir mi ve lisansı ne: **editöre soru.**
- Karşılaştırma: `veri_2026-12-11_k64/alev_koz_karsilastirma.mp4` (A: alev, tur 7'nin ~%64'ü; B: köz, süzülen közlerle). Dieter: köz büyükte de "ateş" değil "turuncu yuvarlak" okunuyor; seri ateşle anlatılıyor (profil kartında ateş simgesi). Öneri A.
