# Sürüm 1.0.4+51: iş bazlı planlama toplantıları (10 Ara 2026, gece)

**İsteyen:** Mehmet, 02:03: "Seri, haftalık rapor, quiz tasarımı vs. diğer işler için planlama yapalım. Her iş için ilgili kişilerden ekip kurulsun, her iş için toplantılar yapılsın, kararlar verilsin."
**Kural:** Toplantılar koddan okunanla yapıldı. Ekip kod yazmaz; kararlar editörün iş tanımıdır. Her toplantı iki tur: tur 1 öneri, tur 2 itiraz.
**Kaynaklar:**
- `raporlar/2026-12-09_seri_bildirim_ilerleme.md`
- `2026-12-10_seri_baslangic_degerleri_46.md`
- `2026-12-10_tutunma_olcumleri_45.md`
- `2026-12-10_kullanici_kayip_noktalari.md` (düzeltmesiyle)
- `2026-12-10_deneme_iptal_edenler.md`

## Takvim (Steve, Kent; tüm toplantılar için geçerli)
| Gün | İş |
|---|---|
| 10 Ara | Kuyruk 53 (54/57 veri düzeltmesi, bildirim adresi temizliği): "yap" verildi, önce bunlar. 47.1 quiz ekran görüntüleri. |
| 10–13 Ara | Kod. Sıra: T1 olay kaybı (hazır) → T2 seri → T3 quiz → T4 haftalık rapor → T5 bildirim → T6 kayıp radarı ve döngü → T7 deneme satırları. |
| 14 Ara | Gerçek cihaz denemesi (kuyruk 50), önce/sonra görüntüleri. |
| 15 Ara | Mehmet'e "hazır" + görüntüler, onunla haftalık toplantı. "Yap" gelirse mağazalara gönderim. |

**Kesme kuralı (Nassim):** 13 Ara akşamı bitmeyen iş sürümü bekletmez, bir sonraki sürüme kalır. Önce kalan: T7, sonra T6'nın panel kısmı (sunucu tarafı ayrıca çıkabilir). T1–T4 sürümün çekirdeği, kesilmez.

---

## T1. Olay kaybı (kuyruk 48)
**Ekip:** Kent (geliştirme), Charles (ölçme).
**Durum:**
- Uygulama PR'ı (Flutter #10) hazır, 1.352 test geçti.
- Sunucu düzeltmesi #53 canlıda.

**Kararlar:**
1. Sürümün ilk birleşen işi bu olacak, diğer işler bunun üstüne kurulur.
2. Yeni olaylar aynı diskteki kuyruğu kullanır: `vocab_saved`, `reading_exit` (metin, sayfa, toplam sayfa, süre), `notif_permission`, `streak_seen`, `weekly_report_opened`, `cancel_reason_answered`. Bunlar "kayıpsız" sınıftadır (essential).
3. `reading_active` yüküne `page` ve `totalPages` eklenir (45.1'deki eksik).

---

## T2. Seri görünürlüğü (kuyruk 46.3; önce kuyruk 54: seri sayacı anında güncellenmeli, o olmadan şerit de yanlış gösterir)
**Ekip:** Don (akış), Dieter (arayüz), BJ (davranış), Nassim (itiraz).

**Koddan:**
- Bitiş ekranı seriyi yalnız `streakDays > 1` iken gösteriyor (`chapter_finish_view.dart:295`); haftalık şerit bileşeni `_buildStreakWeek` zaten var.
- Ana sayfada seri 12,5 pt'lik tek satır (`home_header.dart`).
- Serisi riskte olana `_StreakRiskStrip` var.
- Dondurma hakkı okumayla kazanılıyor, tavan 2 (Premium'da 5). Yalnız haftalık özette görünüyor.
- **Başlangıç değeri:** yeni hesapların %20,4'ü 2+ gün seri yaptı.

**Tur 1 kararları:**
1. **Bitiş ekranı, ilk okuma:**
   - `streakDays > 1` şartı kalkar.
   - 1. günde mevcut `_buildStreakWeek` şeridi bugünün kutusu dolu olarak gösterilir, altında "1. gün. Yarın da okursan 2. gün."
   - Yeni bileşen yok, mevcut şerit kullanılır.
2. **Ana sayfa başlığı:** seri satırının yerine 7 noktalı haftalık şerit gelir (Pzt–Paz; okunan gün dolu, bugün halka) ve yanında sayı.
   - Seri 0 ise şerit sönük durur, sayı yazmaz.
   - Dokununca haftalık rapora gider (T4). Böylece rapora ulaşmanın bugünkü tek yolu olan 7. gün uyarısına bağlı kalınmaz.
3. **Kutlama yalnız 3. ve 7. günde:** tam ekran değil, bitiş ekranının üstünde 1,5 sn'lik sayı dönüşü ve kısa bir cümle.
   - 3. gün: "3 gün oldu. Alışkanlık böyle başlar."
   - 7. gün: "Bir hafta. Haftanı görmek ister misin?" → haftalık rapor.
4. **Dondurma hakkı (Mehmet kararı ekibe bıraktı, 10 Ara 02:14; karar: BJ, Don, Nassim):**
   - **Kazanma kuralı değişmez:** okumayla kazanılır, tavan 2 (Premium'da 5). Bedava hak yok.
   - **Görünür olur, ama sakin:** ana sayfa şeridinin sağında küçük 🧊 ve sayı, yalnız hak varsa.
   - **Kullanıldığı gün** bitiş ekranında ya da ilk açılışta tek satır: "Dün okuyamadın, serin korundu. 🧊"
   - **Gerekçe:** dondurma hakkı tembelliği değil, tek kaçırılan günde "artık kaybedecek bir şeyim yok" diye bırakmayı önler. Duolingo da hakkı aynı anda ikiye çıkardı. Okuyarak kazanılınca ödül olur, bahane olmaz.
   - **Nassim'in şerhi, kabul:** art arda en fazla 2 gün korur. 3. gün seri sıfırlanır, ve bu kod zaten öyle mi diye doğrulanacak.
   - **Ölçü:** hak kullananların ertesi hafta okumaya devam etme payı, kullanmadan seri kıranlarla karşılaştırılır (hipotez düzeyi).

**Tur 2, itirazlar:**
- **Nassim:** "3 gün oldu. Alışkanlık böyle başlar." bir vaat. **Kabul:** "3 gün üst üste okudun." oldu. Yalnız gerçek bilgi (ses kuralı 7).
- **Dieter:** başlıkta şerit + sayı + selam küçük telefonda iki satıra taşar. **Kabul:** şerit selamın altındaki satıra iner. 320 pt genişlikte denenecek.
- **BJ:** 7. günde rapora geçiş zorunlu olmasın. **Kabul:** "Haftanı gör" düğmesi ve "Sonra" var.

**Kabul ölçütü:**
- İlk okumada şerit görünür.
- Quiz ya da okumayla seri artar, ana sayfa ve quiz sayfası aynı sayıyı gösterir.
- Cihaz saatini ilerletince 3. ve 7. gün kutlamaları çıkar.

**Ölçü (4 hafta):** 2+ gün seri yapan yeni kullanıcı payı. Taban %20,4.

---

## T3. Quiz sayfası: premium görünüm ve tek seri (kuyruk 47)
**Ekip:** Dieter (arayüz), Steve (ürün), Kent (geliştirme), Nassim.

**Koddan:**
- Giriş ekranı cihazdaki ayrı quiz serisini gösteriyor (`daily_quiz_landing.dart:148`, `daily_quiz_store.dart:134`).
- Üst başlık harf aralıklı küçük yazı + büyük serif başlık, ateş ikonu satırı, "3/5 · yarın …" satırları.
- Sonuç ekranında kare desen var.
- **Başlangıç değeri:** quiz çözenlerin ertesi gün dönüşü %34,0 (quiz çözmeyenlerde %12,7; nedensellik değil).

**Tur 1 kararları:**
1. **Tek seri:** giriş ekranı sunucu serisini (`XPStateService`) gösterir. Cihazdaki quiz serisi gösterimden kalkar; veri ve paylaşım kartı için durabilir.
2. **Dil (Dieter):** ekranın tek kahramanı bugünün sayısı. Üst üste üç başlık katmanı yerine tek başlık.
   - **Çözülmemişken:** büyük "Bugünün 5 sorusu", altında tarih, tek düğme.
   - **Çözülmüşken:** büyük skor (4/5), altında şerit (T2'deki aynı bileşen), "Yarın yeni sorular".
   - Harf aralıklı üst başlık, ateş ikonu satırı ve "·" ile birleştirilmiş bilgi satırları kalkar.
3. **Hareket:** quiz bitince sonuç ekranında seri sayısı yerinde döner (T2 ile aynı animasyon). Konfeti, parıltı, emoji yığını yok.
4. **Renk ve yazı:** uygulamanın mevcut paleti; serif yalnız büyük sayıda. Gölgeler en aza iner; kartlar düz zemin ve ince kenarla.
5. **Paylaşım kartı:** aynı dile uyarlanır, Wordle kopyası görünümü (renkli kare deseni) bırakılır. Kart skor + seri + uygulama adını gösterir.

**Tur 2, itirazlar:**
- **Nassim:** "Premium" ölçüsü kişiye göre değişir; neye göre onaylanacak? **Kabul:** Dieter, 47.1 görüntüleri üzerinde 3 maddelik bir kontrol listesi çıkarır:
  1. ekranda en fazla bir vurgu rengi;
  2. her ekranda tek kahraman öğe;
  3. süs olsun diye konmuş hiçbir öğe yok.

  Mehmet önce/sonra görüntülerine bakarak karar verir.
- **Steve:** kare desen bazı kullanıcıların paylaşım sebebi olabilir. **Kısmen kabul:** desen paylaşım kartından kalkar, sonuç ekranında doğru/yanlış dizisi tek satırlık küçük noktalarla kalır.

**Kabul ölçütü:**
- Giriş, soru, sonuç ve paylaşım ekranlarının açık ve koyu tema önce/sonra görüntüleri.
- Seri sayısı ana sayfayla aynı.

---

## T4. Haftalık rapor ve ilerleme görseli (kuyruk 46.4)
**Ekip:** Sean (büyüme), Dieter (arayüz), Paul (metin), Charles (ölçme).

**Koddan:**
- `WeeklySummaryPage` okuma dakikası, quiz, kelime, aktif gün, dondurma hakkı ve yolculuk satırını gösteriyor.
- 11 Kas'tan beri 1 müşteri açmış.

**Tur 1 kararları:**
1. **Girişler:**
   - ana sayfa şeridine dokunma (T2);
   - pazar 19:00 tek bildirim (T5), o hafta en az 1 aktif günü olana;
   - pazar ve pazartesi ana sayfada "Haftan hazır" kartı;
   - 7. gün kutlaması.
2. **Sayfanın yapısı:** yukarıdan aşağı, bir bakışta.
   - **Bu hafta:** 7 günlük şerit (T2 bileşeni), altında üç büyük sayı: hikâye, dakika, kelime.
   - **Haftadan haftaya:** son 4 haftanın okunan hikâye sayısı küçük çubuklarla. Bu hafta vurgulu. 4 haftadan yeni hesapta yalnız olan haftalar görünür.
   - **Yolculuğun:** durak çizgisi; okunanlar dolu, bulunulan yer işaretli. "Yolculuğunda 3. duraktasın. Sıradaki: {kapak + ad}."
   - **Umut satırı:** gerçek tempodan, yakın ve tutulabilir: "Bu tempoyla ay sonunda {n} hikâyen olur." Ücretsiz kullanıcıda hesap günde en fazla 1 metinle yapılır; n büyükse yazılmaz (ses kuralı 3).
   - **En altta yumuşak kart** (yalnız ücretsiz kullanıcıya): "Premium'la her gün istediğin kadar okuyabilirsin." Düğme "Premium'a bak".
3. **Dondurma satırı (🧊 ×N)** mevcut hâliyle kalır, yeni vurgu yok.

**Tur 2, itirazlar:**
- **Charles:** 4 haftalık çubuk yeni kullanıcıda boş görünür, kötü hissettirir. **Kabul:** hesap 14 günden yeniyse çubuk bölümü gösterilmez, yerine yolculuk çizgisi büyür.
- **Paul:** "Bu tempoyla …" ilk haftada 1 hikâyeyle anlamsız. **Kabul:** umut satırı yalnız haftada 2+ aktif gün varsa çıkar. Yoksa "Haftada 3 gün okursan ay sonunda {n} hikâye." (Mehmet'in "şunu yaparsan bu olur" tercihi).
- **Nassim:** ödeme kartı raporu satışa çevirmesin. **Kabul:** kart tek satır ve en altta; kutlama ekranlarında kart yok.

**Kabul ölçütü:**
- Pazar bildirimi doğru kişiye gider.
- 0, 1 ve 4+ haftalık hesapta sayfa doğru görünür.
- Umut satırı ücretsiz kullanıcıda günde 1 sınırıyla hesaplanır.

**Ölçü:** haftalık raporu açan aktif kullanıcı payı. Taban ~%0.

---

## T5. Bildirimler (kuyruk 46.6–46.7)
**Ekip:** Paul (metin), BJ (davranış), Nate (veri), Kent.

**Koddan:**
- `NotificationDispatchService`: günde 1 bildirim ve tür önceliği zaten var.
- **Taban (29 gün, 24 saat içinde dönüş):** seri %41,6, seri başlatma %21,2, günün quizi %21,2, kelime %13,3, günlük hatırlatma %11,6, geri dönüş %4,8, ilk adım %4,7.

**Kararlar:** önceki kararlar aynen.
- Son metin listesi kullanılır.
- Tek bildirimde iki bilgi, ikinci cümle en fazla 45 karakter.
- `ContinueSeries` yeni tür.
- Aynı tür (seri hariç) en fazla 2 gün art arda.
- Deneme bitiş bildirimine ek yapılmaz.

**Yeni:**
1. **Geri dönüş (%4,8) ve ilk adım (%4,7) en zayıf türler.**
   - Geri dönüş yalnız 3. ve 7. günde gider, sonra "Son hatırlatmamız".
   - İlk adım 1. ve 3. günde gider (7. gün kalkar).
2. **Tutma grubu (45.7):** editörün önerisi kabul. Kişi bazında %20, 4 hafta; sürüm 51 yayına çıktıktan 3 gün sonra başlar (olay kaybı düzeltmesi oturunca). Sunucu işi, ayrıca "yap" ile.

**Tur 2, itiraz:**
- **BJ:** tutma grubundakiler seri bildirimini de kaybederse serileri kırılır. **Kabul:** seri ve deneme bitiş bildirimi tutma grubunun dışında kalır, her zaman gider.

---

## T6. Kayıp radarı ve döngü (kuyruk 51)
**Ekip:** Charles (ölçme), Nate (veri), Don (akış), Steve.

**Koddan, ve önceki öneri düzeltildi:**
- **Onboarding ödeme ekranından sonra:** "Senin Yolculuğun" sayfası açılıyor, "İlk hikâyeni aç" düğmesi oradan okumaya götürüyor (Mehmet'in 20 Kas kararı). Ödeme ekranını kapatanların %81,7'si aynı açılışta okumaya geçiyor, yalnız %9,1'i okumadan çıkıyor.
  → **"Doğrudan ilk metne geçiş" önerisi geri çekildi.** Sorun bu adımda değil.
- **"Kaldığın yer" kartı zaten var** (`ContinueReadingCard`, ana sayfada yolculuk kartının yedeği).
- **Asıl kayıp ilk sayfa:** bırakanların kaydı olanlarının %75'i 1. sayfada kalıyor, ortanca 51 sn okuyor. İlk sayfa konusu Mehmet'in isteğiyle metin kontrolünden sonra.

**Kararlar:**
1. **Radar (sunucu):** gece işi, her hesaba basamak yazar:
   - yeni_okumadı · ilk_metin_yarıda · ilk_metin_bitti · döngüde · alışkanlık · riskte · kayıp.
   - Panelde kohort hunisi ve geçişler.
   - Sunucu tablolarıyla çalışır, olaya bağlı değil.
   - Uygulama sürümünü beklemez, ayrı yayın.
2. **"Neden bıraktın?":** yarıda bırakılan metin bir sonraki açılışta, okuyucunun üstünde tek satır. Bir kez sorulur, kapatılabilir. Seçenekler: Zor geldi / Sıkıldım / Vaktim yoktu / Başka.
3. **Bitişte hatırlatma sorusu:** bildirime "hayır" demiş kullanıcıya ilk bitişte bir kez "Yarın bu saatte hatırlatalım mı?" (`StreakReminderPrompt` bugün kime çıkıyor, 51.0 ile bakılacak). Android'de izin yok oranı %56; en büyük kazanç burada.
4. **"Tek akış bitiş"** (metin → kelime → mini quiz) bu sürümde yok. Tasarım önce, sürüm 52'de.

**Tur 2, itiraz:**
- **Don:** "Neden bıraktın?" okumaya dönen kişiyi durdurur. **Kabul:** soru okuyucunun üstünde, metni kapatmayan tek satır. Bir seçim ya da kapatma ile kaybolur.

---

## T7. Deneme iptal edenler (kuyruk 52)
**Ekip:** Tony (destek), Steve, Paul.

**Kararlar** (Mehmet'in "indirim yok" kuralıyla):
1. "Neden vazgeçtin?" kartı.
2. İptal edenin denemesi sürerken "Denemen {gün}'e kadar açık; o güne kadar bütün hikâyeler senin."
3. Deneme bitince "Denemen bitti. Serin, defterin ve yolculuğun duruyor; her gün bir hikâye ücretsiz devam."
4. Hizmet e-postası (aynı içerik), yalnız doğrulanmış adrese.

**Kesme sırasında ilk kalan iş bu.** Sunucu tarafı (e-posta) sürümü beklemez.

---

## Mehmet'e bildirilecek
Dondurma hakkı kararı ekipte (T2 madde 4).
