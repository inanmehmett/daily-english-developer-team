# Profil resmi: bağ kurma fikri (11 Ara 2026)

**İsteyen:** Mehmet, 16:17. "Profil resmi kullanıcıyla bağ kurmak için iyi bir yol olabilir. Şu an hiçbir kullanıcı profil resmi eklemedi, bu soğuk bir görüntü. Apple ve Google ile girenlerin resimlerini otomatik kullanabiliriz. Diğerleri için ekranda profil resmi seçtirebiliriz."
**Masada:** Don (akış), Dieter (arayüz), BJ (davranış), Kent (geliştirme), Nassim.

## Koddan ve veriden
**Bugün var olan:**
- Profilde avatara dokununca galeriden fotoğraf yükleniyor (`profile_page.dart:1059`, sunucu `UserProfileController.cs:389`, 512 px).
- Resim yoksa adın baş harfi gösteriliyor.
- Ana sayfa başlığında da avatar var, ilerleme halkasının içinde.

**Kullanıcıların giriş türleri** (726 müşteri hesabı):
| Tür | Hesap |
|---|---|
| Misafir olarak başlayan (`implicit_anonymous`) | 708 |
| Doğrudan Apple ile | 7 |
| Doğrudan Google ile | 10 |
| Kayıt formu | 1 |
| Sonradan hesabını bağlayan (misafir değil) | 88 |
| Misafir kalan | 638 (%88) |

- 635 hesapta gerçek bir ad var (onboarding'de soruluyor).
- Kaç kişinin resim yüklediği panelde görünmüyor; editör sayacak (62.1).

## Değerlendirme (tur 1)
1. **Apple ve Google'dan otomatik resim (Kent).**
   - Google girişi profil fotoğrafının adresini veriyor; bunu almak kolay ve kullanıcıyı uğraştırmaz.
   - **Apple ile girişte profil fotoğrafı yok.** Apple yalnız ad ve e-posta paylaşıyor; Apple kullanıcısına bu yoldan resim gelmez.
   - Kullanıcıların %88'i misafir, hiçbir hesaba bağlı değil.
   - **Sonuç:** Google kısmı yapılsın, ucuz. Ama bu yol kullanıcıların küçük bir kısmına dokunuyor, soğuk görüntüyü tek başına çözmez.
2. **Hazır avatar seçtirme (Don, Dieter): asıl çözüm bu.**
   - Kasım'da Mehmet hazır avatarları 1.0.4'ten sonraki sürüme bırakmıştı; zamanı geldi.
   - Fotoğraf yüklemek çoğu kişi için zahmetli ve mahrem. Hazır avatar iki dokunuşluk iş.
   - **Tasarım (Dieter):** kapakların "sessiz sahne" diliyle uyumlu 16 resimli avatar. İnsan yüzü değil: kitap okuyan hayvanlar ve nesne karakterleri (kedi gözlüklü, baykuş, tilki, kirpi, çaydanlık, fincan…).
     - Gerekçe: yapay zekâ yüzleri bozulabiliyor; insan avatarında cinsiyet, yaş ve ten rengi seçimi gerekiyor.
     - Hayvan herkesin olur ve sıcak durur.
   - Seçilen avatar ana sayfada, profilde, haftalık raporda ve paylaşım kartında görünür.
3. **Ne zaman sorulacak (BJ, Don).**
   - Onboarding'e ekran eklenmez (Mehmet'in kuralı).
   - **Seçilen an: ikinci günün ilk açılışı.** Ana sayfada tek seferlik bir kart: "Kendine bir okuma arkadaşı seç." İlk gün metne odaklanılıyor; ikinci gün gelen, bağ kurmaya hazır olandır.
   - Kişi kendi seçtiği şeye daha çok bağlanır (IKEA etkisi). Avatar seçmek küçük bir sahiplik adımı.
   - Ayrıca her zaman: avatara dokununca avatar seçimi ya da galeriden fotoğraf.
4. **Varsayılan (Dieter).** Hiç seçmeyene baş harf yerine adının harfiyle eşleşen hazır bir avatar otomatik atanır. Herkesin ilk günden bir yüzü olur; soğuk görüntü kalkar. Kişi istediği zaman değiştirir.

## Tur 2, itirazlar
- **Nassim:** "Avatar tutmayı artırır" bir hipotez. Kişi sayısı az. **Kabul:** iddia edilmez, ölçülür. Avatar seçenlerin 7. gün dönüşü seçmeyenlerle karşılaştırılır. Kendi seçen zaten daha bağlı olabilir; neden-sonuç değil, işaret.
- **Kent:** Google fotoğraf adresi kalıcı değil, süresi dolabiliyor. **Kabul:** fotoğraf ilk girişte sunucuya kopyalanır (mevcut 512 px yükleme yolu), adres saklanmaz.
- **Nassim:** sürüm 51'in kesme günü 13 Ara, iş dolu. **Kabul:** sürüm 52'ye. Avatar çizimleri o zamana kadar hazırlanır.
- **Dieter:** otomatik atanan avatar kişinin seçtiği gibi algılanmasın. **Kabul:** otomatik atananın köşesinde küçük bir "değiştir" işareti; ikinci gün kartı yine çıkar.

## Kararlar
1. **Sürüm 52 kapsamı:**
   - 16 hazır avatar;
   - otomatik varsayılan avatar;
   - ikinci gün kartı;
   - avatar seçim ekranı (galeri seçeneğiyle);
   - Google fotoğrafının sunucuya kopyalanması.
2. **Avatar çizimleri:** Leonardo'da, kapak ailesiyle aynı stilde. 16 avatar için 4 üretim (128 jeton) ve gerekirse ek üretim. Önce Dieter 16'lık listeyi ve stil istemini yazar; deneme üretimi ekipte değerlendirilir.
3. **Ölçü:** avatar seçen payı; seçen ve seçmeyenin 7. gün dönüşü (karşılaştırma, nedensellik değil).

## Tur 3: Mehmet'in fikri, baş harfine göre sıcak bir hayvan figürü (11 Ara 16:21)
"Mesela A harfiyse ona göre bir hayvan figürü, gözlük ya da kitap gibi nesneler."

**Ekip benimsedi. Önceki 16'lık serbest set yerine harf seti.**
**Neden daha iyi (BJ, Don):**
- Kişiye ilk günden, hiçbir şey yapmadan **kendine ait** bir avatar verir. Adının harfi ve hayvanı onu tanıyan bir şey gibi durur.
- "Rastgele avatar" ile "benim avatarım" arasındaki fark bu.
- İkinci gün kartı da bir hikâyeye döner: "Senin harfin M, okuma arkadaşın Martı. İstersen değiştir."

### Harf → hayvan listesi (tur 1; Türkçe adın baş harfi)
| Harf | Hayvan | Harf | Hayvan | Harf | Hayvan |
|---|---|---|---|---|---|
| A | Arı | I | Istakoz | R | Rakun |
| B | Baykuş | İ | İspinoz | S | Sincap |
| C | Ceylan | J | Jaguar | Ş | Şahin |
| Ç | Çita | K | Kedi | T | Tilki |
| D | Dinozor | L | Leylek | U | Uğur böceği |
| E | Ejderha (sevimli) | M | Martı | Ü | Üveyik |
| F | Fil | N | Narval | V | Vaşak |
| G | Geyik | O | Oklu kirpi | Y | Yunus |
| H | Hamster | Ö | Ördek | Z | Zürafa |
| | | P | Penguen | Diğer (Q, W, X, rakam, boş ad) | Kitap kurdu |

Ğ ile başlayan ad yok. Ad yabancı harfle başlıyorsa "Kitap kurdu" atanır; uygulamanın maskotu olmaya da aday.

**Bilerek dışarıda bırakılanlar (Tomris, Nassim):** Türkçede kişiye söylenince hakaret ya da alay gibi duran hayvanlar listede yok: ayı, eşek, domuz, inek (argoda "çok çalışan öğrenci"), keçi, karga, öküz, şempanze, orangutan, yılan. Her hayvan sevimli, saygın ya da şirin olmalı.

### Görünüm (Dieter)
- Her hayvan aynı aileden: kapakların resim dili, yuvarlak çerçeve, sıcak düz zemin.
- Her birinde bir okuma nesnesi: gözlük, açık kitap, ince bel bardakta çay, atkı. 29 ayrı karakter, tek bir dünya.
- **Harf resme yazdırılmaz:** yapay zekâ harfleri bozuyor. Harf uygulamada koddan, avatarın köşesinde küçük ve net bir rozet olarak çizilir. Kişi "benim harfim" diye görür.
- Yüz ifadesi sakin ve dostça; abartılı gülüş yok.

### Tur 2, itirazlar
- **Nassim:** biri hayvanını sevmeyebilir ("ben martı değilim"). **Kabul:** otomatik avatar yalnız başlangıç. Seçim ekranında 30 avatarın hepsi açık, herkes istediğini seçer. Seçenlerin ne kadarının harfini değiştirdiği ölçülür.
- **Tomris:** Üveyik ve Narval az bilinen kelimeler. **Kabul:** avatarın altında adı yazar ("Narval"); yeni bir kelime öğrenmek de uygulamanın ruhuna uygun. İngilizce adı da yanında gösterilsin (Narwhal); İngilizce öğrenen için küçük bir hediye.
- **Kent:** ad değişirse avatar değişmez. Otomatik atama yalnız ilk kez yapılır, kişinin seçimi asla ezilmez.
- **Dieter:** 30 karakteri tutarlı üretmek zor. **Kabul:** önce 4 harflik deneme (A Arı, K Kedi, M Martı, T Tilki). Aile tutarlıysa kalan 26 üretilir.

### Maliyet
Deneme 4 harf × 1 üretim (4 varyant) = 128 jeton. Tümü yaklaşık 30 üretim ≈ 960 jeton (kalan 18.011). Yeniden üretimler dahil ~1.200.

**Karar:** sürüm 52, kuyruk 63'e işlendi. Deneme üretimi Mehmet'in "üret" demesiyle.

## Tur 4: Mehmet'in düzeltmesi (11 Ara 16:22)
"Her harf için olmasına gerek yok. Hayvan adının harfle uyumlu olmasına da gerek yok. Hayvanlar bütün harflere uyarlanabilir."

**Yeni model: küçük bir hayvan ailesi ve kişinin harfi.**
- **Aile 10 hayvan:** Baykuş, Kedi, Tilki, Martı, Penguen, Sincap, Rakun, Kirpi, Fil, Ördek. Hepsi kitap, gözlük, çay bardağı ya da atkıyla, aynı resim dilinde.
- **Kişiselliği harf taşır:** adın baş harfi, avatarın üstünde koddan çizilen net bir rozet. Hayvan herkesin olabilir; "M" harfiyle kişinin kendisi olur.
- **Atama:** adın baş harfinden hesaplanır (harf sırası mod 10). Aynı kişi her açılışta aynı hayvanı görür. Arkadaşlar arasında da farklı hayvanlar çıkar.
- **İkinci gün kartı:** "Bu senin okuma arkadaşın. İstersen değiştir."
- **Seçim ekranı:** 10 hayvan ve galeri. Her hayvanın altında Türkçe ve İngilizce adı.

**Neden daha iyi (Dieter, Nassim):**
- 10 karakter 30'dan çok daha tutarlı üretilir.
- Ucuz: deneme 4 hayvan 128 jeton, tamamı yaklaşık 3 üretim ve yeniden üretimler, ~300–400 jeton.
- "Hangi harfe hangi hayvan" gibi tuhaf eşleşmeler (Istakoz, Üveyik) ortadan kalkar.
- Hakaret listesi kuralı aynen geçerli.

## Tur 5 (11 Ara 16:34): "10 hayvan fazla, 6 ya da 8"
**Ekip kararı: 6.** Baykuş, Kedi, Tilki, Martı, Penguen, Sincap.
**Gerekçe:**
- Kişiselliği harf taşıyor; hayvan sayısı çoğalınca kalite ve tutarlılık düşüyor, katkısı azalıyor.
- 6 karakter tek bir ailede en sıkı tutulur.
- Seçim ekranı tek bakışta 2×3 sığar.

**Çıkarılanlar:**
- Rakun: maske, "hırsız" çağrışımı.
- Kirpi: dikenli, mesafeli.
- Fil, Ördek: aileye en zayıf oturanlar.

**Atama:** baş harfin sırası mod 6.
**Maliyet:** deneme 4 hayvan 128 jeton, tamamı ~200–300 jeton.

## 63.1 Ölçüm (editör, 11 Ara gece; canlı, salt okuma)
| | Hesap | Resmi olan |
|---|---|---|
| Müşteri hesabı (toplam) | 735 | 16 |
| Misafir olmayan müşteri | 89 | 16 |
| · Google | 28 | 14 |
| · e-posta | 38 | 2 (kendisi yükledi, `audio.getdailyenglish.com`) |
| · Apple | 23 | 0 |
- Misafir hesapların hiçbirinde resim yok; resim yalnız giriş yapmış hesaplarda.
- **Google fotoğrafı bugün:** adres doğrudan `UserProfiles.ProfilePictureUrl`'e yazılıyor (`lh3.googleusercontent.com`, 14 hesap); kopyalanmıyor (`AuthorizationController.cs` ~1590 ve ~1789).
- **Hata adayı:** var olan kullanıcı Google ile her girişte adres Google'ınkiyle **değiştiriliyor** (~1789–1795: "farklıysa güncelle"). Kişi galeriden resim yüklemiş olsa bile bir sonraki Google girişinde Google fotoğrafı onun üstüne yazılır. 63.2'deki "kişinin seçimi asla ezilmez" kuralı için bu satır da değişmeli (yalnız boşsa yaz).
- Apple girişi resim vermiyor (`pictureUrl: null`), 23 hesabın hiçbirinde resim yok: harf avatarının asıl kitlesi Apple ve e-posta (61 hesap) ile misafirler.

## Avatar denemesi (11 Ara 23:40; Mehmet: "sürüm gecikebilir, hemen yapalım, avatar denemesi için üret")
Leonardo: Phoenix 1.0, Illustration, Quality, 1:1 (1024), 4 varyant, prompt geliştirme kapalı; 4 üretim, 128 jeton (18.011 → 17.883). Kontak: `veri_2026-12-11_avatar/deneme_kontak.png` (altta 56 px daire önizleme).
İstem: "soft gouache children's book illustration, portrait avatar of a friendly {animal} as a reading companion, head and shoulders, facing the viewer, calm gentle expression, holding a small open book, simple bold rounded shapes that stay clear at very small size, subtle gouache brush texture, warm palette of cream, soft orange and terracotta with one deep teal accent, plain flat warm cream background, centered with generous empty margin around the head for a circle crop". Olumsuz: text, letters, words, numbers, logo, watermark, frame, border, busy background, scenery, multiple animals, human, photorealistic, 3d render, glossy, cartoon mascot, anime, sticker outline, cropped head.
**Ekip (Dieter, BJ, Nassim):** Aile tutarlı (aynı fırça, aynı krem/turuncu/petrol üçlüsü, hepsi kitap tutuyor). Seçim: **Baykuş 2, Kedi 2, Tilki 1, Martı 3**.
- Elenen: Kedi 3 (kuyruk ve yaprak, kalabalık), Baykuş 4 (petrol kulak tüyü, yabancı), Martı 1/2/4 (insan eli gibi parmaklar; martı 3 kanatla tutuyor).
- Sorun (Dieter): 56 px dairede gövde ve kitap baskın, yüz küçük. Uygulamada daire kırpımı yüzü merkeze alacak şekilde ~%140 yakın (üst %65) yapılır; kalan iki hayvanda istem "head and upper chest only, face fills most of the frame" olur, seçilen dördü de gerekirse bu istemle bir tur daha.
- Sıradaki: Penguen ve Sincap (64 jeton) Mehmet aileyi onaylayınca.

## Harf arkada (Mehmet 11 Ara 23:44: "isimlerinin baş harfi arkada falan görünse")
Taslak: `veri_2026-12-11_avatar/harf_arkada.png` (deneme çizimlerinden kesilmiş hayvan; kesim kaba, son hâl değil).
- **Kurgu (kodla, kişi başına çizim yok):** daire zemin (4 sıcak tondan biri) → arkada büyük baş harf (Lora 700, zeminin koyu tonu, dairenin üst yarısında, yüksekliğin ~%78'i) → önde dekupe hayvan, başı dairenin ortasında, harfin alt kısmını örter; üstü ve yanları okunur.
- 56 pt'de harf okunuyor (M, E, K, A denendi). Hayvanın başı harfin önünde: "benim harfim, benim hayvanım".
- **Görsel şartı:** hayvanlar **şeffaf arka planla** (PNG, alfa) üretilmeli ya da temiz dekupe edilmeli; şimdiki deneme çizimlerinde krem zemin ve daire var. Kalan üretimler Leonardo'nun şeffaf arka plan seçeneğiyle; seçilen dördü yeniden üretilir ya da dekupe edilir (kedi bıyıklarında kalıntı var).
- Zemin tonu: harfe göre sabit (mod 4), kişi değiştirebilir. Harf, adın ilk harfi; ad yoksa harfsiz (yalnız hayvan).
- Türkçe harfler (Ç, Ğ, İ, Ö, Ş, Ü) Lora'da var; İ'nin noktası dairenin içinde kalmalı (test).
- Köşe rozeti fikri bunun yerine geçer.

**Tur 2 (Mehmet 12 Ara 00:05: "Harf tam olarak arkada olsun, üstte kalmasın. Hafif daha az belirgin olsun.")** — GEÇERLİ: `veri_2026-12-11_avatar/harf_arkada_v2.png`. Harf dairenin tam ortasında (dikey merkez %52), yüksekliğin ~%92'si; rengi zemin ile koyu ton arasında %45 (soluk); hayvan önünde, harfin kenarları iki yandan ve üstten görünür.

## KARAR (Mehmet 12 Ara 00:07: "tamam, anlaşıldı, bu kurala göre uygula") — harf YOK
- Avatarda baş harf kullanılmaz (küçük boyda okunmuyor, adı yanında zaten yazıyor, odağı bölüyor, adsız hesap sorunu). "Harf arkada" taslakları geçmiş kaydıdır.
- Kişiselleştirme üç yoldan: **kendi seçtiği hayvan** (6), **kendi seçtiği zemin rengi** (4 sıcak ton: şeftali #FFDEB4, açık petrol #D2E8E2, gül kurusu #F5D4C4, krem #EEE2CB), **okudukça kazanılan eşyalar** (sürüm 52; deneme ayrıca).
- Otomatik atama: hayvan ve renk ilk açılışta hesaptan (kullanıcı kimliğinin karması mod 6 / mod 4; ad gerekmez), kişi değiştirince bir daha ezilmez.
- Görseller şeffaf arka planla üretilir; daire ve renk kodla çizilir, hayvan önde, yüz dairenin ortasında (yakın kırpım).

## Altı avatar seçildi (12 Ara 00:20)
Ek üretim: 6 hayvan, yakın kadraj istemiyle (192 jeton; kalan ~17.690). Phoenix "daire yok" olumsuzunu yer yer dinlemedi; yakın kadraj da tam oturmadı. Seçim: ilk turdan **Baykuş 2, Kedi 2, Tilki 1, Martı 3**; ikinci turdan **Penguen 1, Sincap 3**. Önizleme: `veri_2026-12-11_avatar/alti_avatar.png` (harfsiz, 4 zemin rengi, 56 pt dahil).
**Asıl dosyalar (Leonardo, 1024 px; editör indirip işler):**
- baykus: generations/1f1f5a25-b7db-6c70-a440-69e0907473e9/…portrait_av-1.jpg
- kedi: generations/1f1f5a26-0137-6130-b160-2ac711f5d15f/…portrait_av-1.jpg
- tilki: generations/1f1f5a26-4f1e-6ec0-9755-07944180d1a1/…portrait_av-0.jpg
- marti: generations/1f1f5a26-75b4-6da0-b434-782c71c80d61/…portrait_av-2.jpg
- penguen: generations/1f1f5a70-bfb5-6400-85e8-6d77e8fa89d7/…portrait_av-0.jpg
- sincap: generations/1f1f5a6f-d46a-6e00-8042-2a8948ba42b1/…portrait_av-2.jpg
(Hepsi `https://cdn.leonardo.ai/users/dca886b9-387f-4b07-b91f-b7e9dbfd1e14/` altında; dosya adı `phoenix-v1.0_a_stunning_illustration_of_soft_gouache_children_s_book_illustration_portrait_av-{n}.jpg`.)
**İşleme:** arka plan temizlenir (şeffaf PNG; önizlemedeki kaba kesimde penguenin arkasındaki turuncu yay ve kedinin bıyık çevresi kalmış, son hâlde olmamalı), 512 px kare, yüz merkeze yakın; `assets/avatars/{baykus,kedi,tilki,marti,penguen,sincap}.png` (@2x/@3x gerekmez, 512 yeter). Zemin dairesi ve renk kodla.

## Eşyalar (Mehmet 12 Ara 00:33: "gözlük, atkı, çay eşyalarını da yap")
Yöntem: eşyalar ayrı nesne olarak aynı stilde üretildi (3 üretim, 96 jeton) ve hayvanın üstüne kodla yerleştirildi; hayvan değişmez, her eşya 6 hayvana uyar. Önizleme `veri_2026-12-11_avatar/esyalar.png`.
- **Gözlük:** iyi oturuyor; 56 pt'de seçiliyor. Hayvan başına göz ortası ve göz arası ölçüsüyle yerleşir (tablo kodda).
- **Çay:** sağ altta küçük fincan; 56 pt'de seçiliyor ama küçük. Türk ince belli bardağı istendi, model kulplu fincan çizdi; gerekirse yeniden.
- **Atkı: olmadı.** Düz bir nesne olarak boyna yapıştırılınca halka gibi duruyor, ağzı ve kitabı kapatıyor. Atkı boynu sarmalı; bu da hayvan başına ayrı çizim demek (tutarlılık riski).
- Öneri (Dieter): atkı yerine **bere** (aynı çizgili örgü), başın üstüne oturur, gözlük gibi yerleşir. Mehmet'e soruldu.

## Eşyalar, tur 2 (12 Ara; Mehmet: "gözlük hayvanlara güzel oturmamış. eşyalar güzel oturmalı.")
Üstüne yapıştırma yöntemi bırakıldı. Yeni yöntem: Leonardo **Image to Image, güç MID**. Referans hayvanın kendisi; istemde "same X, same pose, same colors" var. Eşya hayvanla birlikte çiziliyor, burna ya da gagaya oturuyor.
Eşyalar **üst üste** ekleniyor (1. aşama gözlük, 2. aşama gözlük + atkı). Gerekçe: kazanılan eşyalar birikir. Kombinasyon patlaması olmaz (6 hayvan × aşama sayısı).
- **Gözlük: 6/6 oldu.** 56 pt'de seçiliyor. Seçilenler: baykuş 1, kedi 2, tilki 4, martı 4, penguen 3, sincap 4.
- **Atkı: 6/6 oldu, gözlüklü görselin üstüne eklendi.** Seçilenler: baykuş 3, kedi 2, tilki 4, martı 3, penguen (2. deneme, "chunky", 2), sincap 4.
  - Zayıf: tilkide atkı boncuk kolye gibi duruyor. Penguende atkı ancak ikinci denemede çıktı.
- **Çay: olmadı (3 deneme).**
  - MID'de model yeni nesne eklemiyor (sincap 0/4, penguen 1/4 havada küçük fincan).
  - LOW'da kulplu fincan çıktı, kitabın önüne düştü, yanına başıboş martılar çizildi.
  - Neden: çay giyilen bir eşya değil. Avatarın dar kadrajında yer yok, kitabı tutan elleri de değiştirmek gerekiyor.
- **Bere denemesi (sincap, MID): olmadı.** 1/4'te kulak arasında küçük turuncu bir şey çıktı. Başın üstüne yeni nesne eklemek de MID'de tutmuyor.
- Önizleme: `veri_2026-12-12_esya/gozluk_sheet.png`, `esya_sheet_1-2.png`. Kesitler `gozluk/`, `atki/` (ekran yakalama, 360 px; asıl 1536 px dosyalar Leonardo'da, editör "friendly <hayvan>" + "reading glasses" / "scarf" aramasıyla bulur).
- **3. aşama önerisi (ekip, karar bekliyor):** çay avatarın üstüne değil, yanına konsun, rozet gibi ayrı bir küçük figür olsun. Elimizde aynı stilde tek başına çay bardağı çizimi var (önceki üretim); ince belli bardak için yeniden üretilecek. Alternatif: 3. aşama bir "giyilen" eşya olsun (ör. kitap ayracı, rozet iğnesi). Bunun için Character Reference ile sıfırdan üretim gerekir, MID ile olmuyor.
- Maliyet: bu tur ~690 jeton, kalan ~17.020.

## Eşyalar ne zaman takılır? (Mehmet 12 Ara 01:02 sordu; ekip önerisi, eşikler veriyle kesinleşecek)
Henüz karar yoktu; 170. satırda yalnız "okudukça kazanılan eşyalar (sürüm 52)" yazıyordu.
İlke: yeni bir sayaç kurulmaz, mevcut olaylara bağlanır (İlk Kitap rozeti, K64 seri kilometre taşları, rütbe merdiveni). Eşya okumayla kazanılır, satın alınmaz. **Kazanılan eşya geri alınmaz** (seri bozulsa da atkı kalır; kayıp hissi yok).
| Aşama | Eşya | Tetik (öneri) | Gerekçe |
|---|---|---|---|
| 1 | Gözlük | İlk hikâye bitince (İlk Kitap anı) | Okuyucu oldun; ilk gün hızlı, görünür ödül |
| 2 | Atkı | 7 günlük seri (K64 "bir hafta" anı) | Süreklilik; sıcaklık |
| 3 | Çay (yanında) | 30 günlük seri ya da belirli rütbe | Sadık okur; kararı veri verir |
- Takıldığı an: ilgili kutlama ekranında avatar yeni eşyayla bir kez görünür ("avatarına gözlük takıldı" yazısı yok; görsel söyler). Profil ve seçim ekranında kalıcı.
- Kişi istemezse eşyayı gizleyebilir (seçim ekranında küçük anahtar).
- **Veri işi (editör, 52'den önce):** müşterilerin kaçı 1 hikâye, 7 gün seri, 30 gün seri gördü; 3. aşama eşiği buna göre konur (hedef: aktiflerin ~%10–20'si ulaşabilsin).

### Tur 2 (Mehmet 01:20: "ilk hikâyeden sonra zaten [ödül] var; yolculuk bitince kazanılsın ya da biri erken verilsin")
Ekip kabul ediyor: ilk hikâyede İlk Kitap rozeti zaten var, gözlük onu tekrarlar. **Yeni tetikler yolculuğa bağlı:**
| Aşama | Eşya | Tetik |
|---|---|---|
| 1 | Gözlük | Başlangıç yolculuğu (4 kısa durak, 137–192 kelime) bitince. "Erken" eşya bu: 1–2 günde biter. |
| 2 | Atkı | Köprü yolculuğu bitince |
| 3 | Çay (yanında) | Sonraki yolculuk bitince |
Gerekçe (yolculuk planı v2, canlı veri): A1 başlangıçta başlayan sayısı 83 → 62 → 37 → 18. Kayıp metnin içinde değil, sonraki durağa gelmemekte. Ayrıca başlangıcı bitiren 18 kişiden hiçbiri köprünün ilk metnini açmadı (0/18). Görünür bir hedef tam bu iki kaçağa denk geliyor.
- Yolculuk sayfasında kilitli eşya silik görünür: "4. durakta gözlük". Kazanınca yolculuk bitiş anında avatar eşyayla bir kez görünür.
- Ölçü (taban): durak geçişleri %75 / %60 / %49; başlangıcı bitirme 18/83 (%22); köprüyü açma 0/18. Örneklem küçük; 52'den sonra 4 hafta izlenir. Eşya tek değişken değil (yolculuk metinleri de değişiyor), bu not edilir.
- Geri alınmaz, gizlenebilir kuralları aynı.

### Çay görseli (12 Ara 01:40)
Leonardo yazıyla ince belli bardak çizemedi (8 karenin hepsi kulplu fincan ya da sürahi). Biçim koddan çizildi (`veri_2026-12-12_esya/cay_vektor.png`, `cay_cizim.py`), Leonardo'ya yüklendi, Image to Image MID ile guaj dokusu verildi. Sonuç ince belli, tabaklı, kaşıklı. Avatarın sağ altında, dairenin dışına taşan ayrı figür: `esya_asama3.png` (150 / 72 pt'de görünür, 56 pt'de gizli). ~130 jeton.

## Seçim zorunlu (Mehmet 12 Ara 01:29: "karakter seçimi mecbur olsun. avatar seçimi nerede olacak?")
- **Yer:** ilk hikâye bitince, bitiş/İlk Kitap kutlamasından önce tek ekran. Onboarding'e konmaz: Mehmet'in "onboarding'e yeni ekran ekleme" kuralı ve veri (bırakma ilk sayfada, ortanca 51 sn) buna karşı. Hikâyeyi bitiren kişi değer görmüş, seçim onu kaçırmaz; ilk kazanımla bağ kurar.
- **Biçim:** 6 hayvan 2×3, atla yok, tek dokunuş + "Devam et". Zemin rengi otomatik.
- **Mevcut kullanıcılar:** sürümden sonraki ilk açılışta, ana sayfadan önce bir kez.
- **Hikâye bitirmeyen:** geçici otomatik avatar (kimlikten).
- **Korkuluk:** ilk hikâyeyi bitirip ikinci metni açma oranı düşmesin; taban 51 öncesi ölçülür.
- İkinci gün kartı kaldırıldı.

## Ekip incelemesi (Mehmet 12 Ara 01:33: "ekip tüm işi gözden geçirsin")
Tur 1: bağımsız göz (taslağı görmemiş alt ajan; raporu, kuyruğu, uygulamanın sesini, yolculuk planını ve görselleri okudu) 25 bulgu çıkardı. Tur 2: Don, Dieter, Nate, Nassim, Kent satır satır karar verdi. Kabul edilenler aşağıdaki **SON TANIM**'a işlendi. Önceki bölümlerle çelişirse SON TANIM geçerli.

| # | Bulgu (kısa) | Ciddiyet | Karar |
|---|---|---|---|
| 1 | Çayı tetikleyecek 3. yolculuk yok (plan v2: başlangıç → köprü) | yüksek | Kabul. Aşama = bitirilen **farklı yolculuk sayısı** (seviye fark etmez), en çok 3. A1'de 3. yolculuk A2 başlangıcı. |
| 2 | Otomatik atama iki yerde farklı (harf / kimlik) | yüksek | Kabul. Harf satırı silindi. Atama: kullanıcı kimliğinin SHA-1'i, ilk 4 bayt. Dart `hashCode` yasak. |
| 3 | mod 6 ile mod 4 aynı sayıdan 12/24 çift verir | orta | Kabul. `h mod 24`: hayvan `÷4`, renk `%4`. |
| 4 | `avatar_chosen` alanları harfli tasarımdan kalma | yüksek | Kabul. Yeni alanlar SON TANIM'da. |
| 5 | Fotoğrafı olana zorunlu ekran ne yapar? | yüksek | Kabul. Fotoğrafı olan ekranı görür, üstte "Fotoğrafımla devam et" seçeneği. |
| 6 | Fotoğraflı kullanıcı eşyayı göremez, yolculuk sözü boşa çıkar (söz tutulur) | yüksek | Kabul. Fotoğraflıda eşya satırı gizli. Aşama yine kaydedilir, hayvana geçerse eşyalar görünür. |
| 7 | 51/52 kapsamı çelişiyor | yüksek | Kabul. SON TANIM'da sürüm sütunu. |
| 8 | Zemin rengi nerede seçilir? | orta | Kabul. Seçim ekranında hayvanların altında 4 renk dairesi. |
| 9 | İlk günde ekran yığılması (bitiş + avatar + seri + rozet) | yüksek | Kabul. Avatar ekranı ilk günün tek rozet penceresinin **yerine** geçer: İlk Kitap anı bu ekrandır. Sıra: bitiş → avatar → seri kutlaması. |
| 10 | Korkuluk ölçüsü K64 ve metin değişiklikleriyle karışır; %50 bayrak öner | yüksek | Kısmen. %50 bayrak **yok**: seçim zorunlu (Mehmet). Ekran içi bırakma ölçülür (`avatar_choice_shown` → `avatar_chosen`). Önce-sonra kıyası "nedensel değil" diye işaretlenir. |
| 11 | Açılışta zorunlu ekran bildirim/derin bağlantıyı keser | yüksek | Kabul. Derin bağlantılı açılışta ertelenir; o okuma bitince çıkar. |
| 12 | Hikâye bitirmemiş mevcut kullanıcı için kural belirsiz | orta | Kabul. Tek kural: seçimi olmayan herkese, ilk hikâye bitişi ya da sürüm sonrası ilk düz açılış, **hangisi önce gelirse**, bir kez. |
| 13 | Uygulama kapanırsa / çevrimdışı | orta | Kabul. Seçim yerelde hemen kalıcı, sunucuya kuyrukla gider. Görseller pakette. |
| 14 | Misafir → Google/Apple geçişinde avatar kaybolur | yüksek | Kabul. Hayvan, renk, aşama yeni hesaba "yalnız boşsa yaz" ile kopyalanır. #64 ile aynı PR. |
| 15 | Hesap silinince | orta | Kabul. Alanlar silinir, yeniden kayıt sıfırdan. |
| 16 | Aşama yolculuk adına mı, sayısına mı bağlı? | yüksek | Kabul. Sayı (bkz. 1). Geriye dönük atama aynı kural. |
| 17 | Durak değişince "bitti" ne olur; "4. durakta" sözü kayar | orta | Kabul. Bir kez biten yolculuk bitmiş sayılır (yolculuk kimliğiyle). Silik satırda durak numarası yok. |
| 18 | Uzak sayı vermek sesin 3. kuralına aykırı | orta | Kabul. "Yolun sonunda gözlük". Son 1–2 durakta sayı: "2 durak sonra gözlük". |
| 19 | Aşamalar arası kadraj ve renk kayıyor (kedi krem → turuncu, penguen farklı) | yüksek | Kabul. **0. aşama, 1. aşamanın referans aldığı görselin kendisidir** (alti_avatar'daki değil). Hayvan başına tek kırpım tablosu. Üç aşama yan yana onaylanmadan PR yok. |
| 20 | Arka plan kesimi riski (penguen yayı, martı beyazı, bıyık) | yüksek | Kabul. Kesimler 4 zeminde, 56 ve 150 pt'de kontrol sayfasında. Penguen yayı elle temizlenir. |
| 21 | Tilki atkısı kolye gibi; baykuşta kontrast düşük | orta | Kabul. Tilki ve baykuş atkısı ekip tarafından yeniden üretilir (krem-çizgili, petrol yaka yok). Kabul ölçütü: 72 pt'de 3 kör bakışta ayırt edilir. |
| 22 | Çay küçük boyda görünmez, taşma kırpılır | orta | Kabul. Boy tablosu SON TANIM'da. Çay yalnız ≥72 pt'de, kırpmasız ayrı katmanda. 56 pt'de işaret yok (bilinçli). |
| 23 | Taban örneklemi küçük, etki ayrılamaz | orta | Kabul. Okuma ancak ≥150 yeni okur başlangıca girince. "İşe yaradı" eşiği: başlangıç bitirme %22 → ≥%27. Sonuç nedensel değil diye yazılır. |
| 24 | Gizleme anahtarı her şeyi gizliyor; zorunlu ekranda anlamsız | düşük | Kabul. Anahtar yalnız profilden açılan seçim ekranında. Aşama bazlı ayar şimdilik yok. |
| 25 | Dosya adları tutarsız; PNG boyut | düşük | Kabul. `{hayvan}_{0,1,2}.png` → WebP, 512 px, aynı kaynaktan. |

**Nassim'in şerhi:** 3. aşama (çay) en çok görülen boylarda (liste, 56 pt) görünmüyor. Ödülün değeri profil ekranında. Bu bilerek kabul edildi, veride bakılır.

## SON TANIM (12 Ara 01:50; 63.2–63.5'in yerine geçer)
| Konu | Tanım | Sürüm |
|---|---|---|
| Görseller | 6 hayvan × aşama 0/1/2 (+ ayrı çay). 0 = 1'in referans görseli. WebP 512 px, `assets/avatars/{hayvan}_{0,1,2}.webp`, `cay.webp`. Önce kontrol sayfası (4 zemin × 56/150 pt), ekip onayı. | 51 |
| Geçici avatar | Seçimi olmayana: SHA-1(kullanıcı kimliği) ilk 4 bayt = h; hayvan = (h mod 24) ÷ 4, renk = (h mod 24) % 4. | 51 |
| Zorunlu seçim ekranı | Seçimi olmayan herkese bir kez: ilk hikâye bitişi ya da sürüm sonrası ilk düz açılış (hangisi önce). Derin bağlantıyla açılışta ertelenir. Başlık "Okuma arkadaşını seç"; ilk hikâye bitişinde üstte küçük satır "İlk hikâyeni bitirdin." 6 hayvan 2×3 + altında 4 renk dairesi + "Devam et". Atla yok. **Fotoğrafı olan (galeri ya da Google) bu ekranı hiç görmez, fotoğrafla devam eder** (Mehmet 01:59). Bu ekran ilk günün rozet penceresinin yerine geçer. Sıra: bitiş → seçim → seri kutlaması. | 51 |
| Sonradan değiştirme | Avatara dokununca aynı ekran (atla/kapat var) + galeriden fotoğraf + "Eşyalarım görünsün" anahtarı. | 51 (anahtar 52) |
| Kalıcılık | Yerelde hemen; sunucuya kuyrukla. Misafir → hesap geçişinde kopyalanır (yalnız boşsa). Hesap silinince silinir. | 51 |
| Google fotoğrafı | İlk girişte sunucuya kopyalanır, adres saklanmaz (#64). | 51 |
| Aşama | `AvatarStage` = bitirilen farklı yolculuk sayısı, en çok 3; yalnız artar. Bir kez biten yolculuk bitmiş sayılır. Geriye dönük atama aynı kural, kutlamasız (sayı önce salt okuma ile raporlanır). | alan 51 (kapalı), gösterim 52 |
| Yolculuk sayfası | Fotoğraflı değilse son durağın yanında silik eşya + "Yolun sonunda gözlük"; son 2 durakta "2 durak sonra gözlük". | 52 |
| Kazanma anı | Yolculuk bitişinde avatar yeni hâline 600 ms yumuşak geçiş. Yazı yok. | 52 |
| Boylar | 56 pt (liste, üst çubuk): aşama 0–2, çay yok. 72 pt ve üstü (profil kartı, seçim ekranı): çay, kırpmasız ayrı katmanda, avatar çapının ~%42'si, sağ altta. | 52 |
| Olaylar | `avatar_choice_shown` (yer: ilk_hikaye / acilis / profil), `avatar_chosen` (kaynak: otomatik / zorunlu_ekran / profil / galeri / google / fotografla_devam; hayvan; renk; sure_ms), `avatar_bg_changed`, `avatar_item_earned` (aşama, yolculuk_id), `avatar_items_hidden`. | 51/52 |
| Ölçü | Seçim ekranında bırakma (shown → chosen). İlk hikâye → ikinci metin oranı (taban 51 öncesi). Başlangıç bitirme %22 (18/83) → ≥%27; köprü açma 0/18. Okuma ≥150 yeni okurdan sonra, nedensel değil. | — |
| Ekip işi (PR'dan önce) | Tilki ve baykuş atkısı yeniden; üç aşama yan yana sayfa; kesim kontrol sayfası incelemesi. | — |
- **Ekip işi tamam (01:58):** tilki ve baykuş atkısı yeniden üretildi (kalın örgü, krem; baykuşta petrol çizgi istendi, krem çıktı, turuncu tüy üstünde okunuyor). Seçim: ikisinde de 2. kare. Üç aşama yan yana `veri_2026-12-12_esya/esya_uc_asama.png`. Kör bakış ölçütü (72 pt'de 1 ile 2 ayırt edilir) kontrol sayfasında editörün kesimleriyle tekrar bakılacak. ~64 jeton.

## Fotoğrafa eşya konur mu? (Mehmet 12 Ara 01:59: "fotoğrafımla devam et seçeneği olmaz. Fotoğraf yükleyen her zaman fotoğrafla devam eder. Kendi fotoğrafına eşya konur mu, bunu tartışsın ekip")
**Veri (63.1, salt okuma):** 735 müşterinin 16'sında resim var (%2): Google 14, e-posta 2, Apple 0. Galeriden yükleyen bugün 2 kişi.
**Tur 1**
- **Dieter (arayüz):** Gözlük ve atkı gerçek yüze oturmaz. Hayvanda bile yapıştırma "yapışık" durdu, Mehmet reddetti. Fotoğrafta yüz yeri, açı, ışık her kişide farklı; yüz bulma gerekir. Sonuç ya gülünç olur ya da filtre uygulaması gibi durur. Çay ise yüze değil dairenin yanına konuyor, fotoğrafın yanında da durabilir.
- **Don (UX):** Kişinin kendi yüzü onun kimliği. Sormadan üstüne bir şey çizmek "benim fotoğrafımı bozdular" hissi verir. Ödül iyi hissettirmeli.
- **Steve (ürün):** %2 için yüz algılama ve yerleştirme kurmak yatırıma değmez.
- **Nassim (şüpheci):** Yalnız çayı fotoğrafa vermek üç aşamalı ilerlemeyi bozar: gözlük ve atkıyı kazanan fotoğraflı kişi hiçbir şey görmez, sonra birden çay görür. Ya hep ya hiç.
- **Sean (büyüme):** Eşyayı görmek isteyen fotoğraflı kişi hayvana geçebilir. Bu, eşyanın çekiciliğini ölçmenin de yolu.
**Tur 2 itiraz (Don → Nassim):** Fotoğraflı kişi hiçbir şey görmezse yolculuk bitişinde ödülsüz kalır. Cevap (Nassim, kabul): yolculuk bitişindeki mevcut kutlama ve rozet zaten var; eşya ek ödüldür, eksikliği söz bozmaz, çünkü fotoğraflıya eşya sözü hiç verilmiyor (yolculuk sayfasında satır gizli).
**KARAR (ekip):**
1. Fotoğrafa hiçbir eşya konmaz (çay dahil).
2. Fotoğraflının aşaması yine sayılır ve kaydedilir. Profildeki avatar seçim ekranında hayvanlar kazandığı eşyalarla görünür ("şunu kazanmışsın" yazısı yok, görsel gösterir). Hayvana geçerse eşyalar hemen gelir.
3. Fotoğraflıya yolculuk sayfasında eşya satırı gösterilmez.
4. Ölçü: fotoğraflılardan hayvana geçen sayısı (`avatar_chosen`, kaynak profil, önceki galeri/google). Sayı küçük; yalnız not edilir.
