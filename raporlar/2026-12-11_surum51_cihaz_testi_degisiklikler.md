# Sürüm 51: cihaz testi düzeltmeleri ve Mehmet'in kararları (11 Ara 2026)

**Kaynak:** Mehmet'in 11 Aralık'taki cihaz testi, editör oturumu.
**Kod:** Flutter PR #16, birleşti (`ef514924`, Mehmet'in sözüyle).
**Cihaz:** Mehmet telefonunda denedi. Geri sarma düzeltmesinden sonra sözü: "gayet iyi."
**Görüntüler:** `raporlar/veri_2026-12-11_surum51/`

Ekipten istenen: aşağıdaki değişiklikleri kendi ölçütlerinizle değerlendirin. Sonuna "Ekip değerlendirmesi" bölümü eklenecek.

## 1. Hata düzeltmeleri

Üç hata sürüm 50'de de vardı, yani mağazadaki sürümü de etkiliyor.

| # | Belirti | Sebep | Düzeltme |
|---|---|---|---|
| 1 | Balondaki "Cümleyi çevir"e basınca kart açılıp hemen kapanıyor. | Balon kapanınca sesli okuma devam ediyordu. Kart, ses başka bir cümleye geçince kendini kapatıyor. | Balondan cümle çevirisi açılınca okuma duraklatılmış kalıyor; play ile devam ediyor. |
| 2 | Sesli okuma sürerken uzun basıp çevirince, play okumayı kesildiği yerden sürdürüyor, çevrilen cümleden değil. Ayrıca play'e ilk basış yalnız kartı kapatıyor. | Tek cümle bitince okuma kesildiği cümleye dönüyordu. Kartın kapatma alanı oynatma çubuğunu da kaplıyordu. | Okuma uzun basılan cümlenin ardından sürüyor (Mehmet onayladı). Oynatma çubuğu kapatma alanının dışında. |
| 3 | Kitap bitince ana sayfadaki seri hemen güncellenmiyor. | Bitişten sonraki `/streak` ve `/level` okumaları 5 dakikalık uygulama önbelleğinden geliyordu. | Bu iki okuma artık önbelleği atlıyor. Yeni test eski kodda kırılıyor. |
| 4 | Balon kapanınca okuma "hâlâ bir tık fazla" geri sarıyor (Mehmet). | Devamda 150 ms geriye bakılıp orada okunan kelimenin başına dönülüyordu. 400 canlı klipte 11 bin duraklatma noktası taklit edildi: duraklatmaların %27'sinde duyulan kelimeden önceki kelime de baştan okunuyordu. Ortanca geri dönüş 255 ms, ortanca kelime 160 ms. | Geriye bakma payı 100 ms oldu; önceki kelimeyi tekrar okuma %13'e indi. Mehmet cihazda: "gayet iyi." |

**Yan bulgu (sunucu, zararsız):** `SentenceTranslations.HitCount` 9 Aralık'tan beri artmıyor. Muhtemel yer `ReadingTextData.cs:1784-1794`'teki boş catch. Sürüm sonrasına bırakıldı.

## 2. Kuyruk 62: seri görünümü

Mehmet'in sözü T000'da.

- **(a) Yapıldı.** Ana sayfadaki her zaman açık haftalık seri satırı kalktı. Seri profil kartında ateş simgesi ve "5 günlük seri" yazısıyla duruyor.
  - İlk denemede eski köz motifi turuncu bir nokta gibi göründü; gerçek ateş simgesine geçildi.
  - Seri 0 iken sönük ateş ve "Bugün okursan 1. gün".
- **(b) Kısmen yapıldı.** Mevcut kutlama ekranı (`StreakMilestonePage`) artık seri başladığında ve her arttığında açılıyor. Eskiden yalnız 3. ve 7. günde açılıyordu.
  - Günde en çok bir kez açılıyor.
  - O gün bu oturumda bir okuma ya da quiz yapılmış olmalı. Böylece uygulamayı yeniden kuran biri dünkü serisi için kutlama görmüyor.
  - Başlıklar:
    - 1. gün: "Serin başladı."
    - 3. gün: "Üç gündür her gün buradasın."
    - 7. gün: "Bir haftadır her gün buradasın." ve altında "Haftana bak".
    - Diğer günler: "{n} gündür her gün buradasın."
  - Alt satır: "Yarın da gelirsen {n+1}. gün."
  - **Eksik:** T000(b) "büyük ateş, rozet gösterimi gibi" diyordu. Ekran şu an sakin: büyük sayı, başlık ve haftalık şerit var, ateş ya da rozet yok. Mehmet'e söylendi; rozetli sürüm ekip turundan geçerse eklenecek.
- **Seri başlat teklifi (Mehmet sordu):** Teklif, okumadan önce ayrı bir ekran olarak yapılmasın; 1. günün kutlaması teklifin kendisi olsun. Gerekçe:
  - Okumadan önce gelen teklif, yeni kullanıcıya ilk açılışta yeni bir ekran demek; onboarding'e ekran eklenmiyor.
  - Okuma bitince "Serin başladı. Yarın da gelirsen 2. gün." hem ödül hem yarına davet.
  - Açık fikir: bildirim izni olmayan kullanıcıya bu ekranda "Yarın hatırlat". Sürüm 51'e eklenmedi.

## 3. Premium kitapta ara sayfa kalktı

**Eski akış:**
1. Önizlemede "Premium'la oku".
2. Ara sayfa: "Bu hikâye Premium'da. İstersen şimdi açalım." Altında "Premium'a bak" ve "Şimdi değil".
3. Ödeme ekranı.

**Neden kalktı:** Ara sayfanın asıl işi "Bugünkü ücretsiz hakkımla aç"tı. Ama günlük hakla açılabilen metinde önizleme düğmesi metni zaten doğrudan açıyor. Bu yüzden önizlemeden gelindiğinde ücretsiz seçenek hiç çıkmıyor; sayfa aynı soruyu ikinci kez soruyordu.

**Yeni akış:** "Premium'la oku" doğrudan ödeme ekranını açıyor. Ara sayfa kilitli bölüme dokunulunca ve sunucunun metni vermediği durumda kalıyor.

**Veri (son 30 gün, `UserEvents` ve `PaywallAnalyticsEvents`):**

| Adım | Kişi |
|---|---|
| Kilitli kitabın önizlemesini açan | 151 |
| "Premium'la oku"ya basan | 18 |
| `lockedContent` tetikli ödeme ekranı gören | 14 |

- Ara sayfanın kaybı en fazla 4 kişi; bu bir hipotez. 14 kişilik sayıya önizlemenin üstündeki küçük "Premium" düğmesi de karışıyor.
- Asıl kayıp önizlemede: 151 kişiden 133'ü hiçbir düğmeye basmadan çıkıyor. Ekibe açık soru.

## 4. Günün Quizi

**Veri:**

| | |
|---|---|
| Günde quiz çözen | ~12 kişi (son 14 gün) |
| Günlük aktif kullanıcılar içindeki payı | %27 (son 14 gün; günlük aktif ortalama 45) |
| Başlayıp bitiren | ~%98 |
| Ortalama doğru | 7,7 / 10 |
| İlk kez çözen (30 ile 7 gün önce) ve 7 gün içinde uygulamaya dönen | 117 kişiden 69'u |
| Uygulamaya dönenler içinde quizi yine çözen | 69 kişiden 46'sı |
| Son 30 günde yalnız bir kez çözen | 166 kişiden 98'i |
| Sonucunu paylaşan | 20 kişi (30 gün) |

**Değişiklikler:**
- **Sonuç ekranı:** "Yeni tanıştıkların" listesinin altında aynı kelimeleri açan "Yeni tanıştığın kelimeler" düğmesi vardı. Düğme kalktı. Listeye ya da oklu başlığa dokununca kelime sayfası açılıyor: anlam, örnek cümle, "deftere ekle".
- **Şıklar (gerçek set, 72. quiz):** Sonraki soruların doğru cevapları, önceki sorularda yanlış şık olarak çıkıyordu; turda 4–7 kez. Örnek: 3. soruda "peron" yanlış şıktı, 4. soru platform → peron oldu.
  - Yanlış şıklar artık o turda sorulmayan anlamlardan seçiliyor. Yeterli anlam yoksa soru düşmüyor, eski şıklarıyla kalıyor.
  - Gerçek sette 200 denemede sızıntı yok, her turda 10 soru.
  - Önceki sorunun cevabının sonra şık olması zaten engelliydi.

**Mehmet'in kararı:** Okuma ile Günün Quizi karışmasın. Okuma bitiş ekranında Günün Quizi daveti olmayacak; okuyana kitap quizi var. Bu kalıcı kural.

**Dokunulmayan iki bulgu (ekibe soru):**
1. **Görünüşünden tahmin edilen kelimeler:** "enzyme → enzim" ve "capsule → kapsül" soruldu. Bu tür kelimeleri eleyen kontrol (`sharesRoot`) c/k ve y/i farkını görmüyor. Düzeltilirse günün seti istemci sürümüne göre değişir; eski ve yeni sürüm aynı gün farklı sorular görebilir.
2. **Zorluk:** "overgrown", "playwright", "enzyme" A1 okur için ağır. Set herkese ortak, A1–B2 bandından.

## 5. Ekipten beklenen

- Kutlama ekranı: sakin hâli mi kalsın, rozetli ve büyük ateşli sürümü mü (Dieter, BJ, Don)? Rozetli olursa sürüm 51'e mi, 52'ye mi?
- Ödeme ekranına doğrudan geçiş: Sean ve Nate'in ölçme önerisi.
- Önizlemede 151'den 133'ünün kaybı: Don, Sean, Nate.
- Günün Quizi'ndeki iki bulgu: Charles ve Paul.
- Okuma dışında Günün Quizi'nin erişimini artırma yolları, okuma ekranına davet olmadan.

## 6. Editörün cevabı: 4 gün, şeritte 5 işaret (ekip yorumu §0)

Bu tutarsızlık görüntü düzeneğinden geliyor, uygulamadan değil.
- **Düzenek:** 4 günlük seriye, sayıdan bağımsız olarak "pazartesiden bugüne dolu" bir hafta veriyor.
- **Uygulama:** Şeridi sunucudan alıyor. Sunucu "okundu" gününü serinin kullandığı kanıtın aynısından sayıyor: kullanıcının yerel gününde XP kazandıran bir öğrenme etkinliği (`StreakGateway.GetWeekAsync`).
- Bu yüzden pazartesiden cumaya her gün dolu birinin serisi en az 5 olur.
- Sayı ile şeridin ayrıştığı tek gerçek durum dondurma günü. O gün şeritte `protected` olarak çiziliyor ama seriyi +1 artırıyor; aşağıda İ1.

## 7. Bağımsız değerlendirme (ayrı oturum, gerekçeyi görmeden; 11 Ara)

İşaretler: [kod/veri/hesap] doğrulandı, [görüş], [doğrulanmadı].

**Hükümler:**

| Değişiklik | Hüküm |
|---|---|
| Hata 1, 2, 3 | Geçer. |
| Geri sarmanın 100 ms'ye inmesi | Şartlı geçer (İ4). |
| Seri profil kartında | Şartlı geçer (İ3). |
| Her artışta kutlama | Şartlı geçer (İ1, İ2, İ5, İ6). |
| Seri başlat teklifinin 1. günün kutlaması olması | Geçer. |
| Doğrudan ödeme ekranı | Geçer; "en fazla 4 kayıp" sayısına itiraz (İ7). |
| Quiz sonucu ve şıklar | Geçer. |

**İtirazlar:**

- **İ1. "{n} gündür her gün buradasın." dondurmada yanlış (kabul).**
  - Sunucu bir günlük boşluğu dondurmayla kapatıp seriyi +1 artırıyor (`StreakGateway.cs:109`). Gelmediği günden sonra kullanıcı "her gün buradasın" görüyor.
  - Ekrandaki şerit aynı günü `protected` çiziyor; ekran kendisiyle çelişiyor.
  - **Editörün doğrulaması:** Kod doğru. Son 30 günde dondurma kullanan 108 hesap var (`UserProfiles.LastFreezeUsedAt`); sorun nadir değil.
  - Öneri:
    - 1. gün: "Serin başladı." (aynen)
    - Diğer günler: "Serin {n} gün oldu."
    - 7. gün: "Serin bir hafta oldu."
  - Sürüm 51.
- **İ2. "Yarın da gelirsen" verdiği sözü tutmuyor (kabul).**
  - Uygulamayı açmak seriyi artırmıyor, okumak ya da quiz çözmek gerekiyor.
  - Öneri: "Yarın da okursan {n+1}. gün." Sürüm 51.
- **İ3. Profil kartındaki seri satırının kontrastı düşük (kabul).**
  - "Bugün okursan 1. gün" yaklaşık 1,8:1, "5 günlük seri" yaklaşık 3,6:1. Hesap, kart zeminini beyaz kabul ediyor.
  - Öneri: yazı rengi koyulaşsın. Sürüm 51.
- **İ4. Simülasyon yalnız bir hata türünü ölçtü.**
  - Ters hata ölçülmedi: duyulan kelimenin başının atlanması.
  - Bluetooth kulaklıktaki gecikme de ölçülmedi.
  - Değişiklik kalır. Kent 13 Ara'dan önce Bluetooth kulaklıkla dener. Raporda "Mehmet'in cihazında düzeldi" yazılır.
- **İ5. Her gün kutlamak ucuzlatır mı (Nassim ↔ BJ).**
  - Kutlama günlük kalır; Mehmet'in isteği.
  - Nate 51'den önce taban yazar: ertesi gün dönüş, seri günlerinin kaçında yalnız quiz olduğu.
  - 52'de kutlama olayına ekranda kalma süresi eklenir.
  - Ölçü kötüleşirse tam ekran 1, 3, 7 ve 7'nin katı günlere iner.
- **İ6. 1. günde ekran yığılması ve seri telafisiyle çakışma [doğrulanmadı].**
  - Telafi penceresindeki kullanıcı "1 · Serin başladı" görürken, hemen ardından seri telafiyle eski değerine dönebilir.
  - Kent cihazda dener. Doğrulanırsa düzeltme: `streakRepaired` gelince 1. gün kutlaması gösterilmez.
- **İ7. "En fazla 4 kayıp" ölçülemez.**
  - `preview_cta` 3 saniyelik pencerede yazılmıyor.
  - `lockedContent` tetiği 5 yerden açılıyor.
  - Raporda "hipotez" değil "ölçülemedi" yazılır. Kararın gerekçesi sayı değil, aynı sorunun iki kez sorulması.
- **İ8 (küçük, 52):** Quiz sonucundaki satırların dokunma alanı 44 pt'nin altında.
- **İ9 (küçük):** Kent, ana sayfadaki "Bugün" şeridinin ilk kartını bugün okumamış bir hesapta cihazda kontrol eder. Okuma yolu kuralına göre ilk kart her zaman bugünün durağı olmalı; görüntüde Günün Quizi.
- **İ10 (sunucu):** E4 bildiriminde hâlâ "Canın isterse bir dene." var (`PushText.cs:73-77`; 2 Ara taramasında değişmesi gerekenler arasındaydı).

**Bölüm 5'in soruları:**

- **Kutlama: rozetli, sürüm 52, "okuma damgası" yönü.**
  - Damga 176 pt yuvarlak, `streakEmber`'dan turuncuya dolgu.
  - İçinde profil kartındaki ateş ve sayı.
  - Halka yazısı: sıradan günlerde tarih ("11 ARALIK"); dönüm günlerinde "İLK GÜN", "3 GÜN", "1 HAFTA".
  - Hareket: tek bir ~600 ms'lik iniş ve hafif titreşim. Konfeti, maskot ya da döngüde yanan alev yok.
  - 51'e sığmaz.
- **Doğrudan ödeme ekranının ölçümü:**
  - Önce/sonra karşılaştırması, kişi bazında oturum içi sıra.
  - 52'de `preview_cta` pencereden muaf tutulur ve ödeme ekranı olayına `surface` alanı eklenir.
- **Önizlemede 133 kişi:** Önce iki taban.
  - Kilitsiz kitabın önizlemesinde basmadan çıkma oranı.
  - 133 kişinin kaçı aynı gün başka metin okudu.
- **Quiz:**
  - Görünüşünden tahmin edilen kelimelerin süzgeci tercihen sunucuda.
  - Zorluk için önce soru başına ve seviyeye göre doğru oranı.
  - Önerilen sıralama: ilk sorular A1–A2'den.
- **Erişim:** Asıl iş, quizi ikinci kez çözdürmek. E4 metninin yeni taslağı Paul ve Tomris turundan geçer: "Dün 3 yeni kelimeyle tanıştın. Bugünün 10 sorusu hazır." Sunucu işi.

**Elenenler:**
- 8. günden sonra kutlamayı yalnız dönüm günlerine indirmek (Mehmet'in isteği, veri yok).
- Kutlamaya "Yarın hatırlat".
- Kontrol grubu.
- Geri sarmayı 50 ms'ye indirmek.
- `sharesRoot` düzeltmesini 51'e almak.
- Kişiye göre quiz seti.
- Konfeti.

## 8. İki değerlendirmenin karşılaştırması

| Konu | Ekip yorumu | Bağımsız değerlendirme |
|---|---|---|
| Her gün kutlama | 7. günden sonra eşik dışı günlerde tam ekran yerine bitişteki seri satırı. | Günlük kalır (Mehmet'in isteği); ölçüme bağlanır, kötüleşirse iner. |
| Büyük ateş | 51'e sığarsa girer. | Damgayla birlikte 52'de. |
| Rozet | 3, 7, 14, 30. günler; 52. | Damga her gün; dönüm günlerinde halka yazısı ayrışır; 52. |
| Kutlama metni | Değinmedi. | İ1 ve İ2: dondurmada yanlış, "gelirsen" yanlış söz; 51. |
| Kart kontrastı | Değinmedi. | İ3; 51. |
| Telafi çakışması | Değinmedi. | İ6, cihazda doğrulanacak. |
| Quiz süzgeci | Sunucuda, 52. | Tercihen sunucuda. |
| Quiz zorluğu | Bant A2–B1. | Önce soru analizi, sonra kolaydan zora sıralama. |
| Quiz tekrar | Okumayan günde bildirimde quiz öne; sonuçta "Yarınki quiz #73 sabah hazır". | E4 metni yenilenir. |

**Editör notu:** Ekip yorumundaki "Yarınki quiz sabah hazır" satırına yakın bir satır sonuç ekranında zaten var: "Yeni quiz 6sa 59dk sonra" (görüntü `quiz_sonuc_eski.png`). Yeni satır yerine bu satırın dili değerlendirilebilir.
