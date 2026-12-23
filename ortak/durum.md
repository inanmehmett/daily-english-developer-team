# Durum (tek doğru kaynak)

> Bu dosya uygulamanın o anki gerçek durumunu tutar. Her üye işe başlamadan önce burayı okur; bir şey değiştiğinde burada güncellenir.

## Uygulama
- Ad: **Daily English: İngilizce Oku**
- 2 yıldır geliştiriliyor; gamification sistemi var; Xcode'da (iOS) ve VS Code üzerinden sohbetle de geliştiriliyor.
- Backend: api.getdailyenglish.com (domain: getdailyenglish.com, elinde)
- Hesap sistemi var; XP kazanımı hesaba bağlı.
- Özellik: metin seslendirme — kullanıcı kitap okurken aynı anda dinleyebiliyor.
- Tanıtım görsellerinde/videolarında Mehmet'in kendi fotoğrafı yerine demo kullanıcı **"Sarah"** kullanılıyor.

## Bildirim V2: DONDURULDU, ölçüm aşaması (Mehmet, 24 Ara 2026)
- 24 Ara 02:00 TR civarı canlıda: sunucu #86 (`copy_v7`, kanca A/B, günü tamamlayana susma, hikâye başına fren) ve 18 kanca.
- **Tasarım donduruldu:** yeni bildirimlerin verisi gelmeden metin ve kural değişmez.
- **Takvim:**

  | Süre | Ne yapılır |
  |---|---|
  | İlk 24 saat | Teknik çalışma ve cihaz kontrolleri (aşağıdaki 9 madde) |
  | İlk 72 saat | Açılma oranı ve bildirimden sonra okuma başlatma |
  | İlk 7 gün | Geri dönüş ve okuma bitirme |
  | İlk 14 gün | Yeterli veri varsa eski sistemle (`copy_v5`) karşılaştırma |

  Küçük örneklemden kesin sonuç çıkarılmaz; kol başına 300 gönderim ya da 3 hafta kuralı geçerli.
- **Cihaz kontrolleri (0/9):**
  1. Başlık doğal mı?
  2. Kilit ekranında kesiliyor mu?
  3. Başlık ve gövde birbirini tamamlıyor mu?
  4. Merak uyandırıyor mu?
  5. Doğru saatte mi geliyor?
  6. Dokununca doğru metin açılıyor mu?
  7. Açılan metin vaatle uyumlu mu?
  8. Misafir kullanıcıda çalışıyor mu?
  9. `push_opened` olayı kaydediliyor mu?
- Yeni koddan ilk gerçek gönderim, kilit ekranı görüntüleri (iPhone, Android) ve tutma etkisi bekleniyor.

## Mağaza durumu — ⚠️ UYGULAMA YAYINDA (6 Kas 2026 itibarıyla)
- **Android:** Google Play'de **canlı** (30 Eki 2026'da yayınlandı).
- **iOS:** App Store Connect'te yayınlandı, "Ready for Distribution" (31 Eki 2026).
- App Store: apps.apple.com/tr/app/daily-english-i-ngilizce-oku/id6795319092
- Play Store: play.google.com/store/apps/details?id=com.getdailyenglish.app
- **Beta/test aşaması bitti.** Aşağıdaki "test/beta" bölümü artık tarihsel — ekip buna göre çalışmayı bıraktı, gerçek kullanıcı/mağaza verisine geçti.

## Mağaza sürümleri (25 Kas 2026, Play Console'dan okundu)
- **Android üretim:** 1.0.4 derleme 47 yayında (20 Kas 2026). 1.0.4 derleme 50 **incelemede** (25 Kas 16:53'te gönderildi, tam kullanıma sunma). Yönetilen yayınlama açık: onaydan sonra elle yayınlanır.
- **iOS:** 1.0.4 derleme 50 App Store'da yayında ("Ready for Distribution"; 25 Kas'ta okundu, yayın tarihi okunmadı).
- **26 Kas (Mehmet'in sözü, konsoldan doğrulanmadı):** "Yayına gönderdim." Play'de 1.0.4 derleme 50'nin yayını; bir sonraki toplantının başında Play Console'dan okunup bu satır düzeltilecek.
- Kural (25 Kas): her toplantının başında mağaza durumu iki konsoldan okunur; hafızadan söylenmez.
- **16 Ara (Mehmet'in sözü, konsoldan okunmadı):** "52 yayına girdi." 1.0.5 (52) iki mağazada yayında kabul edilir; yayın tarihi ve platform ayrıntısı bir sonraki konsol okumasında bu satıra yazılır.
- **23 Ara 23:30 (okundu):** 1.0.6 iki mağazada yayında. iOS: herkese açık App Store sayfası, "4 days ago", puan 4,9 (9 oy); App Store Connect oturumu kapalı, okunamadı. Android: Play Console, son üretim sürümü 18 Ara, %100, yayınlanmamış değişiklik yok.
  - Play son 28 gün: 214 edinme (+%18), 152 ilk açılış (+%23), 212 aylık etkin cihaz (+%49), gelir ~2.200 TL. 28 günlük puan 4,20 (-0,55), varsayılan mağaza puanı 4,444 (9 oy, 5'i yorumlu); en yeni yorum 27 Kas, 5 yıldız.
  - **AÇIK:** Play Console'da 11 Ara tarihli "Ödeme hesabınızda ilgilenmeniz gereken acil bir sorun var" uyarısı. İçeriği açılmadı; Mehmet bakacak.

## Fiyatlandırma (4 Kas 2026 — güncellendi)
- Haftalık: 79 TL
- Aylık: 200 TL
- Yıllık: 999 TL'den başlayıp ~6 ay sonra 1.299 TL'ye çıkacak bir introductory offer kurulmuştu, ancak **Apple aynı üründe hem free trial hem introductory offer'a izin vermiyor** — bu yüzden eski sisteme (kaldırılan launch ürününü geri ekleyerek) dönüldü. Nate Gümüş: bu, abonelik ürün yapısında Apple politika kısıtı olduğu için not edilmeli, bir "hipotez" değil kesin bir platform kuralı.
- Abonelik altyapısı hazır.

## Ürün değişiklikleri (4 Kas 2026)
- **Leaderboard (sıralama tablosu) kaldırıldı.**
- Bunun yan etkisi: App Store yaş sınırı yanlışlıkla 13+ görünüyordu (leaderboard'un "Contests" anketi işaretlemesinden). Leaderboard kaldırılıp anket yeniden dolduruldu, yeni hesaplanan puan **4+**. Kent Bekçi notu: bu tür anket/yaş sınıflandırma hataları başka özelliklerde de olabilir — her yeni özellik eklenip kaldırıldığında App Store yaş anketi tekrar kontrol edilmeli.

## Test / beta (tarihsel — mağaza yayınından önceki döneme ait)
- Test başvuru sayfası: getdailyenglish.com/beta (artık öncelik değil, uygulama mağazada).
- İlk duyuru reeli (6 Eki 2026) tutmadı: izleyicinin yarısı 2. saniyede çıktı, ilk saatte başvuru gelmedi. Ders: uygulama ve haber ilk 2 saniyede görünmeli.
- **Lansman kararı (30 Eki 2026):** Lansman reeli uygulama yayınlanır yayınlanmaz paylaşılacaktı, deneme reeli yok; "A beautiful day to start" lansmanı carousel olarak (ilk slayt 8 yıl önceki ilk gönderinin orijinali, ikincide "8 yıl önce ilk bunu paylaşmıştım, şu an 3.030 gönderi var", sonra uygulamanın ilk günü). **Kontrol edilecek: bu lansman içeriği gerçekten yayınlandı mı — gunluk-ingilizce-ekip ile koordine edilmeli.**

## Kaynak kitle ve çapraz ekip koordinasyonu
- @gunluk_ingilizce Instagram hesabı (~140K+ takipçi) — birincil kazanım kanalı. İçerik tarafı `gunluk-ingilizce-ekip` reposunda yönetiliyor; bu ekip yalnızca linkten gelen trafiği/dönüşümü izler, içerik üretmez.
- Instagram ekibi tarafında (6 Kas 2026 itibarıyla bilinen): uygulama yayına girdiğinden beri sabit A2 seviye sistemi yerine değişken reel seviyelerine geçildi, öncelik daha fazla kullanıcıya ulaşmak ve uygulamayı daha iyi tanıtmak. Reel paragraf metinlerine karakter adı konmuyor.
- **Pazarlama, Instagram ekibiyle ortak yürütülüyor** (Mehmet'in kararı, 6 Kas 2026). İki ekip başı (Steve İşler ↔ Adam Koseri) düzenli koordinasyon toplantısı yapar — bkz. `raporlar/` altındaki ortak toplantı notları.

## Ekibin çalışma şekli (6 Kas 2026 — netleştirildi)
- **Ekip kod yazmaz.** Mehmet'in ihtiyacı: uygulama ihtiyaçlarının, tasarımların, ürün/iş kararlarının (ne yapılmalı, neden, hangi öncelikle) net tanımını çıkarmak.
- Kodun kendisi başka yerde (Mehmet'in kullandığı editördeki asistan) yazılır. Ekip bu kodu yazdırmak için gereken spesifikasyonu, kabul kriterlerini ve gerekçeyi hazırlar.
- Bu yüzden GitHub repo erişimi (Flutter/DailyEnglish private repoları) artık acil bir engel değil — derleme/test yapmamız gerekmiyor. Yine de uygulamayı daha iyi anlamak için kod tabanına salt-okunur erişim faydalı olurdu, ama zorunlu değil.
- Kent Bekçi'nin (geliştirme) rolü de buna göre: "nasıl kodlanır" değil, "ne kodlanmalı ve neden" — gerçek Kent Beck'in YAGNI/basitlik ilkesini spesifikasyon kalitesine uygular.

## Açık sorular / takip edilecekler
> **Not (26 Kas 2026):** bu bölüm 15 Kasım'dan kalma; maddelerin çoğu kapandı ya da eskidi. Güncel açık işler `ortak/guncel_is_listesi.md` dosyasında.
- **[Kodda düzeltildi, 15 Kas: `e9130b9`, sürüm 1.0.4 (47) hazırlandı; mağazalarda yayınlandığı doğrulanmadı]** Onboarding 1. ekranda kullanıcı takılıyor (15 Kas, gerçek kullanıcı bildirimi, Reeder S19 Pro Max)** — "Bilmediğin kelimeye dokun" adımında (`step_01_tap_word.dart`) içerik kaydırılamıyor; telefon yazı boyutu büyükse kelime kartı ekrana sığmıyor ve "Devam" düğmesi ekranın altında kalıp basılamıyor. Diğer bazı adımlarda kaydırma var, bunda yok. Düzeltme isteği: içerik kaydırılabilir olsun, "Devam" düğmesi altta sabit kalsın; kaydırması olmayan diğer onboarding adımları (00, 06, 08, review_proof, progress_promise) da büyük yazı boyutuyla denensin. İlk ekran olduğu için öncelik yüksek. Kullanıcının netleştirmesi: düğme kelimeye dokununca görünüyor, "Deftere ekle"ye basınca kayboluyor ("✓ Defterde" etiketi genişleyip anlam metnini daha çok satıra bölüyor, kart uzuyor).
  - **Doğrulama (15 Kas, editör):** iOS simülatöründe varsayılan ve en büyük sistem yazı boyutunda tooltip sayfayı itmiyor, "Devam" görünür kalıyor (görüntüler `raporlar/ekran_2026-11-15/1d_*`). Küçük ekran yalnız otomatik testle doğrulandı; Android cihazda denenmedi.
- **[Mehmet onayladı, 15 Kas; bekleme anı düzeltildi; `main`'e alınması ekran doğrulamasını bekliyor]** **Onboarding'den ilk okumaya geçiş: taslak hazır, Mehmet'in onayını bekliyor (15 Kas)** — son ekran seçilen hikâyeyi gösteriyor, "İlk hikâyeni oku" okuyucuyu doğrudan açıyor. Flutter dalı `feat/onboarding-first-story` (yerel, `main`'e girmedi). Üç karar noktası ve görüntüler: `raporlar/2026-11-15_editor_bolum1.md` → 1a.
- **Analitik eksikleri kodda kapandı, sürüm bekliyor (15 Kas)** — `daily_quiz_started`, `practice_quiz_started`, `audio_listened`; `word_lookup`'a metin kimliği, seviye ve kelime sayısı. Flutter dalı `feat/editor-bolum1` (yerel). Google Analytics'te özel tanımlar Mehmet tarafından açılacak.
- **Sınav taban sayısı yanlış çıktı (15 Kas, canlı veriyle doğrulandı)** — Firebase "26 bitirenden 18'i okumaya başlamadı" diyordu; uygulamanın kendi kayıtlarında onboarding'i bitiren müşterilerin %81–85'i okumaya başlıyor (11–15 Kas: 29/34; 29 Eki–10 Kas: 92/114; olaysız 19 müşteri en kötü durumda sayılırsa %72). Kriz toplantısının 1. kararının hedefi ("oranı ikiye katla") yeniden yazılmalı; 29 Kasım'da sayı uygulamanın kendi kayıtlarından okunmalı. Ayrıntı: `raporlar/2026-11-15_editor_bolum1_ek.md`.
- **[Kodda düzeltildi, Android emülatöründe doğrulandı; iOS doğrulaması ve `main` bekliyor]** **En büyük sistem yazı boyutunda ana sayfa ve okuyucu bozuluyor (15 Kas)** — kart ekranın altına düşüyor, sekme etiketleri kesiliyor; okuyucuda 4 sayfalık metin 43 sayfa oluyor. Bölüm 3'ün (Dieter Koç) işi; görüntüler `raporlar/ekran_2026-11-15/yan_*`.
- **Geliştirme Mac'inin diski (15 Kas)** — yer açıldı (yaklaşık 16 GB boş). Yan etki: iOS 26.1 simülatör platformu yanlışlıkla silindi, yeniden indiriliyor; indirme bitene kadar iOS derlemesi çalışmaz.
- **iOS'ta iptal edilen deneme (15 Kas, canlı veri)** — kullanıcı hesabı açıldıktan 35 sn sonra, hiçbir şey okumadan denemeyi başlatmış; bir daha uygulamayı açmamış; son gün yenilemeyi kapatmış.
- **Veriden çıkan, sahibi belli olmayan üç iş (15 Kas)** — yeni müşterilerin ~%76'sına ilk iki dakikada Premium şeridi kaydı düşüyor; Apple/Google abonelik bildirimleri sunucuda hiç kaydedilmemiş; onboarding'i yarıda bırakanları sayan sayaç hesap açılmadan önceki ekranları saymıyor. Ayrıntı ek raporda (V8, V9, V12).
- **İçerik incelemesi yapıldı (15 Kas, Bölüm 2)** — kelime anlamı 50 örnekten 11'inde yanlış ve hatalar en çok bakılan kelimelerde; iki ücretsiz metin etiketinden bir seviye zor; başlıklar, açıklamalar, quizler iyi; ses dinlenemedi. Sıradaki iş: 11 kelime anlamının elle düzeltilmesi. Rapor: `raporlar/2026-11-15_paul_ulus_icerik_incelemesi.md`.
- **Mağaza bildirimleri çalışıyor (15 Kas, kontrol edildi)** — App Store Connect'te adres tanımlı (V2), sunucu Apple ve Google bildirimlerine 200 dönüyor. Boş olan yalnız `WebhookEventLogs` tablosu: sunucu oraya hiç yazmıyor, yönetim panelindeki bildirim listesi bu yüzden boş.
- **Kapalı test kanalı hâlâ etkin (15 Kas)** — eski testçiler mağazada "(Beta)" görüyor, bir kullanıcıda "Yükle" düğmesi çıkmadı. Kanalı duraklatma kararı Mehmet'te.
- **Android'de 15 günde satış yok, iOS'ta var (15 Kas)** — Android satın alma akışı test hesabıyla denenmeli. **Kod incelendi (15 Kas, editör):** kesinleşmiş hata yok, üç risk var (açılışta mağaza bağlantısı kurulamazsa oturum boyunca satın alma başlamıyor; ödeme sonrası doğrulama düşerse Android'de kendiliğinden yeniden denenmiyor; sunucu Play anahtarının varlığını denetlemiyor). Hata kayıtları okunamadı. Adım adım test tarifi: `raporlar/2026-11-15_editor_bolum1.md` → 1c. Test Mehmet'te. **Canlı veri (15 Kas):** Android'de test satın alması çalışıyor (son: 1 Kas); gerçek müşterilerden yalnız 2'si satın almaya basmış, ödeme yapmadan çıkmış (iOS: 10 basan, 4 tamamlayan). Başarısız ödeme kaydı yok; iptal/hata kaydı eksikti, kodda eklendi.
- **[11 Kas'tan beri veri akıyor, bkz. `raporlar/2026-11-15_ilk_analitik_okumasi.md`]** **Firebase Analytics hiç veri toplamıyor (6 Kas, yeni bulgu)** — `push_opened` dahil her şey (screen_view, session_start) son 28 günde 0. Kod (backend + Flutter) zaten doğru yazılmış; sorun veri akışında. Ayrıntı: `raporlar/2026-11-06_tutma_bulgulari.md`. Bu, debug işi — ekip spesifikasyon üretemez, Mehmet/editör uygulamayı debug modunda çalıştırmalı.
- Kaynak etiketi standardı (Nate Gümüş ↔ Nate Gold, 6 Kas çapraz toplantıda kararlaştırıldı) — **spesifikasyon hazır** (bkz. `raporlar/2026-11-06_kaynak_etiketi_spesifikasyonu.md`), yalnızca Android (Play Referrer), onboarding'e dokunmuyor. Uygulama henüz yapılmadı. iOS tarafı çözümsüz kaldı.
- PMF anketi (Sean Ellis çerçevesi) mevcut kullanıcılara hiç uygulanmadı — checkpoint'in (ortak/hedef.md) 4. maddesi.
- Akşam seri bildirimi kodu (`UsesEveningHour`) **zaten commit'li** (`1c31040`) — varsayıldığı gibi "uncommitted" değilmiş. Derlendiği doğrulanamadı: bu bulut ortamında NuGet erişimi yok (ağ kısıtı), Mehmet'in Mac'inde `dotnet build` ile 2 dakikalık doğrulama bekliyor.
- Gerçek kullanıcı verisi şu an elle (Play Console/App Store Connect'e tek tek bakarak) çekiliyor; sistemli/otomatik toplama henüz yok — Nate Gümüş'ün asıl işi bu.

- **Seslendirme kararı: ElevenLabs'e geçiş (3 Ara, ekibin önceliklendirmesini bekliyor)** — Mehmet'in kör testinde paragraf tek parça üretilen Eric v3, Google'ı geçti (tek dinleyici, hipotez). İkinci kör test 2–3 kişiyle bekleniyor. Seçenekler: Eylül paketi ~45 $, bütün katalog ~299 $. Karar notu: `raporlar/2026-12-03_seslendirme_karar_notu.md`. **Toplantı (3 Ara):** plan şimdi alınmıyor; önce en az 3 dinleyiciyle kör test (7 Ara), eşik geçilirse yalnız Eylül paketi. Tutanak: `raporlar/2026-12-03_seslendirme_toplantisi.md`. **3 Ara akşam:** kör dinlemede Mehmet beş paragrafın 4'ünde ElevenLabs'i seçti; teknik doğrulama v4 turbo'yu öne çıkardı (v3 diyalogda bölünemiyor). Model kararı ekipte (v4 turbo, 3 Ara 01:45; karar notunun sonu), plan ödemesi Mehmet'te.

~~Lansman reeli/carousel'inin gerçekten yayınlanıp yayınlanmadığı teyit edilmeli~~ — çözüldü (6 Kas, bkz. raporlar/2026-11-06_lansman_incelemesi.md).
~~Sayısal hedef yok~~ — çözüldü (6 Kas, checkpoint olarak ortak/hedef.md'de).

## Güncelleme günlüğü
- 2026-10-29: Dosya oluşturuldu, mevcut bilgiler Mehmet'in önceki konuşmalarından derlendi.
- 2026-11-06: Uygulama canlı — Android ve iOS yayında. Fiyatlandırma, leaderboard kaldırma, yaş sınırı düzeltmesi işlendi. Pazarlamanın Instagram ekibiyle ortak yürütüleceği not edildi.
- 2026-11-06: Ekibin çalışma şekli netleştirildi — ekip kod yazmaz, ihtiyaç/tasarım/gerekçe tanımlar; kod editörde yazılır.
- 2026-11-15: Editör Bölüm 1 raporu işlendi (`raporlar/2026-11-15_editor_bolum1.md`): tooltip doğrulandı, ilk okumaya geçiş taslağı onay bekliyor, analitik eksikleri kodda, Android satın alma test tarifi hazır.
- 2026-11-15 (öğleden sonra): Editör ek raporu işlendi (`raporlar/2026-11-15_editor_bolum1_ek.md`): canlı veriyle taban sayı, Android satın alma ve iOS denemesi netleşti.
- 2026-11-15 (akşamüstü): Mehmet bu turdaki kararları ekibe bıraktı; kararlar ek raporda ("Ekip kararları"). Android emülatöründe tooltip, yeni son ekran ve yazı tavanı doğrulandı.
- 2026-11-15 (akşam): Bölüm 2 raporu işlendi; mağaza bildirimleri kontrol edildi (çalışıyor); Premium şeridi ve onboarding sayacı kodda düzeltildi (yerel dal).
- 2026-11-15 (gece): Bölüm 3 aşama 1 raporu işlendi (`raporlar/2026-11-15_dieter_koc_arayuz_taramasi.md`): iki platform, iki koşul, 16 bulgu; üç engelleyici düzeltilip cihazda doğrulandı, 13 bulgu için iş listesi onay bekliyor. Flutter dalı yerelde `main`e birleştirildi (1071 test geçti), gönderilmedi; yayın kararı Mehmet’te.
- 2026-11-16: Web işleri canlıda (etkileşimli ana sayfa, panel tema ve telefon katmanı). Kalıp motoru ve sözlük işleri canlıda: motor dalı birleştirildi, kalıp türü migration'ı uygulandı, bekleyen veri betikleri uygulandı (bozuk kayıtlar, tek kelime temizliği, Tomris incelemesi 379 madde, 23 ayrılabilir kalıp, 828 kalıp türü), sözlük parti 2 (2.726 kelime). İçerik incelemesinin "11 yanlış anlam" bulgusunun 10'u yanlış alarmdı (rapordaki düzeltmeye bakın). Flutter main GitHub'a gönderildi; yeni sürüm diğer geliştirmelerle birlikte çıkacak. Mağaza görselleri yenileniyor.

- 2026-11-16 (gece): "Neden kalmıyorlar" canlı veritabanından okundu (`raporlar/2026-11-16_neden_kalmiyorlar.md`, 191 müşteri): ertesi gün dönüş 36/185, yedinci gün 3/126; kayıp ilk metnin içinde; ilk gün bir metni bitirenler belirgin daha çok dönüyor; A2 ve B1 seçenlerin ilk metni ("Why Penguins Can't Fly") 63 okurda 23 kez bitmiş; bildirim izni ve ulaşması ölçülemiyor (alanlar boş). Akış ve bildirim incelemesi yazıldı (`raporlar/2026-11-16_don_normal_akis_ve_bildirim_incelemesi.md`): 5 akış, 4 bildirim bulgusu, 8 işlik sıra; hepsi Mehmet'in kararını bekliyor. Kodla doğrulanan bir bulgu: bitiş ekranındaki öneri kartı ücretsiz okura kilitli dizi öneriyor (41 kişiye gösterilmiş, 21'i kilide çarpmış).
- 2026-11-16 (gece): Arayüz taraması aşama 2: Mehmet 11. bulguyu ("Planın oluşturuluyor" beklemesi) olduğu gibi bıraktı, kalanları onayladı. Ek kural (Mehmet): içerik sığmıyorsa önce tamamı en fazla %15 küçülür, yine sığmıyorsa kayar; "Devam" küçülmez. Düzeltmeler Flutter `main`e birleştirildi ve GitHub'a gönderildi; yayın kararı Mehmet'te. Son durum görüntüleri: `raporlar/ekran_2026-11-16/` (360 × 640, en büyük yazı). Konu kapandı: o kadar küçük ekranla en büyük yazının birlikte kullanılması nadir.
- 2026-11-16 (akşam): Çeviri motoru geliştirmesi canlıda (backend 91e01b9): "that/like/the way/one of", saat, tireli sayı, sayılı "time", "half", "in order" kuralları; iyelik ekli isimler ("Tom's" → "tam tam (davulu)" hatası) ve başlıkta yanlış özel isim düzeldi; 41 zaman/süre ifadesi sözlüğe eklendi (canlı veritabanına uygulandı, geri alma betiği depoda). Ölçüm: premium doğru %77,5 → %79,9, sınama kümesi %77,4 → %79,4; 287 metnin her kelimesinde ~5.800 düzelen / ~400 bozulan balon (çoğu "that"). Uygulama: balon etiketi kalıp türüne göre (Flutter d5e4343, yeni sürümle çıkacak). Ayrıntı: `raporlar/2026-11-16_motor_gelistirme_sonuc.md`. Sıradaki: bağlama göre elle düzeltme turu; birleşik isim listesi (52) Mehmet'in onayında.
- 2026-12-03: Seslendirme karar notu eklendi (`raporlar/2026-12-03_seslendirme_karar_notu.md`): ElevenLabs kör test sonuçları, maliyet seçenekleri, ekipten önceliklendirme isteniyor.
- 2026-12-03: Seslendirme toplantısı yapıldı (`raporlar/2026-12-03_seslendirme_toplantisi.md`): 6 karar, iki şerh.
- 2026-12-16: 52 yayında (Mehmet). Mehmet'in 10 gözlemi toplantıda görüşüldü (`raporlar/2026-12-16_mehmet_gozlemleri_toplantisi.md`). Ekip hatası kayda geçti: 10 Ara'da "kaldığın yer kartı zaten var" denmişti; kart yalnız yolculuk yokken görünüyordu. Tur 4 (bağımsız denetim): deneme sonu ekranı ve H3 unutulmuştu, kuyrukta çelişen maddeler vardı; düzeltildi. Kapsam: sunucu (H1, H2, okurun seçtiği saatte push) → 53 "satış anı ve devam yolu" → 54 "ödül ve okur sesi". Kural değişiklikleri: README madde 9 (okurun seçtiği saat), `butun_plan.md` ücretsiz yol kuralı.

- **Gündem (metin kalite kontrolü bitince):** ilk metinleri ve başlangıç yolculuklarını kolaylaştırma, ilk metinde "öğrendim, başardım" hissi (Mehmet, 10 Ara 01:21). Girdi: `raporlar/2026-12-10_kullanici_kayip_noktalari.md` §3 (ilk durakların bitirme oranı %54–59, en iyiler %72–84) ve kuyruk 45.1 sayfa bazlı bırakma.

- **Kural (Mehmet, 10 Ara 2026):** iptal eden ya da bırakan kullanıcıya indirimli geri dönüş teklifi yok; tam fiyatla alana haksızlık olur, iptali taktiğe çevirir.

- **Gündem (metin kontrolü bitince):** 10 Ara içerik siparişinin (v2) yeni metinlerinin başlangıç ve köprü yolculuklarına yerleştirilmesi.
- 2026-12-16 (01:15): Adım adım plan (`raporlar/2026-12-16_adim_adim_plan.md`): aynı anda tek adım, her adımda dört kapı. Sıra: 1. durak ücretsiz (sunucu) → kaldığın yerden devam (53) → kutlama anları (54) → satış anı (55). Bulunan nedenler: Keşfet'teki devam rafı, 2000 karakter/sayfa varsayımı yüzünden kısa metinlerde hiç görünmüyor; alevin görünmemesinin nedeni henüz kanıtlanmadı.
