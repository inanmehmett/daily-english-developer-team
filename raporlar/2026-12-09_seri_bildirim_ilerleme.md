# Seri, günün quizi, bildirim duygusu ve ilerleme hissi (9 Ara 2026, gece)

**İsteyen:** Mehmet, 9 Ara 02:34. Ödeme ekranı kalıyor, boğmadan daha sık da gösterilebilir. Seri ve günün quizi odak. Bildirim metinleri hâlâ beğenilmiyor: doğal Türkçe, duygu, insanların günde yüzlerce bildirim aldığı gerçeği. İlerleme hissi zayıf: haftalık rapor, umut, yolculuğu hissettirmek. Ustalar ve Meta nasıl yapıyor? Okuma yolculuğunun etkisi var mı?
**Masada:** Steve İşler (ürün), Don Normal (akış), Dieter Koç (arayüz), Paul Ulus (metin), BJ Sis (davranış), Nate Gümüş (veri), Charles Kızılağaç (ölçme), Nassim Talip (şüpheci), Sean Büyüt (büyüme).

## 1. Sonuç önce

1. **Seri bugün neredeyse kimsede yok.** Anlık seri dağılımı: 684 hesabın 648'i 0 günde, 32'si 1–3, yalnız 4'ü 4 gün ve üstünde. Seri bildirimi en iyi bildirimimiz (dokunma %12,6, 24 saatte dönüş %37,9), ama seriye ulaşan çok az.
2. **Seri doğduğu an görünmüyor.** Bitiş ekranı seriyi yalnız `streakDays > 1` iken gösteriyor (`chapter_finish_view.dart:295`). İlk okumanın "1. gün"ü hiç kutlanmıyor. Ana sayfada seri 12,5 punto küçük bir satır.
3. **Haftalık özet ekranı var ama ulaşan yok.** `WeeklySummaryPage` okuma dakikası, quiz, kelime, aktif gün, dondurma hakkı ve yolculuk satırı gösteriyor. Tek giriş 7. gün serisindeki bir bildirim balonu (`main.dart:1124`). 7 güne çıkan kişi sayısı 4 olduğu için ekranı neredeyse kimse görmedi.
4. **Bildirimlerin çoğu duyuru, his taşımıyor.** "Bugünkü hikâye geldi", "Selam / Müsait olunca uğra", "Merhaba / … hazır". His taşıyan tek tür seri bildirimi ("4 gündür okuyorsun"), en iyi sonucu da o veriyor. Veri, kendi kuralımızın 7. maddesini doğruluyor: his, kullanıcıya özgü doğru bir bilgiden doğar. Sorun, başlıkların çoğunun bu bilgiyi taşımaması.
5. **Okuma yolculuğunun dönüşe etkisi görünmüyor.** Ölçüm 3. bölümde. Yolculuğa para ve emek koymadan önce ilerlemeyi görünür yapmak öncelikli.
6. **Asıl kaldıraç değişmedi: ilk gün bir metin bitirmek.** İlk 24 saatte metin bitirenin 1–7. gün dönüşü %50–55, bitirmeyeninki %26–27. Bu iki katlık fark, iki dönemde de aynı.

## 2. Ustalar ne yapıyor (kaynaklı)

### Meta: az ve ilgili bildirim
- Facebook'un yıllarca süren "daha az bildirim" deneyi: önce kullanım düştü, bir yıl sonra kullanım geri geldi ve memnuniyet arttı. Çok ya da ilgisiz bildirim kısa vadede ziyareti artırır, sonra spam algısı yaratır. [Analytics at Meta, 2022](https://medium.com/@AnalyticsAtMeta/notifications-why-less-is-more-how-facebook-has-been-increasing-both-user-satisfaction-and-app-9463f7325e7d)
- Instagram nedensellik modeliyle bildirimi yalnız gerçekten fark yaratacağı kişiye gönderiyor. Zaten kendiliğinden gelecek olana göndermiyor. [Meta Engineering, 2022](https://engineering.fb.com/2022/10/31/ml-applications/instagram-notification-management-machine-learning/)
- 2025'te Instagram aynı türün tekrarını cezalandıran bir sıralamaya geçti: hacim düştü, etkileşim arttı. [Meta Engineering, 2025](https://engineering.fb.com/2025/09/02/ml-applications/a-new-ranking-framework-for-better-notification-quality-on-instagram/)
- **Felsefe:** bildirim bir kaynak değil, kullanıcının dikkatinden alınan bir borçtur. Hedef açılma oranı değil, uzun vadede tutunmadır. Bize uyarlaması: gün başına en fazla bir bildirim; dönüş getirmeyen türler kısılır; her tür için bir tutma grubu (kuyruk 45.7).

### Duolingo: seri ve hatırlatma
- 7 günlük seriye ulaşan, ertesi gün devam etmede 2,4 kat önde. [Duolingo blog](https://blog.duolingo.com/improving-the-streak)
- Seri dondurma hakkı aynı anda iki taneye çıkarıldı. Bir gün boşluk, seriyi ve kişiyi kaybetmek demek değil. [Duolingo blog](https://blog.duolingo.com/how-duolingo-streak-builds-habit)
- Yalnız kilometre taşlarında (7, 30, 100…) oynayan tek bir kutlama animasyonu, ilk haftadaki tutunmayı %1,7 artırdı. [Deconstructor of Fun](https://duolingo.deconstructoroffun.com/mechanics/streaks)
- Hatırlatma metinleri sabit değil, aynı kalıp yıprandığı için bir sistem her gün seçiyor. Yeni bildirim önce küçük bir grupta denenir. [Duolingo blog](https://blog.duolingo.com/hi-its-duo-the-ai-behind-the-meme/)

### Bilim: ilerleme hissi
- **Bağışlanmış ilerleme (Nunes ve Drèze 2006):** 8 boş kutulu kart verilen müşterinin %19'u ödülü aldı; 10 kutulu, 2'si önceden damgalı kart verilenin %34'ü aldı. İş aynı, yalnız "başlamışsın" hissi farklı. [Silicon Canals özeti](https://siliconcanals.com/t-car-wash-loyalty-cards-endowed-progress/), [makale](https://msbfile03.usc.edu/digitalmeasures/jnunes/intellcont/Endowed%20Progress%20Effect-1.pdf)
- **Hedef eğimi (Kivetz ve ark. 2006):** insan hedefe yaklaştıkça hızlanır. [Columbia Business School](https://business.columbia.edu/insights/chazen-global-insights/goal-gradient-hypothesis-resurrected-purchase-acceleration)
- Uygulamalarda karşılığı: Apple halkaları, haftalık rapor e-postaları (Habitify, iFIT), Duolingo Year in Review. Ortak nokta, "bu hafta ne yaptın" sayılarla ve bir şeritle gösteriliyor.

## 3. Okuma yolculuğunun etkisi (ölçüm)

**Kaynak:** yönetim paneli olayları (`journey_assigned`, `journey_stop_unlocked`, `reading_started`, `reading_completed`, `app_open`), 11 Kas – 9 Ara. Yolculuk 20 Kasım'da açıldı.
**Dönüş tanımı:** ilk olaydan 24 saat sonra, 1–7. gün aralığında herhangi bir olay. Bu, panelin kohort tanımından farklı.

| Grup | Kişi | 1. gün dönüş | 1–7. gün dönüş |
|---|---|---|---|
| Yolculuk öncesi (11–20 Kas) | 206 | %18,9 | %39,8 |
| Yolculuk sonrası (20 Kas – 1 Ara) | 152 | %17,8 | %36,2 |
| Sonrası, ilk gün bitirip durak açan | 35 | %22,9 | %45,7 |
| Sonrası, ilk gün bitirip durak açmayan | 28 | %32,1 | %57,1 |
| Öncesi, ilk gün bitiren | 95 | %30,5 | %54,7 |
| Öncesi, ilk gün bitirmeyen | 111 | %9,0 | %27,0 |

**Okuma:**
- Yolculuk açıldıktan sonra dönüş artmadı, durak açanlar da daha iyi dönmedi. Gruplar küçük, kişiler rastgele dağılmadı; bu bir **hipotez** (2 veri noktası), "yolculuk zarar veriyor" denemez.
- Olası karıştırıcı: yolculuğun ilk durakları (ör. 1037 Eyfel) Google sesindeydi ve kesilen klipler vardı (kuyruk 43).
- "Yolculuk atanan %48,6, atanmayan %31,5 dönüyor" karşılaştırması **geçersiz**: 53 kişiye yolculuk ilk gelişinden 7 gün sonra atanmış, yani zaten geri gelenlere. Kullanılmadı.
- Panel kohortları (D7): 2 Kas %3,0 · 9 Kas %9,4 · 16 Kas %9,3 · 23 Kas %4,3 · 30 Kas %10,6 (47 kişi uygun). Haftalar arası oynaklık yüksek, yolculuktan sonra yön yok. Eğitim kategorisinin ortancası D7 %8,6.

**Karar:** yolculuğa yeni durak, harita ya da içerik eklenmiyor. Yolculuk ilerleme hissinin taşıyıcısı olarak kullanılıyor (4.3). Bitirme sorunu (kuyruk 45.1) çözülmeden yolculuk tek başına sınanamaz.

## 4. Ekibin önerisi (tur 1)

Tek paket hâlinde yayına çıkar, 4 hafta kararlı ölçülerle izlenir (9 Ara ilkesi; adım adım deneme yok).

### 4.1 Seriyi doğduğu anda göster (Don, Dieter, BJ)
- **Bitiş ekranı, ilk okuma:** "1. gün" ve 7 günlük şerit, bugünkü kutu dolu. Şu an bu ekranda hiçbir şey çıkmıyor. Bağışlanmış ilerleme: boş kart değil, ilk damgası basılmış kart.
- **Ana sayfa:** küçük satır yerine, başlığın altında 7 günlük şerit (Pzt–Paz noktaları) ve seri sayısı. Bugün okunmadıysa bugünün noktası halkayla belirgin. Suçlama yok, yalnız boş halka.
- **Kilometre taşları 3 ve 7. gün:** kısa bir kutlama ekranı (Duolingo +%1,7). 7. günde haftalık özete geçiş zaten var.
- **Dondurma hakkı görünür olsun:** "Bir gün ara verirsen serin korunur 🧊". Kayıp korkusu azalınca seri bırakma da azalır.

### 4.2 Günün quizi seriyi taşıyan hafif gün (Steve, BJ)
- Kısa quiz, metin okumaya vakti olmayan günde seriyi korur. Duolingo da seri için tek ders ister; eşik düşük tutulur.
- **Koddan doğrulanacak:** quiz bugün seriyi ilerletiyor mu (kuyruk 46.1). İlerletmiyorsa öneri bu.
- Seri bildirimi akşam, quiz çözülmemiş ve okuma yapılmamışsa: "Bugün 3 soru yeter" yönünde.

### 4.3 Haftalık rapor: her pazar, herkese (Sean, Dieter, Paul)
- Mevcut `WeeklySummaryPage` kullanılır, yeni ekran yok. Girişler: (1) pazar akşamı tek bildirim, yalnız o hafta en az 1 aktif günü olana; (2) ana sayfada pazar ve pazartesi bir kart "Haftan hazır".
- **Umut satırı:** gerçek tempodan çıkan yakın bir sayı. Örnek: "Bu hafta 3 hikâye okudun. Bu tempoyla ay sonunda 12 hikâyen olur." Büyük sayı yok (ses kuralı 3).
- **Yolculuk satırı:** "Yolculuğunda 3. duraktasın, sıradaki: …". Yolculuğun işi burası.
- **Ödeme ekranı:** raporun altında yumuşak kart, "Premium'la bu hafta her gün okuyabilirsin". Tam ekran değil.

### 4.4 Ödeme ekranı: boğmadan biraz daha sık (Steve, Sean; şerh Nassim)
- **Bugünkü kurallar** (`paywall_constants.dart`):
  - yumuşak gösterim günde 5, orta 1, güçlü 3 günde bir;
  - tam ekran günde 1;
  - ilk 24 saatte yumuşak 2, orta 0, güçlü 7 günde bir.
- **Veri:** sınır ekranları az görülüyor. Tetiklerin başında onboarding geliyor (648 açılışın 313'ünde, ilk metinden önce).
- **Öneri:** tam ekran sınırı aynı kalsın (günde 1). İki yeni yumuşak nokta eklensin: başarı anı (seri 3. ve 7. gün kutlaması, haftalık rapor) ve 3. metin bitişi. İlk 24 saatte "orta 0" kuralı **1**'e çıksın, ama yalnız ilk metin bitirildikten sonra.
- **Gerekçe:** BJ, insan en çok hedefe yaklaştığında ve iyi hissettiğinde ödemeye açık der (hedef eğimi). Sınır anı ise eksik hissettirir.

### 4.5 Bildirimler: az, kişiye özgü, his başlıkta (Paul, BJ, Nate)
**İlkeler:**
1. **Gün başına en fazla 1 bildirim.** Seri bildirimi varsa günün bildirimi odur.
2. **Başlık kullanıcıya özgü bir gerçeği taşır, genel selam taşımaz.** Bugünkü "Selam", "Merhaba", "Okuma vakti", "İyi haber" başlıkları kalkar. Kişinin kendi gerçeği gelir: "4. gün", "7 kelimen", "Haftan hazır".
3. **Gövde tek gerçek ve tek davet.** Kişinin durumu (serisi, kaldığı sayfa, defteri) ya da hikâyenin bugünle ilgili tek düz cümlesi. Sır vaat edilmez.
4. **Dönüşü düşük türler kısılır:**
   - WinBack: 746 gönderim, %4,7 dönüş. 3. ve 7. günde birer bildirim, sonra "Son hatırlatmamız" ve susmak.
   - Genel "Yeni hikâye geldi": seri ya da kaldığı yer bilgisi olan bildirimin önüne geçmez.
5. **Doğal Türkçe sınaması:** her metin "bunu bir arkadaşa sesli söyler miyim" sorusundan geçer. "Müsait olunca uğra" kitabî ve sitemli, çıkar.

**Örnek yeniden yazımlar (tur 1):**

| Tür | Bugün | Öneri |
|---|---|---|
| Seri, akşam | "{n} gündür okuyorsun" / "Bir gün bile atlamadın. Bugünkü hikâye geldi." | Başlık: "{n}. gün" · Gövde: "Serin bugün de sürsün. Kısa bir hikâye ya da 3 soru yeter." |
| Seri 1. gün (yeni) | yok | Başlık: "Dün başladın" · Gövde: "Bugün de okursan 2. gün. {Hikâye} 4 dakika." |
| Kaldığı yer | "Yerini tuttuk" / "… kaldığın yer işaretli…" | Başlık: "Yarısındasın" · Gövde: "{Hikâye}'de 3. sayfadasın. 2 dakikada biter." |
| Defter | "Senin kelimelerin" | Başlık: "7 kelimen" · Gövde: "Dün deftere eklediklerin. Bugün bir bakarsan akılda kalır." |
| Haftalık (yeni) | yok | Başlık: "Haftan hazır" · Gövde: "3 hikâye, 41 kelime. Bu hafta neler yaptığına bak." |
| Günlük hikâye | "Okuma vakti" / "Çayını al, bugünün hikâyesi geldi: …" | Başlık: "Bugünün hikâyesi" · Gövde: "{Hikâye}, {n} dakika. Çayın yanına iyi gider." |
| WinBack | "Selam" / "Sıradaki hikâyen … Müsait olunca uğra." | Başlık: "Yerin hazır" · Gövde: "{n} hikâye okudun, sıradaki {Hikâye}. Kaldığın yerden devam." |

## 5. Tur 2: itirazlar

- **Nassim (seri):** "Seriyi parlatmak okuma alışkanlığını değil, uygulamaya dokunma alışkanlığını büyütür. Quizle seri tutmak okumayı boşaltır." **Kısmen kabul.**
  - Quiz yalnız 'hafif gün' olarak seriyi korur, art arda en fazla 2 gün.
  - Ölçüye ikinci bir gösterge girer: seri günlerinin yüzde kaçında metin okunmuş.
- **Nassim (ödeme):** "Kutlama anına ödeme kartı koymak kutlamayı satışa çevirir; ilk 24 saatte orta tetik açmak onboarding'deki boğulmayı artırabilir." **Kısmen kabul.**
  - Kutlama ekranında kart yok; kart haftalık raporda ve 3. metin bitişinde.
  - İlk 24 saat orta tetik: ilk metin bitmeden asla, en fazla 1.
- **Paul (bildirim kuralı 2):** 26 Kasım kuralı, başlığın genel bir selam ya da haber olmasını istiyor ("İyi haber", "Hazır"). Veri ise his taşıyan başlığın (seri) en iyi sonucu verdiğini, genel selamların boş kaldığını gösteriyor. **Bu kural büyümeyi engelliyor.**
  - Öneri: madde 2 "başlık iki üç kelime, kullanıcıya özgü bir gerçek ya da sade bir selam" diye değişsin.
  - Hikâyeden merak cümlesi yasağı (reddedilen yön) aynen kalır.
  - **Mehmet'in onayı gerekiyor:** kural onun.
- **Paul ("Çayın yanına iyi gider"):** sıfat yok ama ufak bir şirinlik; 7. maddeye ("övgü sıfatından his doğmaz") sınırda. Seçenek olarak bırakıldı. Mehmet seçer.
- **Charles (ölçüm):** paket tek seferde çıkarsa neyin işe yaradığı ayrışmaz. **Kabul edildi, 9 Ara ilkesiyle.** Ayrıştırma bildirim tutma grubuyla (kuyruk 45.7) yapılır, paketin kendisi bütün olarak değerlendirilir.
  - Kararlı göstergeler, 4 hafta:
    - D1 ve D7 kohort;
    - 2+ gün seri yapan yeni kullanıcı payı (bugün ~%5);
    - haftalık rapor açan pay;
    - bildirimle 24 saatte dönüş;
    - ödeme ekranı görüp satın alan.
- **Nate:** seri dağılımı anlık (bugünkü seri), "hiç 7 güne ulaşan" sayısı değil. Editörden en uzun seri dağılımı istendi (46.2).
- **Paul (söz tutulur, ses kuralı 8):** "Umut satırındaki 'ay sonunda 12 hikâye' sözü, ücretsiz kullanıcı günde 1 metinle sınırlıysa tutulamayabilir." **Kabul edildi.** Hesap kişinin gerçek planına göre yapılır; ücretsiz kullanıcıda en fazla günde 1. Söz tutulur kuralı.

## 6. Turlarda elenenler
- Yolculuğa harita ekranı: veri etki göstermedi, emek büyük.
- Seri kaybında "Serin bitti" bildirimi: suçlama dili, ses kuralı 4.
- Günde 2 bildirim (sabah hikâye + akşam seri): Meta ve Duolingo'nun hacim dersiyle çelişiyor.
- Hikâyeden merak cümlesi başlıkta: Mehmet 26 Kasım'da reddetti.

## 7. Kararlar ve sahipler
1. Seri görünürlüğü paketi (4.1). Sahibi Don ve Dieter. Editör iş tanımı kuyruk 46.3, 12 Ara.
2. Quiz hafif gün (4.2). Sahibi Steve. Önce 46.1 doğrulaması.
3. Haftalık rapor her pazar (4.3). Sahibi Sean ve Dieter. 46.4.
4. Ödeme ekranı yumuşak noktalar (4.4, Nassim şerhleriyle). Sahibi Steve. 46.5.
5. Bildirim yeniden yazımı ve kısma (4.5). Sahibi Paul. **Kural 2 değişikliği Mehmet'in onayını bekliyor.**
6. Ölçüm: başlangıç değerleri 46.2 ile alınır; değerlendirme paket yayından 4 hafta sonra.

## Mehmet'ten beklenen
- Bildirim kuralı 2'nin değişmesi: evet ya da hayır.
- Örnek metinlerden beğenmediğin satırlar.

## Mehmet'in kararları (9 Ara 02:46)
1. Dondurma hakkı: "tembellik yaratır mı?" sorusu. Ekip cevabı aşağıda; karar bekliyor.
2. ~~Quizle seri koruma reddedildi~~ → **02:49'da geri alındı:** "Quizle seri koruma devam etsin. Bazı kullanıcılar sırf kelime testi için gelecek. Orası kesin kalsın." Koddan doğrulandı: quiz XP kazandırınca sunucudaki ana seri zaten ilerliyor (`QuizController.cs:464–475`). Değişiklik yok; Nassim'in "art arda 2 gün" sınırı da yok.
3. **Haftalık rapor ve ilerleme durumu gösterilsin, görsel destekle.** 4.3 onaylı; Dieter görsel tasarlar (şerit, haftalık çubuk, yolculuk çizgisi).
4. **Onboarding sonrası ödeme ekranı kalıyor** (doğrudan satın alanlar var). 4.4'teki önerilerimiz bunu zaten değiştirmiyordu; ek yumuşak kartlar kalıyor.
5. **Bildirimler ekibe bırakıldı.** Kural 2 ekip tarafından güncellendi (`ortak/uygulamanin_sesi.md`); merak cümlesi yasağı duruyor.

### Dondurma hakkı: ekibin cevabı
- **BJ:** tembelliği hakkın kendisi değil, bedavası yaratır. Hak okumayla kazanılır (ör. 7 gün okuyana 1), en fazla 1–2 birikir, art arda kullanılamaz.
- **Nassim:** veri bizde yok; 684 kişiden 4'ü 4 güne ulaşıyor, yani bugün kaybedilecek uzun seri yok. Hak, uzun seriler oluşunca anlam kazanır.
- **Öneri:** kod şu an hakkı nasıl veriyor, önce 46.1 ile bakılsın. Hak bedava veriliyorsa okumayla kazanılır hâle gelsin; ana sayfada öne çıkarılmasın, yalnız seri riskteyken görünsün.

## Ek karar (9 Ara 02:49): quiz sayfası ve serisi premium görünsün
Mehmet: "Oradaki seri sistemi ve quiz sayfasında görsel iyileştirme ihtiyacı varsa yapılsın. Premium olsun istiyorum. Aşırı klasik Claude izleri, yapıları varsa premium'a çevirelim."

**Koddan bulgu (Nate):** quiz sayfasında **iki ayrı seri** var. Giriş ekranı (`daily_quiz_landing.dart:148`) cihazda tutulan "art arda quiz günü" sayısını gösteriyor (`daily_quiz_store.dart:134`, SharedPreferences). Ana sayfa ise sunucudaki okuma + quiz serisini gösteriyor. Aynı kişi iki farklı sayı görebilir; uygulama silinince quiz serisi sıfırlanır. **Öneri:** her yerde tek seri, sunucudaki.

**Dieter, koddan okunan "hazır kalıp" izleri** (ekran görülmeden, editör görüntüsüyle doğrulanacak):
- harf aralıklı küçük üst başlık (`letterSpacing: 1.8`, w800), altında büyük serif başlık: yapay zekâ arayüzlerinin en tanıdık kalıbı;
- ateş ikonu + "N gün" satırı: her uygulamada aynı;
- "·" ile birleştirilmiş bilgi satırları ("3/5 · yarın …");
- sonuç ekranında kare kutu deseni (Wordle benzeri) ve paylaşım kartı.
Premium yön (tur 1): tek güçlü sayı, az ama nitelikli hareket (seri artışında sayının dönmesi), sistem fontuyla sıkı tipografi, sahte süs yok. Karar ekran görüntülerinden sonra verilir; Mehmet önce/sonra görüntüleriyle onaylar.

## Sürüm kararı (10 Ara 00:00)
Mehmet: "Seri, haftalık rapor ve quiz yenilemesi bu sürümde olsun. Kullanıcı kaybedecek vakit yok." Paket 1.0.4+51'e alındı (kuyruk 50).
Nassim'in şerhi: olay kaybı düzeltmesi aynı sürümde olduğu için yayın öncesi ve sonrası olay sayıları birebir karşılaştırılamaz. Bu yüzden karar ölçüsü sunucu tarafı:
- hesap kohortu, D1/D7;
- `CurrentStreak` / `LongestStreak` dağılımı;
- abonelik kayıtları.
Olay bazlı oranlar yalnız yayın sonrası kendi içinde izlenir.

## Bildirim metinleri, son liste (Paul, 10 Ara; Mehmet ekibe bıraktı)
Bütün başlıklar en fazla 22 karakter. Gün başına en fazla bir bildirim; seri bildirimi varsa günün bildirimi odur.

| Tür | Başlık | Gövde |
|---|---|---|
| Seri, akşam (bugün okumadı) | "{n}. gün" | "Serin bugün de sürsün. Kısa bir hikâye ya da günün quizi yeter." |
| Seri 1. gün sonrası (yeni) | "Dün başladın" | "Bugün de okursan 2. gün. {Hikâye}, {dk} dakika." |
| Kaldığı yer | "Yarısındasın" | "{Hikâye}'de kaldığın yer hazır. {kalan dk} dakikada biter." |
| Defter | "{n} kelimen" | "Deftere eklediklerin seni bekliyor. Bugün bir bakarsan akılda kalır." |
| Haftalık (yeni, pazar 19:00) | "Haftan hazır" | "Bu hafta {h} hikâye, {k} kelime. Neler yaptığına bak." |
| Günlük hikâye | "Bugünün hikâyesi" | "{Hikâye}, {dk} dakika. Seviyene göre seçtik." |
| WinBack 3. gün | "Yerin hazır" | "{n} hikâye okudun, sıradaki {Hikâye}. Kaldığın yerden devam." |
| WinBack 7. gün (son) | "Son hatırlatmamız" | "Bundan sonra yazmayacağız. {Hikâye} hazır; canın isteyince buradayız." |

**Notlar:**
- "Çayın yanına iyi gider" çıkarıldı (ses kuralı 7).
- Ek kuralları (Çaylak'a/Meraklı'ya) `PushText` içindeki mevcut yardımcıyla yazılır.
- "{kalan dk}" yoksa cümlenin ikinci kısmı düşer.
- WinBack yalnız 3. ve 7. günde gider, sonra susar.
- Deneme biten bildirimleri (D1–D4) değişmez.

## Günde tek bildirimde sıra ve birleştirme (Mehmet, 10 Ara 00:02: "Günde en fazla bir bildirim giderse kitap serisi, quiz serisi ve günü gelen kelimeler nasıl olacak?")
**Bugün kodda olan** (`NotificationDispatchService`, `NotificationCandidate.cs`):
- Günde 1 tavan ve türlere göre öncelik zaten var. Sıra şöyle: Streak > StreakStart > StreakRepair > Activation > TrialEnding > VocabReview > DailyQuiz > NewContent > WinBack > DailyReminder.
- "Geri dön"ün 3., 7. ve 14. günleri öne geçiyor.
- Kelime tekrarı türüne bekleme süresi konmuş, günlük hakkı tek başına doldurmasın diye.
- Kaldığı hikâye bildirimi ("Yerini tuttuk") var. Dizinin sıradaki bölümü için ayrı bir tür yok.

**Ekibin kararı (Paul, BJ, Nate; şerh Nassim):**
1. **Tek bildirim, iki bilgi.** Kazanan tür başlığı alır. Gövdeye, o gün bekleyen ikinci en önemli iş tek kısa cümleyle eklenir.
   - "4. gün" / "Serin bugün de sürsün. {Dizi}'nin 3. bölümü seni bekliyor."
   - "4. gün" / "Serin bugün de sürsün. 7 kelimen de tekrar bekliyor."
2. **Dizi devamı yeni tür olarak** (ContinueSeries): seri yoksa ya da seri bildirimi zaten bugün okunmuşsa, yarım kalan dizinin sıradaki bölümü. VocabReview'un üstünde: hikâyenin devamı, kişinin kendi seçtiği en somut şey.
   - Başlık "{n}. bölüm" · Gövde "{Dizi} kaldığın yerden devam ediyor. {dk} dakika."
3. **Quiz serisi ayrı bildirim almaz.** Quiz ana seriyi taşıdığı için seri bildirimi onu da kapsar: "Kısa bir hikâye ya da günün quizi yeter." Sırf quiz için gelen kullanıcıda seri bildiriminin gövdesi "Günün quizi hazır, 5 soru." olur.
4. **Aynı tür art arda en fazla 2 gün.** Seri hariç. Instagram'ın 2025 çeşitlilik ilkesi: tekrar eden tür körleştirir.
5. **Kalanlar uygulamanın içinde.** Ana sayfada "Bugün" satırı: dizi bölümü, günün quizi, vadesi gelen kelimeler. Bildirim yalnız kapıyı açar, gerisini uygulama gösterir.
6. **Ödemeyle ilgili bildirimler tavanın dışında kalmaz ama ertelenmez.** Deneme biten bildirimi (TrialEnding) o gün başka türü geçer. Seri riski varsa seri cümlesi gövdeye ikinci bilgi olarak eklenmez; ödeme bildirimi sade kalır (ses kuralı 6).

**Nassim'in şerhi:** "İki bilgi" gövdeyi uzatır; kilit ekranı yaklaşık 2 satır gösteriyor. **Kabul edildi:** ikinci cümle en fazla 45 karakter olur, sığmıyorsa düşer.
