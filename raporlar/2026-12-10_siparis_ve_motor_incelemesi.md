# İçerik siparişi (10 Ara) ve yazım motoru (Story Engine v3) incelemesi

**İsteyen:** Mehmet, 10 Ara 02:40: "Editör yeni sipariş girdi. Ekip siparişi incelesin. Ardından motoru da incelesin."
**Masada:** Paul Ulus (içerik, toplantı sahibi), Tomris (Türkçe), Max Perkin (adlar), Charles (ölçme), Nate (veri), BJ (davranış), Nassim (şüpheci).
**Okunanlar:**
- `ortak/icerik_siparisi_2026-12-10.md` ve eki;
- `ortak/yazim_motoru/` (Story Engine v3, Seviye Kartları, Öğrenen Okur Katmanı, Kurgu Dışı Playbook'ları);
- ölçüm raporları `2026-12-10_tutunma_olcumleri_45.md`, `2026-12-10_kullanici_kayip_noktalari.md` (düzeltmesiyle);
- `ortak/uygulamanin_sesi.md`.

**Not:** Mehmet "ilk metinleri kolaylaştırma işini metin kontrolü bitince konuşalım" demişti. Sipariş yeni metin üretimidir, var olanları değiştirmez. Üretim haftalar süreceği için sipariş şimdi gidebilir. **Yeni metinlerin yolculuklara yerleşmesi metin kontrolü bitince konuşulur.**

---

## A. Sipariş incelemesi

### Güçlü yanlar (tur 1)
- Kalite ölçütleri motorla aynı yönde: açılış, merak, somut sahne, ders cümlesi yok, sesli okumaya uygunluk, gerçek olayda kaynak.
- Ad ve açıklama kuralları Mehmet'in ölçütleriyle uyumlu: kalıp ad yok, sonu söylemiyor, övgü sözcüğü yok.
- "İlk 5 metni erken gönderin, ölçütü birlikte ayarlayalım" adımı motorun pilot kapısı (§8) ile aynı mantık.

### Sorunlar (tur 2, itirazlar)
1. **Siparişin gerekçesi veriyle desteklenmiyor (Nate, Nassim).**
   - Siparişte "metinler 400–700 kelimeye çıkınca okur bırakıyor" yazıyor; bunun ölçümü yok.
   - Elimizdeki tek sağlam ölçüm şunu söylüyor: bırakanların kaydı olanlarının %75'i **1. sayfada** kalıyor, ortanca 51 saniye okuyor (45.1).
   - Yani ilk kayıp uzunluktan değil açılıştan.
   - **Karar:** gerekçe cümlesi "kısa ve güçlü açılan metinler" diye düzeltilir. Uzunluk iddiası, aşağıdaki ölçüm (C.1) gelene kadar hipotezdir.
2. **Kelime aralıkları motorla çelişiyor (Paul).**
   - Seviye Kartları: A1 kurgu 250–400, kurgu dışı 200–350. Sipariş: başlangıç durakları 120–200, köprü durakları 180–280.
   - **Karar:** sipariş kazanır, ama gerekçeyle. Başlangıç durağı bilinçli bir "ilk kazanç" metnidir; Seviye Kartları'na "başlangıç durağı" istisnası eklenir (B.3).
   - Köprü durakları A1'de 200–300'e çekilir, motorun alt sınırına yaklaşsın.
3. **Örnek ad, siparişin kendi sınırını aşıyor (Tomris, Max).** "Çöp Kamyonu Gelmeyen Köy" 24 karakter, sınır 22. Yazara çelişkili örnek verilmez. **Karar:** örnek çıkar; yerine 22 karakter içinde iki örnek ("Yedek Anahtar", "Son Otobüs").
4. **Motorun çekirdek kuralı siparişte yok (Paul).**
   - Motorun anayasası (§1.9): her metinde biri bir şey **ister**, biri onu **engeller**, bir şey **kaybedilir ya da kazanılır**. Siparişte "merak" ölçütü var, bu üçlü yok.
   - **Karar:** ölçüt 2 "İstek, engel, kazanç" diye yeniden yazılır. Kurgu dışında karşılığı "tek soru, tek cevap" (Kurgu Dışı Anayasa §0.2–0.3).
5. **Dil edinimi destekleri eksik (Charles).** Öğrenen Okur Katmanı'nın üç kuralı siparişte yok:
   - seviye üstü kelime en fazla 3, ve kanca, dönüm noktası ve kapanış cümlesinde hiç yok;
   - yeni kelimenin ilk geçişinde üç destekten biri (eylemle gösterim, yakın eşanlam ya da karşıtlık);
   - kelime tablosundaki her kelime metinde en az 2 kez geçer.
   **Karar:** ölçüt 5'e eklenir. Bunlar bitirmeyi doğrudan etkileyen kurallar.
6. **Quiz sayısı çelişiyor (Paul).** Seviye Kartları A1 ve A2'de 4 soru diyor, sipariş 5. **Karar:** sipariş kazanır (5). Uygulamadaki quiz yapısı 5 soru ve tutarlılık önemli. Seviye Kartları güncellenir (B.4).
7. **Duygu dengesi (BJ).**
   - Motor: her koleksiyona tek duygu, yas en fazla bir koleksiyonda.
   - Mehmet: içerik okura kendini iyi hissettirmeli, ağır dram yok.
   - **Karar:** başlangıç durakları için duygu havuzu muziplik, merak, küçük zafer ve sıcaklık. Yas, ölüm, ayrılık başlangıç ve köprü duraklarında yok.
8. **İlk sayfa (Charles, Nate).** Metinler ortalama 3,0–3,4 sayfa; A1 metinlerde bu, sayfa başına kabaca 80–100 kelime eder (tahmin, C.1'de ölçülecek). Bırakma orada olduğuna göre:
   - kanca ilk 3 cümlede (motor §1.5);
   - kahramanın isteği ilk sayfada (motor §7.1, "ilk 100 kelime").

   Bu, siparişteki en önemli ölçüt olarak **1. sıraya** yazılır.

### Değişmeyenler
İki faz yapısı, ilgi grupları, teslim biçimi, kaynak kuralı, efsane tekrar listesi aynen kalıyor.

---

## B. Motor incelemesi (Story Engine v3, Temmuz 2026)

### Güçlü yanlar
- **Tanı doğru çıktı.** Motorun Temmuz'daki tanısı şuydu: kütüphane "iyi yazılmış ama okuru sayfada tutmuyor", çünkü isteği olan kahraman ve karşı taraf yok. Bugünkü veri de aynı yeri gösteriyor: bırakma ilk sayfada.
- Öğrenen Okur Katmanı (i+1, kelime desteği, geri dönüşüm) dil öğrenme uygulaması için piyasadaki birçok kaynaktan daha sağlam.
- Kurgu dışı anayasası ("ansiklopedi cümlesi yasak", "tek soru", "masa testi") bilgi metinlerinin en sık düştüğü tuzakları kapatıyor.
- Süreklilik defteri dizilerde çelişkiyi önlüyor.

### Eksikler ve güncellemeler (tur 2)
1. **Pilot kapısı eskidi (Charles).**
   - Motor 5 kişilik soğuk okur testi istiyor (§8). Bugün uygulamanın kendi verisi var.
   - **Güncelleme:** pilot ölçüsü uygulama içinden alınır, en az 50 başlatan sonrası:
     - ilk sayfayı geçme oranı (1. sayfadan çıkmayanların payı);
     - bitirme oranı;
     - quiz'e geçme oranı.
   - Kapı: başlangıç durağında bitirme ≥ %80 (bugünkü en iyiler 124 %79–80). Bu ölçü 51. kuyruktaki `reading_exit` olayıyla mümkün.
   - "Hacim üretimi durdurulmuştur" ifadesi güncel değil; kaldırılır, yerine bu kapı yazılır.
2. **Uygulama ekranı motorda yok (Charles).** Motor metni kâğıt gibi düşünüyor. Okur metni sayfa sayfa görüyor; **ilk sayfa** ayrı bir birim. **Ekleme:** §1'e madde 11, "İlk sayfa (≈ilk 90 kelime) kendi başına bir kanca ve bir istek taşır."
3. **"Başlangıç durağı" sınıfı yok (Paul).** **Ekleme:** Seviye Kartları'na yeni sınıf.
   - A1 120–200, A2 150–250, B1 220–350, B2 300–420 kelime.
   - Tekil; tek dönüş; son 50 kelimede değişim.
   - Duygu havuzu: sıcak ve muzip.
4. **Quiz sayısı:** A1 ve A2 için 5'e çıkar (uygulama ile aynı).
5. **Ad ve açıklama kuralları motorda yok (Max, Tomris).** Uygulamadaki ad kuralları Mehmet'in Kasım kararlarında (kartta 22 karakter, yapay zekice ad yok, sonu söyleme yok). **Ekleme:** `Yazım Kılavuzu`na bir "Ad ve açıklama" bölümü, siparişteki kurallarla aynı metin.
6. **Eksik dosyalar (Nassim).** Motorun okuma listesindeki `PACKAGE_FORMAT.md` ve `İçerik Teslim Şablonu.md` yok. Sipariş kendi teslim biçimini tanımladığı için engel değil. Teslim paketlerinde aranacak (editör, C.2).
7. **Bir uyumsuzluk daha (Nassim).**
   - Motorun A1 "uygun türler" listesinde gizem ve efsane yok: slice-of-life, rekabet, yemek, doğa. Sipariş ise A1'de 4 + 6 gizem/efsane istiyor.
   - **Karar:** sipariş kazanır, şartlı. Kısa efsane anlatısı A1'de ima kotası 0 ile yazılabilir. "Gizem ve efsane en çok seçilen ilgi alanı" varsayımı ölçülmedi; C.1'de onboarding ilgi seçimlerinin dağılımı da çıkarılır. Az seçiliyorsa Faz 2'deki A1 gizem adedi (6) düşürülür.
   - Seviye Kartları A1 türlerine "kısa efsane, küçük gizem (ima 0)" eklenir.
   - İlk 5 pilot metinde bu doğrulanır.

---

## C. Kararlar ve işler
1. **Sipariş güncellendi (v2):** A.1–A.8 değişiklikleri `ortak/icerik_siparisi_2026-12-10.md`'ye işlendi. Üstte değişiklik notu var.
2. **Motor güncellemesi:** B.1–B.5 ve B.7, `ortak/yazim_motoru/` içinde ayrı bir ek dosyada ("v3.1 ekleri"). Ana belgeler değiştirilmedi, ek önceliklidir.
3. **Editöre (kuyruk 55, salt okuma):**
   - **C.1:** müşteri hesaplarında metin uzunluğu (kelime) ile bitirme ve 1. sayfayı geçme oranı, seviye bazında. Sunucu tablosundan (`ReadingProgresses`), en az 20 başlatanlı metinler.
   - Ayrıca onboarding'de seçilen ilgi alanlarının dağılımı (`onboarding_completed.interests`).
   - **C.2:** `PACKAGE_FORMAT.md` ve `İçerik Teslim Şablonu.md` teslim paketlerinde var mı?
   - Uzunluk iddiası C.1'e göre doğrulanır ya da düzeltilir.
4. **Yerleştirme:** yeni metinlerin yolculuklara konması, metin kontrolü bitince Mehmet'le konuşulacak gündemde (`ortak/durum.md`).

---

## D. Motorun kalan dosyaları da okundu (10 Ara 02:55)
İlk incelemede okunanlar: Story Engine v3, Seviye Kartları, Öğrenen Okur Katmanı ve Kurgu Dışı Playbook'ları. Sonra şunlar da okundu: Yazım Kılavuzu, Tür Playbook'ları, İlgi Kategorisi Eşlemesi, İlk Deneyim – Keşif.

**Ekibin genel kanaati:** Motor beğenildi. Kurgu tarafında sektör standardında bir yazar odası belgesi; dil öğrenen okur katmanı ondan da iyi. Puanlar (Paul'ün tablosu, 5 üzerinden):

| Belge | Puan | Not |
|---|---|---|
| Anayasa (v3 §1) | 5 | "İstek, engel, bedel" ve "hikâye öğretmez" kuralları okuru tutan çekirdek. |
| Öğrenen Okur Katmanı | 5 | i+1, kelime desteği ve geri dönüşüm. Uygulamanın ders yönünü taşıyor. |
| Kurgu Dışı Playbook'ları | 5 | Ansiklopedi cümlesi yasağı, tek soru kuralı, masa testi. |
| Yazım Kılavuzu | 4 | Somut ve ölçülebilir kotalar. Eksikler: ad ve açıklama bölümü (v3.1 ile eklendi), dil standardı sorusu (aşağıda). |
| Seviye Kartları | 4 | Eksik: başlangıç durağı sınıfı (v3.1 ile eklendi). |
| Tür Playbook'ları | 3 | Dizilere göre yazılmış. "KPI beklentisi" satırları hiç ölçülmedi; ölçülene kadar hipotez. Bu siparişteki tekil kısa metinlere yalnız "akış" kısmı uygulanır. |
| İlgi Kategorisi Eşlemesi | 2 | Temmuz'daki 14 etiket bugünkü uygulamanın kategorileriyle aynı değil (bugün: Daily Life, Mystery, Legends, Survival, Adventure…). Güncellenmeli; sipariş bugünkü listeyi kullanıyor. |
| İlk Deneyim – Keşif | – | Yazım belgesi değil. Eylül'de uygulama kodunun ipucu ve balon keşfi, yanlış klasöre düşmüş. Motor listesinden çıkarıldı (dosya duruyor). |

**Yeni çelişki: dil standardı (Tomris, Paul).**
- Yazım Kılavuzu "British English, istisnasız" diyor: colour, Mrs, £.
- Ses tarafındaki 1 Aralık ilkesi ise "genel Amerikan; İngiltere'de geçen metinlerde İngiliz".
- Yazım bir metnin içinde ya da katalog genelinde karışırsa okur kafası karışır.
- **Karar:** önce katalog sayılacak (kuyruk 55.5): mevcut metinlerin çoğu hangi yazımda? Çoğunluk hangisiyse yeni siparişte o kullanılır, ve İngiltere'de geçen metin her zaman İngiliz yazımıyla yazılır. Sonuç gelene kadar siparişe "yazım standardı: ekip bildirecek" notu konur.

**Kurgu Dışı Anayasa §0.4 kuralı siparişle uyumlu:** gerçek kişi ancak doğrulanabilir olgularla, uydurma diyalog yok.

---

## E. Eksiklerin giderilmesi (Mehmet, 02:46: "Düşük puanları yükseltelim, her puanı mümkünse yükselt.")

| Belge | Önce | Sonra | Ne yapıldı |
|---|---|---|---|
| İlgi Kategorisi Eşlemesi | 2 | 4 | v2: bugünkü 19 etiket, 446 metnin kategori × seviye tablosu, etiketsiz 39 metin, boş Music rafı, A1–A2 ilgi açığı, sipariş gruplarıyla eşleme. 5 olması için onboarding seçim dağılımı (55.2) ve etiket kararı (55.6) gerekiyor. |
| Tür Playbook'ları | 3 | 4 | KPI satırları "hipotez" diye işaretlendi; vekil protokol uygulama verisine bağlandı; tür haritası güncellendi; §8 tekil kısa metin playbook'u yazıldı (kurgu, kısa efsane, küçük gizem, gerçek spor anı). 5 olması için ilk ölçülen sonuçların türlerin altına yazılması gerekiyor (pilot sonrası). |
| Yazım Kılavuzu | 4 | 5 | §9 ad ve açıklama (Mehmet'in Kasım kuralları ve reddettiği örnekler); §10 sesli okuma (cümle uzunluğu, sayılar, simge, parantez, dil sürçtüren diziler); yazım standardı kuralı (çoğunluk sayımı beklemede); mekanik kontrole iki madde. |
| Seviye Kartları | 4 | 5 | Başlangıç ve köprü durağı sınıfları tabloya girdi; quiz 5; A1–A2 türlerine kısa efsane ve küçük gizem; uzunluk ölçümüne bağlantı. |
| Anayasa (Story Engine) | 5 | 5 | §1.11 ilk sayfa ve §8 veriyle pilot kapısı ana belgeye işlendi. |
| Öğrenen Okur / Kurgu Dışı | 5 | 5 | Değişiklik gerekmedi. |

**Dürüst not (Nassim):** 4'ten 5'e geçmeyen iki belgenin eksiği yazıyla kapanmıyor, ölçümle kapanıyor. Puan veri gelince verilecek.
