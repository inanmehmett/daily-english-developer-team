# Haftalık özet sayfası: yeniden inceleme (13 Ara 2026, gece)

**İsteyen:** Mehmet, 00:57. "Haftalık özet sayfasını inceledim, bana çok amatörce geldi. Ekip tekrar incelesin. Bu sayfa bir önceki haftayla birlikte önümüzdeki haftayla ilgili umut ve hedef de versin."

**Masada:** Don (akış), Dieter (ekran), BJ (alışkanlık), Paul (içerik), Charles (ölçme), Kent (geliştirme), Nassim (itiraz). Metinler ayrıca bağımsız bir eleştirmene okutuldu.

**Not:** Mehmet'in hangi sürümü gördüğü bilinmiyor. Canlıdaki 50 sürümünde sayfa daha da yalın. Ekip, yayına girecek olan 52 sürümünü inceledi (`origin/chore/release-1.0.5-52`, `weekly_summary_page.dart`).

## 1. Bugünkü sayfa (52), yukarıdan aşağıya
1. "Bu hafta" ya da (pazartesi) "Geçen hafta" başlıklı 7 günlük şerit.
2. Mor degrade kutu: 📖, "{n} dakika", "Bu hafta İngilizce okudun". Pazartesi gizlenir.
3. Üç kutu: 🧠 Quiz, 🔤 Kelime, 📅 Aktif gün. Pazartesi gizlenir.
4. Son 6 haftanın hikâye çubukları ve "Bu tempoyla bu ay {n} hikâye okumuş olursun."
5. Yolculuk çizgisi: "{n} durak geride. Sıradaki: …"
6. 🔥 seri satırı, 🧊×n.
7. 🎯 "Bu haftaki çaban, {rütbe} yolunun %{x}'i".
8. Premium şeridi.

## 2. Neden amatörce görünüyor (Dieter, Don)
| # | Sorun | Kanıt |
|---|---|---|
| S1 | **Hiyerarşi yok.** Yedi kart aynı ağırlıkta alt alta duruyor. Kullanıcı neye bakacağını bilmiyor. Haftanın tek cümlesi yok. | yukarıdaki sıra |
| S2 | **Emoji ikon olarak kullanılmış** (📖🧠🔤📅🔥🧊🎯). Uygulamanın geri kalanı çizgi ikon ve sıcak renk paleti kullanıyor; bu sayfa ayrı bir uygulama gibi duruyor. | `_stat`, `_serverTiles` |
| S3 | **Sayılar yanlış ya da anlamsız.** "Kelime" kutusu deftere eklenen kelimenin yaklaşık 15'te birini sayıyor (3 Ara: 381 yerine 25), hâlâ düzelmedi. "Aktif gün" quiz ve rozet günlerini de sayıyor. %x satırı İngilizce seviyesini değil XP rütbesini anlatıyor; okur için anlamı yok. | `GamificationController.cs` `GetWeeklySummary`; `raporlar/2026-12-03_haftalik_ilerleme.md` |
| S4 | **Geçen haftayla karşılaştırma yok.** Sunucu yalnız bu haftayı veriyor. Pazartesi sayfanın yarısı boşalıyor. | sayfa yorumu: "Pazartesi … sayı kutuları gizlenir" |
| S5 | **Gelecek hafta yok.** Tek ileri bakış "bu ay" satırı. Ayın son günlerinde ya hiç çıkmıyor ya da 1–2 hikâye diyor. | `monthEndStories` |
| S6 | **Okunanlar görünmüyor.** Bitirilen hikâyelerin adı ve kapağı yok, yalnız çubuk var. Kişiye özgü olan tek şey sayılar. | — |
| S7 | Kişisel bir raporun sonunda Premium şeridi var; rapor reklam gibi bitiyor. | `SmartPremiumBanner` |

## 3. Öneri: üç bölümlü tek sayfa
Mehmet'in istediği iki şey, geçen hafta ve gelecek hafta, sayfanın iskeletini oluşturuyor. Aradaki her şey ya bu ikisine hizmet eder ya da sayfadan çıkar.

### Bölüm A — Başlık ve haftanın cümlesi
- **Başlık:** "Haftan" ve tarih aralığı ("7–13 Aralık"). Pazartesi ve salı biten haftayı gösterir, çarşambadan itibaren içinde bulunulan haftayı.
- **Büyük sayı: okunan İngilizce kelime** (bitirilen metinlerin kelime toplamı). Bu, ilerleme hissini en iyi veren ve doğru sayılabilen sayı (3 Ara: geçen hafta bitirenler ortalama ~616 kelime okudu).
- **Altında tek satır:** "{n} hikâye · {d} okuma günü".
- **Geçen haftayla fark:**
  - Artış varsa: "Geçen haftadan {x} kelime fazla."
  - Eşitse ya da düşüşse fark gösterilmez. Yerine: "Son 4 haftada {toplam} İngilizce kelime."
  - **Nassim:** "Düşüşü gizlemek yalan değil mi?" **Kabul edilen gerekçe:** yanlış bir şey yazılmıyor, yalnız suçlayan bir karşılaştırma seçilmiyor (ses kuralı 4). Tam karşılaştırma B bölümünün grafiğinde duruyor.
- Mor degrade kutu ve emoji kalkar. Sade yüzey, büyük rakam, tek vurgu rengi.

### Bölüm B — Geçen hafta (ne yaptın)
1. **Yedi günlük şerit** (kalır).
2. **Bitirdiğin hikâyeler:** kapak, Türkçe ad ve seviye etiketi. Yatay kaydırılır, dokununca ön izleme açılır. Okurun kendi rafı; sayfanın en kişisel ve en "profesyonel" görünen parçası (Dieter).
3. **Defterine eklediklerin:** sayı (doğru kaynaktan, `UserVocabularies`) ve son eklenen 3 kelime küçük kart olarak. Dokununca Kelime Defterim açılır.
4. **Son 6 haftanın çubukları** (kalır). Ölçü hikâye sayısından **okunan kelimeye** geçer; bölüm uzunluğu farklı olan kitaplarda hikâye sayısı yanıltıyor.
5. **Quiz** tek satır: "{q} quiz, {c} doğru cevap". Sıfırsa satır yok.

### Bölüm C — Gelecek hafta (umut ve hedef)
1. **Haftanın hedefi (BJ).**
   - Hedef hacim değil, **okuma günü.** Alışkanlığı gün kurar; hikâye sayısı ücretsiz okurda zaten günde 1 ile sınırlı.
   - Öneri: geçen haftaki gün sayısı + 1, en az 2, en çok 6.
   - Okur üç seçenekten birine dokunarak değiştirebilir: önerilen, bir eksiği, bir fazlası. Seçim bir **söz** gibi kaydedilir.
   - Ana sayfadaki şeritte hedef günler ince bir çerçeveyle görünür.
   - Hafta bitince bir sonraki rapor hedefi ilk satırda söyler: "Hedefin 3 gündü, 4 gün okudun."
   - Ulaşılmadıysa yalnız sayı yazılır ("3 günde 2"); suçlama yok.
2. **Umut satırı (Paul).**
   - "Bu tempoyla 4 hafta sonra {N} hikâye ve yaklaşık {K} İngilizce kelime okumuş olacaksın."
   - "Bu ay" yerine 4 hafta: ay sonuna bağlı kalmaz, her zaman anlamlı.
   - Ücretsiz okurda tempo günde 1 hikâyeyi geçmez (bugünkü `monthEndStories` kuralı korunur). Söz tutulur.
3. **Sıradaki adım (Don).** Yolculuğun sıradaki durağı: kapak, ad ve tek düğme "Oku". Sayfanın **tek** düğmesi bu.
4. **Seri** bu bölümde tek satır olarak kalır. 🧊 sayısı "Seri koruman: {n}" olur.

### Kalkanlar
- XP rütbesi yüzde satırı (S3): okur için anlamsız. Rütbe profil sayfasında zaten var.
- Dakika büyük sayı olmaktan çıkar. Oturumların yaklaşık %22'sinde süre kaydedilmiyor (3 Ara verisi), yani dakika gerçeğin altında kalıyor. Kelime sayısı doğru.
- Premium şeridi:
  - **Steve ile Sean arasındaki tartışma:** Sean, Premium şeridinin sayfada kalmasını istedi. Steve, "kişisel raporun sonuna reklam koymak raporu küçültür" dedi.
  - **Karar:** Şerit kalkar. Ücretsiz okur geçen hafta günlük açma sınırına 2 kez ya da daha fazla takıldıysa, C bölümündeki umut satırının altına tek bir sakin cümle gelir: "Premium'la her gün istediğin kadar hikâye açabilirsin." Bu cümle yalnız gerçekten sınıra takılana çıkar.

## 4. Taslak metinler (eleştirmenden sonraki hâli §8'de)
| Yer | Metin |
|---|---|
| Başlık | Haftan · {7–13 Aralık} |
| Büyük sayı | {1.240} İngilizce kelime okudun |
| Alt satır | {3} hikâye · {4} okuma günü |
| Fark (artış) | Geçen haftadan {300} kelime fazla. |
| Fark (yerine) | Son 4 haftada {4.100} İngilizce kelime. |
| Bölüm başlığı | Bitirdiğin hikâyeler |
| Bölüm başlığı | Defterine eklediklerin |
| Quiz | {2} quiz, {17} doğru cevap |
| Bölüm başlığı | Gelecek hafta |
| Hedef | Bu hafta {4} gün oku |
| Hedef açıklama | Geçen hafta {3} gün okudun. Bir gün fazlası yeterli. |
| Geçen haftanın hedefi | Hedefin {3} gündü, {4} gün okudun. / Hedefin {3} gündü, {2} gün okudun. |
| Umut | Bu tempoyla 4 hafta sonra {12} hikâye, yaklaşık {5.000} İngilizce kelime okumuş olacaksın. |
| Sıradaki | Sıradaki durak · {Eyfel Kulesi} · Oku |
| Seri | {6} günlük seri · Seri koruman: {1} |
| Boş hafta (hiç okuma yok) | Bu haftanın ilk hikâyesi seni bekliyor. (büyük sayı ve B bölümü yerine) |

## 5. Sunucu ve kod (Kent)
1. **Uç nokta:** `GET gamification/weekly-report?week=current|previous`. İki haftanın da aynı alanlarını döner:
   - okunan kelime (`ReadingTexts.WordCount`, bitirilenler);
   - bitirilen hikâyeler (kimlik, ad, kapak, seviye);
   - deftere eklenen (`UserVocabularies.CreatedAt`, son 3 kelime);
   - okuma günü (`ReadingSessions`, yerel gün);
   - quiz ve doğru sayısı;
   - son 6 haftanın kelime toplamları;
   - 4 haftalık toplam;
   - hedef ve gerçekleşen;
   - seri ve seri koruma.
2. **`words` düzeltmesi:** eski uç da doğru kaynağa geçer. 50 sürümündeki okurlar da doğru sayıyı görür.
3. **Hedef:** `WeeklyGoals` tablosu (kullanıcı, hafta başı, hedef gün, kaynak: öneri ya da seçim). Hedef bir kez seçilir. Hafta içinde değiştirilebilir, son seçim geçerlidir.
4. **Uygulama:** sayfa baştan yazılır (yaklaşık 1,5–2 gün). Bileşenler: kapak rafı (mevcut `UnifiedBookCard` küçük boyda), kelime kartı, çubuk grafik (mevcut), hedef seçici (3 kapsül).
5. **Ölçü olayları:**
   - `weekly_summary_viewed` (`source`: card, push, profile);
   - `weekly_goal_set` (öneri mi, seçim mi);
   - `weekly_summary_next_tapped`.
6. **Bildirim:** pazar 19:00 "Haftan hazır" (başlık) / "Bu hafta {1.240} İngilizce kelime okudun." (gövde). Yalnız o hafta en az bir okuma günü olana. Kuyruk 67'deki bildirim kurallarına uyar (günde en çok bir).

## 6. Ölçü (Charles)
- **Sayfayı açanların oranı:** "Haftan hazır" kartını ya da bildirimini görenler içinde.
- **Hedef koyanlar:** gelecek hafta okuma günü ve hedefe ulaşma oranı.
- **Karşılaştırma:** sayfayı açanların ertesi hafta okuma günü, açmayanlarla. Tutma grubu yok (Mehmet, 12 Ara). Bu karşılaştırma kesin neden söylemez; yalnız yön gösterir.
- **Süre:** 4 hafta sonra yeniden okuma.
- **Taban:** bugün sayfa açılışı hiç ölçülmüyor. Taban 52'deki kart dokunuşlarından (`weekly_ready_card_tapped`) alınır.

## 7. Turlarda elenenler
| Öneri | Kim | Sonuç |
|---|---|---|
| Hedefi hikâye sayısı olarak koymak | Paul | **Elendi** (BJ): ücretsiz okurda günde 1 sınırı var, hedef satın almaya zorlama gibi durur. Gün sayısı herkes için aynı anlamda. |
| Hedefi otomatik koyup seçtirmemek | Kent (kolay) | **Elendi** (BJ): kendi seçtiği hedefe bağlılık daha yüksek. Üç kapsül, tek dokunuş. |
| Liderlik ya da "okurların %x'inden fazla okudun" karşılaştırması | Sean | **Elendi:** sıralama kodda kapalı (`leaderboardEnabled = false`); başkasıyla kıyas küçük okuru yıldırır. |
| Haftalık paylaşım kartı (Instagram hikâyesi) | Sean | **Ertelendi:** iyi fikir, ama önce sayfa düzelsin. Ayrı iş. |
| Dakikayı büyük sayı olarak tutmak | Charles | **Elendi:** oturumların yaklaşık %22'sinde süre eksik. |

## 8. Bağımsız eleştirmen ve tur 3

Eleştirmen yalnız metinleri ve ses kurallarını gördü, gerekçeleri görmedi.

**Kabul edilenler:**
1. **Hedefi tutmayana eksik dili kullanılıyordu (yüksek).** Önce okurun yaptığı yazılır (kural 2, 4).
2. **"Bu hafta / gelecek hafta" karışıyordu (orta).** Hedef artık tarihle anılır ("14–20 Aralık"), hangi haftanın kastedildiği belli.
3. **Umut satırı kesin söz veriyordu ve çeviri gibiydi.** "Böyle devam edersen … daha okursun" oldu.
4. **Seri koruma satırı teknik bir etiketti.** Değer 0 ise gizlenir.
5. **Ücretsiz okurun açması bitmişse "Oku" sözü tutulmuyordu.** O durumda düğme "Yarın açılır" olur.
6. **"Son 4 hafta" satırı yeni okurda bir şey anlatmıyordu.** Okur en az 2 haftalık değilse satır gizlenir.
7. **Bildirimde davet yoktu.** "Haftana bak." eklendi.

**Son metinler:**

| Yer | Metin |
|---|---|
| Başlık | Haftan · {7–13 Aralık} |
| Büyük sayı | {1.240} İngilizce kelime okudun |
| Alt satır | {3} hikâye · {4} okuma günü |
| Fark (artış) | Geçen haftadan {300} kelime fazla. |
| Fark (yerine; okur ≥2 haftalıksa) | Son 4 haftada {4.100} İngilizce kelime. |
| Bölüm başlıkları | Bitirdiğin hikâyeler · Defterine eklediklerin · {14–20 Aralık} için hedefin |
| Quiz | {2} quiz, {17} doğru cevap |
| Hedef seçici | {4} gün oku *(üç kapsül: 3 · 4 · 5)* |
| Hedef açıklama | Bu hafta {3} gün okudun. Bir gün fazlası yeter. |
| Geçen hedef (tuttu) | Hedefin {3} gündü, {4} gün okudun. |
| Geçen hedef (tutmadı) | Bu hafta {2} gün okudun. Yeni haftada yine {3} gün deneyelim. |
| Umut | Böyle devam edersen 4 haftada yaklaşık {12} hikâye, {5.000} İngilizce kelime daha okursun. |
| Sıradaki | Sıradaki durak · {Eyfel Kulesi} · **Oku** *(açma bitmişse: Yarın açılır)* |
| Seri | {6} günlük seri · {1} seri koruman var *(0 ise ikinci kısım yok)* |
| Boş hafta | Bu haftanın ilk hikâyesi seni bekliyor. |
| Bildirim (pazar 19:00) | **Haftan hazır** · Bu hafta {1.240} İngilizce kelime okudun. Haftana bak. |

## 9. Mehmet'in ek notu (01:05) ve yolculuğun ilk metni
**Mehmet:** "Telefonda kurulu olanı gördüm. UI açısından çok sıradan, basit; 2010'lar öncesi yazılımcı tarzı bir ekran." Bir sonraki adım görsel tasarım listesi; liste Mehmet'in onayına gider, üretim ondan sonra.

**Soru:** "Okuma yolculuğunun ilk metni ücretli mi?"

**Koddan cevap:** Hayır.
- Başlangıç yolculuklarında ilk 4 durak, seviye yolculuklarında ilk 2 durak ücretsiz (`JourneySeed.FreeStopCount`).
- Ama ücretsiz durak da günlük "1 yeni metin" hakkını kullanıyor.
- O gün hak harcandıysa durak `tomorrow` durumuna geçiyor. Bu durumda ana sayfa kartındaki düğme **"Premium'la şimdi oku"** oluyor ve dokununca ödeme ekranı açılıyor (`journey_home_card.dart` `buttonLabel`, `journey_actions.dart` `openStop`).
- Okur bunu "ücretli" diye okuyor. Ücretsiz bir metnin tek düğmesi Premium. Bu, ses kuralı 8'e (söz tutulur) ve ücretsiz okura dürüstlük ilkesine ters.

**Ekip önerisi:**
- `tomorrow` durumunda ana düğme "Yarın açılır" olur ve pasif görünür.
- Premium altta küçük bir bağlantı olur: "Beklemeden okumak için Premium".
- Ücretsiz duraklarda "Premium" kelimesi düğmede yer almaz.
- Mehmet'in telefonundaki ekranın aynı durum olup olmadığı ekran görüntüsüyle doğrulanacak.

**Mehmet kararı (01:07):** "İlk durak metni tamamen ücretsiz olur. Günlük bir haktan da yememeli." Kuyruğa T000000000 olarak girdi.

---

## T00000001 verisi (16 Ara, canlı veritabanı, salt okuma)

**Tanımlar.**
- **Hafta:** pazartesi başlar, okurun yerel günü (profil saat farkı, yoksa +3). Son 4 tam hafta: 16 Kas – 13 Ara.
- **Okuma günü:** o yerel günde tamamlanmış en az bir `ReadingSessions` kaydı. Sayfanın kullanacağı tanımla aynı.
- **Kitle:** bu 4 haftada en az 1 gün okumuş 418 kişi. Test hesapları hariç.

### 1. Haftalık okuma günü dağılımı (418 kişi)

| Hafta | 0 gün | 1 | 2 | 3 | 4 | 5 | 6 | 7 | O hafta okuyan | Bunların 1 gün okuyanı |
|---|---|---|---|---|---|---|---|---|---|---|
| 16 Kas | 259 | 106 | 29 | 9 | 7 | 6 | 2 | 0 | 159 | %67 |
| 23 Kas | 334 | 56 | 13 | 8 | 1 | 5 | 0 | 1 | 84 | %67 |
| 30 Kas | 284 | 100 | 21 | 6 | 4 | 2 | 1 | 0 | 134 | %75 |
| 7 Ara | 274 | 96 | 22 | 14 | 6 | 4 | 2 | 0 | 144 | %67 |

**Hedef kuralı geçmişe uygulandı** (geçen hafta +1, en az 2, en çok 6):
- Kapsam: geçen hafta en az 1 gün okuyan herkes, 4 hafta çifti birlikte. Toplam 446 kişi-hafta.
- Karşılaştırma: önerilen hedef, ertesi hafta gerçekte okunan gün.

| Önerilen hedef | Kişi | Pay | Ertesi hafta hedefi tuttu | Ertesi hafta ort. gün |
|---|---|---|---|---|
| 2 gün | 316 | %71 | 14 (%4) | 0,24 |
| 3 gün | 73 | %16 | 6 (%8) | 0,55 |
| 4 gün | 27 | %6 | 3 (%11) | 1,00 |
| 5 gün | 12 | %3 | 1 (%8) | 1,08 |
| 6 gün | 18 | %4 | 1 (%6) | 2,06 |

**Ertesi hafta hiç okumayanlar:**

| Geçen hafta okunan gün | Ertesi hafta 0 gün |
|---|---|
| 1 | 267/316 (%84) |
| 2 | 52/73 (%71) |
| 3 | 17/27 |
| 4 | 6/12 |
| 5 | 5/14 |
| 6 ve 7 | 0/4 |

**Yeni ve eski hesaplar:**
- Bu 446 kişi-haftanın 346'sı (%78) o hafta açılmış yeni hesap.
- Eski hesaplarda da hedefi tutma oranı aynı düzeyde. Örnek: "2 gün" önerilen 67 kişiden 2'si tuttu.

**Veriden çıkanlar (karar değil, ekibe girdi):**
- Kural okurların %71'ine "2 gün" diyecek.
- Bugünkü davranışla önerilen hedefi okurların ancak %5'i tutuyor (25/446). Sayfanın en çok görülecek hâli bu yüzden "hedefi tutmayan" hâli olur. Kural 2 ve 4'e göre önce okurun yaptığı yazılıyor, bu metin özenle seçilmeli.
- Kapsüller önerinin bir eksiği, kendisi ve bir fazlası (§3; tablodaki "3 · 4 · 5" 4 önerisinin örneği). Öneri 2 olunca "bir eksiği" 1 olur ve "en az 2" kuralının altına düşer. Okurların %71'i bu durumda. Taslaklarda 2 · 3 · 4 gösterildi; ekip onaylamalı.
- Bu sayılar bütün okurlara ait, yalnız sayfayı açanlara değil. Sayfayı açanlar büyük olasılıkla daha düzenli okur, onlarda oran yüksek çıkabilir.

### 2. Okunan kelime (bitirilen metinlerin `WordCount` toplamı)

- **Kaynak:** `ReadingProgresses.IsCompleted`, yerel haftasına göre.
- **Kapsam:** o hafta en az 1 metin bitiren kişi.
- "Metni bitiren" sayısı "okuma günü olan" sayısından azdır. Tamamlanan oturum, metnin bitmesi demek değil.

| Hafta | Kişi | %25 | Ortanca | %75 | %90 | En çok | Ortanca metin |
|---|---|---|---|---|---|---|---|
| 16 Kas | 126 | 235 | 278 | 706 | 1.079 | 2.449 | 1 |
| 23 Kas | 65 | 225 | 395 | 690 | 1.301 | 3.663 | 2 |
| 30 Kas | 106 | 156 | 177 | 484 | 1.063 | 3.143 | 1 |
| 7 Ara | 115 | 177 | 354 | 737 | 1.335 | 3.795 | 1 |
| 4 hafta (412 kişi-hafta) | | 177 | **291** | 608 | 1.147 | 3.795 | 1 |

**Dağılım (412 kişi-hafta):**

| Okunan kelime | Kişi-hafta |
|---|---|
| 500'den az | 280 (%68) |
| 500–999 | 78 |
| 1.000–2.499 | 49 |
| 2.500–4.999 | 5 |
| 5.000 ve üstü | 0 |

**Karşılaştırma için:** etkin metinlerin kelime sayısı %10'da 242, ortancada 517, %90'da 3.150.

**Bildirime etkisi:**
- Taslaktaki "Bu hafta {1.240} İngilizce kelime okudun." örneği %90 dilimine denk geliyor.
- Tipik okur bu bildirimde 200–400 arası bir sayı görecek. Görsel yönler gerçekçi örnek olarak "291 kelime, 1 hikâye" hesabıyla da denenmeli.

### 3. Günlük açma sınırına takılan ücretsiz okurlar (7–13 Ara)

- **Kapsam:** olay anında Premium olmayan, test olmayan hesaplar.
- **O hafta okuyan ücretsiz okur:** 134 kişi.
- **Kaynak:** `UserEvents` içindeki `limit_reached` olayının `type=locked_content` türü.
- **Not:** Bu olay, günün hakkı henüz duruyorken havuz metninin önizlemesi açıldığında da yazılıyor (15 olay). Bu yüzden bu olay tek başına "sınıra takıldı" anlamına gelmez. Asıl ölçüt, o gün `FreeTextUnlocks` hakkı kullanıldıktan sonra yazılan olay.

| Tanım | En az 1 gün | 2+ gün |
|---|---|---|
| **Sıkı:** havuz metni, o gün hak kullanılmış (asıl "günlük sınır") | 14 | **2** |
| Herhangi bir kilit, o gün hak kullanılmış (yalnız Premium seri bölümleri dahil) | 26 | 5 |
| Herhangi bir kilit olayı (hak durumu bakılmadan) | 41 | 13 |

- **Sonuç:** sayfada "günlük sınıra 2+ kez takıldın" koşuluyla bir Premium satırı geçen hafta **2 kişiye** çıkardı.
- Koşul "hakkı bittikten sonra herhangi bir kilide 2+ gün çarptı" olursa sayı 5 olur.
- Olay aynı kitap ve yüzey için günde bir kez yazılıyor (`shouldTrackSurface`). Sayılar bu yüzden alt sınır.

### 4. 52 sürümündeki sayfanın ekran görüntüsü

- **Durum:** yapılmadı.
- **Gerekenler:** simülatörde 52 derlemesi ve okumuş bir hesap.
- **Engel:** Mac diski dar; ek simülatör derlemesinden kaçınılıyor.
- **Seçenekler:** Mehmet'in telefonundaki 53 test derlemesinde sayfa aynı (#26–29 bu sayfaya dokunmuyor). Mehmet oradan bir görüntü alabilir, ya da derleme Adım 3'ün görsel turuna bırakılır.

*Sorgular: `scratchpad/t1_*.sql` (oturum içi). Hepsi `de-prod-psql-ro` ile, salt okuma.*
