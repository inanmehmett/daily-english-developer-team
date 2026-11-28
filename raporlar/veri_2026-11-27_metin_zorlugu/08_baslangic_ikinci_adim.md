# 08 · Başlangıç metinleri, 2. adım (kuyruk 12.1 ve 12.2)

**Tarih:** 28 Kasım 2026 · **Kaynak:** canlı veritabanı (salt okuma) ve kod · 12.1–12.6 hepsi bu dosyada; B1 dökümü `B1_metinleri.md`.

## 12.1 · 1036 Santorini
- **Erişim: Premium.** `IsStarterPack` = hayır, `IsDailyUnlock` = hayır. Ücretsiz kullanıcı bugün açamıyor.
- **Ses: var.** 17/17 cümle, Google Chirp 3 HD "Charon" (`chirp3-hd-charon`), hız 0,94; 17/17 kelime zamanlamalı.
- **Kelime anlamları:** elle bağlanmış bağlam karşılığı yok. Balonlar çözümleyiciden geliyor, dokunulan cümleye göre.
- **Son hâl yazılırsa etkilenenler** (ayrıntı: `raporlar/2026-11-28_santorini_degisiklik.md`):
  - Ses: 19 cümlenin 9'u yeniden üretilir, 10 klip korunur (6'sı yeni sıraya taşınır). Aynı ses, aynı hız.
  - Kelime zamanlaması: yeni 9 klip için hizalama betiği.
  - Cümle çevirileri: yeni 9 cümle için (DeepL), ses üretimiyle birlikte.
  - Quiz: 4 sorudan 3'ü eski metinden alıntılıyor, uyarlanır.
  - Balonlar: değişen cümlelerde 6 zayıf balon, bağlam karşılığıyla düzeltilir.
  - Kelime sayısı alanı 172 → 182 (ilk metin seçimi bu alana bakıyor, aşağıda).
  - Değişmeyenler: Türkçe ad, açıklama, özet, kapak, okuma süresi (2 dk).

## 12.2 · Başlangıç metnini değiştirmek kod mu, veri mi?
**Veri.** Kural kodda sabit, girdileri veride.

- **Kural (uygulama, `lib/features/home/presentation/widgets/first_read_card.dart:57`, `FirstReadCard.pickBook`):** okurun seviyesindeki **açık** (kilitsiz) metinlerin **en kısası** (kelime sayısına göre). Seviyede açık metin yoksa en yakın seviye; üst seviyeye kaçmak iki kat cezalı. Onboarding sonu (`onboarding_v2_page.dart:447`) ve ana sayfadaki "ilk okuma" kartı aynı kuralı kullanıyor.
- **Açık sayılan:** Premium gerektirmeyen metin, yani başlangıç paketi (`ReadingTexts.IsStarterPack`) ya da o gün günlük hakla açılmış havuz metni.
- **Bugün A2'de:** açık tek başlangıç metni 1023 Rabbit Island (287 kelime). A2 okurun ilk metni bu yüzden Rabbit Island. 127 Ali's First Snow (121 kelime) günlük havuzda; okur onu o gün açtıysa ilk metin kartı ona döner.
- **Başlangıç yolculuğu ayrı bir şey:** `Journeys` / `JourneyStops` tablosu, `starter-a2` durakları 127 → 1070 → 1045 → 1023. Yolculuk kartının sırası; ilk metin kartını belirlemiyor.

**Santorini'yi A2 ilk metni yapmak için:** `ReadingTexts` satırında 1036 için `IsStarterPack` = evet. Santorini (yeni hâliyle 182 kelime) Rabbit Island'dan (287) kısa olduğu için kendiliğinden ilk metin olur; Rabbit Island'ın bayrağına dokunmak gerekmez. Rabbit Island'ın B1'e geçmesi (`TextLevel`) ayrı bir karar. Yan etkisi: Santorini herkese ücretsiz olur. İstenirse `starter-a2` yolculuğuna da durak olarak eklenir (ayrı satır).

**Geri alma:** aynı satırda bayrağı geri çevirmek; betik önceki değeri yedek tabloya alır (ad değişikliği betikleriyle aynı kalıp). Uygulama güncellemesi gerekmez; liste yenilenince etkili olur.

**Sıra:** önce Santorini'nin metni, sesi ve zamanlaması (kuyruk 13), sonra bu bayrak. Mehmet'in ayrı "yap"ıyla.

## 12.3 · B1 müşterilerin ilk metni: Rabbit Island mı, Why Penguins mi
**Yöntem:** `02_ilk_metinden_sonra.md` ile aynı. Yalnız müşteri hesapları. Seviye `UserProfiles.CurrentCefrLevel`; hiçbir müşteri seviye atlamamış (`TotalLevelUps` = 0), yani bugünkü seviye seçtiği seviye. B1 seçen 75 müşteri var. İlk metin en erken açılmış okuma kaydı; günler Türkiye saatiyle; payda o güne ulaşmış müşteriler.

| B1 okurun ilk metni | Müşteri | Bitiren | İkinci metne başlayan | Ertesi gün gelen | 7. gün ya da sonrasında gelen | İlk metin olduğu dönem |
|---|---|---|---|---|---|---|
| 1023 Rabbit Island (A2) | 18 | 14 (%78) | **10 (%56)** | **5 / 17 (%29)** | 2 / 14 | 13–27 Kas |
| 120 Why Penguins Can't Fly (B1) | 17 | 14 (%82) | **4 (%24)** | **3 / 17 (%18)** | 2 / 17 | 31 Eki–12 Kas |
| 916 Two Cups (A1) | 8 | 8 | 7 | 7 / 8 | 4 / 6 | 1–23 Kas |
| 1024 The Village That Whistles (B1) | 6 | 2 | 1 | 0 / 3 | 0 / 2 | 15–28 Kas |
| 1083 Thirty-One Mornings (A1) | 2 | 1 | 1 | 0 / 2 | 0 / 1 | |
| 161 Famous People's First Jobs (B1) | 1 | 1 | 0 | 0 / 1 | 0 / 1 | |

B2 ve üstü (19 müşteri): ilk metin Why Penguins 9, Two Cups 4, Village 3, Rabbit Island 2, Thirty-One Mornings 1. Ayrıca bakmaya yetmeyecek kadar az.

**Okuma:**
- Bitirme iki metinde aynı (%78, %82). Fark bitirdikten sonra: Rabbit Island'la başlayan B1 okurun yarısından fazlası ikinci metne geçmiş, Why Penguins'le başlayanın dörtte biri. Ertesi gün gelmede de Rabbit Island önde.
- **Hipotez, ders değil:** 18 ve 17 kişi. Yön üç veri noktasında aynı: (1) burada, (2) 02'de bütün seviyelerde Why Penguins ikinciye geçmede en zayıf ilk metin (17 / 40), (3) Two Cups'la başlayan 8 B1 okurun 7'si ikinci metne geçmiş. Üçü birden "B1 okur bile ilk metinde kolay metinle daha iyi devam ediyor" diyor.
- **Karıştırıcı:** iki metin farklı dönemlerde ilk metindi (Why Penguins 1.0.2'de başlangıç metniydi; Rabbit Island 13 Kasım'dan beri). Aradaki sürüm değişiklikleri farkın bir kısmını açıklayabilir. Süre Why Penguins'in lehine: o okurların ikinci metne başlamak için iki hafta fazla zamanı oldu, yine de geride.
- **Metinlerin ölçüsü** (`03` ile aynı ölçek, özel adlar hariç):

| Metin | Kelime | İlk 2000 kelime dışı | Ortalama cümle | 20 kelimeyi aşan cümle |
|---|---|---|---|---|
| 916 Two Cups | 217 | %10,6 | 5,2 | 0 / 42 |
| 1023 Rabbit Island | 279 | %15,7 | 13,3 | 3 / 21 |
| 120 Why Penguins | 320 | **%22,2** | 12,3 | 4 / 26 |

Why Penguins'in zorluğu kelimede: her beş kelimeden biri ilk 2000 kelimenin dışında (ancestors, hollow, flippers, bursts, feathers).

## B1 ilk metni önerisi (Mehmet, 28 Kas: Santorini B1 ve üstüne gitmesin, daha güzel ve daha uygun bir parça seçilsin)
**Öneri: 1032 "Egypt: Say No to the Tea (At First)"** (Türkçe adı "Mısır'da Çay Nazlanması"). Tam metin: `B1_metinleri.md`.

| Metin | Kelime | İlk 2000 dışı | Ortalama cümle | 20+ cümle | Ses |
|---|---|---|---|---|---|
| **1032 Egypt: Say No to the Tea** | **174** | **%12,8** | **9,2** | **1 / 19** | Charon, 18/18, zamanlamalı |
| 1036 Santorini (A2, karşılaştırma) | 181 | %10,1 | 9,5 | 0 / 19 | Charon |
| 1034 Istanbul: Fifteen Minutes Between Two Continents | 178 | %14,4 | 12,7 | 2 / 14 | neural2-f (eski ses) |
| 1033 Shakespeare: The Man Who Made Up Words | 188 | %11,0 | 14,5 | 1 / 13 | Charon |
| 1089 The Train with No Driver | 305 | %6,4 | 16,1 | 6 / 19 | Charon |
| 1024 The Village That Whistles | 278 | %15,5 | 14,6 | 3 / 19 | Charon |

**Neden 1032:**
- **Kısa ve rahat okunur:** 2 dakika; Rabbit Island'dan ve Why Penguins'ten kelimede de cümlede de kolay. 12.3'teki veri B1 okurun ilk metinde kolay metinle daha iyi devam ettiğini gösteriyor (hipotez).
- **Yine de B1:** zorluğu kelimede değil fikirde. Bir kuralı anlatıyor, sonu bir ters köşeyle bağlanıyor: "the first no is the beginning of yes."
- **Tanıdık:** ikram, nazlanma, ısrar Türk okurun bildiği bir ritüel; metin bunu başka bir ülkede gösteriyor. Okur kendi hayatıyla bağ kuruyor (hipotez; ölçülmedi).
- **Hazır:** aynı ses (Charon), 18/18 klip zamanlamalı, kapak var, etkin quiz 4 soru, Türkçe ad ve açıklama var. Tek parça, ara başlık yok.

**Eksik ve risk:**
- Müşteri verisi yok (0 okur): ilk metin olunca ilk kez ölçülür.
- Balonlar kontrol edilmedi. Vitrin metni olacağı için yazmadan önce yapılır (07'deki yöntemle: ceremony, insists, refusal, politely, rhythm).
- Pasif eski bir quiz (967) duruyor; uygulama etkin olanı (1331) gösteriyor, sorun değil.

**Neden ötekiler değil:** 1034 sevimli ve tanıdık ama sesi eski (14 klip yeniden üretilmeli) ve "technically forbidden and completely universal", "for the record" gibi ince ifadeleri var. 1033'ün cümleleri uzun, italik işaretli kelimeler var. 1089 kelimede en kolay ama 305 kelime ve 6 uzun cümle. 1024 zaten B1 yolculuğunun ilk durağı ve ilk metin olarak 6 B1 okurdan 2'si bitirmiş (küçük sayı).

**Yapılırsa ne olur:** 1032'de `IsStarterPack` = evet. B1'de tek ve en kısa başlangıç metni olduğu için **B1 ve üstündeki herkesin** ilk metni 1032 olur (B2 okur için B1, A2'den daha yakın). **A2'yi etkilemez:** A2 okur A2'deki en kısa açık metne gider. Böylece Santorini kararı yalnız A2'yi ilgilendirir. Yan etkisi: 1032 herkese ücretsiz olur. Veri değişikliği; betik, yedek ve geri alma ile, Mehmet'in sözüyle. Önce balon kontrolü.

## 12.4 · B1 metinlerinin dökümü
Ayrı dosya: `B1_metinleri.md` (21 Kasım A2 dökümü biçiminde).
- **116 etkin B1 metni:** 77 tek parça, 39 dizi bölümü. Başlangıç paketinde B1 metni yok.
- **Ücretsiz olanlar:** günlük havuzdaki 6 metin (120, 1024, 161, 1089, 1019, 1059). Tam metinleri dosyada, ayrıca adaylar (1032, 1034, 1033).
- **Okunan:** müşteri okuması bu altı metinde toplanmış (120: 81 başlayan, 1024: 46, 161: 11, 1019: 6, 1059: 5, 1089: 5). Premium B1 metinlerinin hemen hepsinde 0–2 okur var; dizi bölümlerinde hiç yok.

## 12.5 · 1089 The Train with No Driver: A2'den B1'e ne zaman, kimce
- **Ne zaman:** 21 Kasım 2026 23:57 (TR). Betik: `MigrationScripts/RelabelTextLevels_2026_11_21.sql`. Aynı işlemde 9 metin A2'den B1'e geçti: 6 klasik uyarlama, 1067, 1063 ve 1089. Canlıda 8 metnin `UpdatedAt` değeri aynı an (20:57:54 UTC); 1063 o günden sonra 27 Kasım'da yine güncellenmiş.
- **Kimce:** Mehmet'in bilgisayarındaki editör oturumu, Mehmet'in o geceki kararıyla. Commit 3fba2d9, 22 Kas 00:12, "the relabel script as it ran on production, nine texts". Kararın gerekçesi betiğin başında: "yarıda okuyan olsa da içerik doğru seviyede gösterilir". Ekibin dışarıda bıraktığı 1063 ve 1089 bu kararla listeye eklendi.
- **Ekip kayıtları eski kaldı:** `2026-11-21_aksam_ekip_kararlari.md` (S7: "1063 ve 1089'a dokunulmaz; etiketleri A2 kalır") ve `2026-11-22_editor_bilgi_cevaplari.md` o geceki değişikliği içermiyor. 21 Kasım A2 dökümü betikten önce çekildi; 1089'u bu yüzden A2 gösteriyor.
- `AuditLogs`'ta kayıt yok; betikler denetim kaydı yazmıyor. Kanıt `UpdatedAt` değeri, betik ve commit.
- **Hâlâ açık:** 1089 günlük havuzda. Havuz seviyeden bağımsız, bu yüzden A1 ve A2 okura "bugün aç" olarak bir B1 metni çıkabilir (22 Kasım raporunda yazılmıştı; karar verilmedi).

## 12.6 · Konuşmalarda tırnak işareti yok: 127, 140 ve başkaları
**Yöntem:** 287 etkin metnin hepsi tarandı. Konuşma fiilinin (said, asked, shouted, replied, whispered…) tırnak dışında doğrudan konuşma kalıbıyla geçtiği yerler bulundu, sonra elle okundu. **Sınır:** fiilsiz tırnaksız konuşma (yalnız "Come in!" gibi) yakalanmaz.

**Sorunlu, yani doğrudan konuşma tırnaksız: yalnız 127 ve 140.** İkisinde de metinde hiç tırnak yok.

| Kimlik | Metin | Yeri | Cümle | Etkilenen klip |
|---|---|---|---|---|
| 127 | Ali's First Snow (A2) | günlük havuz; **`starter-a2` yolculuğunun ilk durağı** | He ran to his parents' room, shouting, It's snowing! It's snowing! | 2 (6, 7), ses neural2-c |
| 140 | A Bus Ride with a Stranger (A2) | Premium | Oh, I love that author, she said. I've read all his novels. · Life rarely goes according to plan, she said, but that's what makes it an adventure. | 3 (4, 5, 10), ses chirp3-hd-erinome |

**Düzeltme notu:** tırnak eklemek sesi bozar. Klip cümle metniyle eşleşiyor (`ComputeMatchKey`); tırnak eklenen cümlenin klibi eşleşmez ve uygulama metni "tamamı seslendirilmemiş" sayar. Santorini yöntemiyle yapılmalı: değişen cümlelerin sesi aynı sesle yeniden üretilir (5 klip, ücretsiz kotanın içinde), ardından hizalama. 127 yolculuğun ilk durağı olduğu için önce o.

**Tırnaksız ama bilinçli üslup (sorun sayılmadı; istenirse bakılır):**
- 960 The Good Plates (B1, Premium): "A priest expects good plates, she said." Dora'nın kuralları tırnaksız, öbür konuşmalar tırnaklı. Edebi bir seçim ama B1 okuru için karışık olabilir.
- 949 The Oven (B1): "Potatoes, I said, with cheese on top."
- 826 The Broken Mug (A2, dizi): "The sails were the whole job, she said".
- 1027 The Tell-Tale Heart (C1): Poe'nun aslı böyle.

**Dolaylı anlatım, sorun değil:** 153, 912, 954, 978, 979, 982, 1037, 1048, 1052, 1054, 1062 ("he said he hoped…", "at the time, he says, he felt…").

## Uygulandı (29 Kas, Mehmet: "1 evet, 2 evet, tırnakları ekle")

### B1 ilk metni: 1032 başlangıç paketinde
- **Önce balon kontrolü:** 174 kelimenin hepsi uygulamanın göndereceği istekle çözüldü. 22 balon düzeltildi (bağlam karşılığı, kaynak `egypt-1129`):
  - **Yanlış:** smells → "koku" (doğrusu kokmak), as children → "bir" (…ken, çocukken), would → "yapar mısınız (rica)" (…ırdı, olurdu), everyone → "herbiri" (herkes), no tea for you → "hayır" (yok, hiç).
  - **Zayıf:** host 6 yerde "(parti düzenleyen) ev sahibi" (ev sahibi), went wrong iki ayrı kelime gibi "gitmek / yanlış" (ters gitmek), end → bitmek (bitirmek), sides → yan (taraf), gift → "hediye, yetenek" (hediye), too → "de/da, fazla" (fazla, çok), hurt → acıtmak (kırılmış, incinmiş), once, so, in (iki yerde).
  - 22/22 doğrulandı.
- **Başlangıç bayrağı:** `IsStarterPack` = evet. Başlangıç paketi artık 916, 1083 (A1), 1023 (A2), 1032 (B1). B1 ve üstündeki okurun ilk metni 1032; A1 ve A2 aynı kaldı. 1032 herkese ücretsiz.
- Betik `MigrationScripts/StarterB1_2026_11_29.sql`; geri alma `…_REVERT.sql` (bayraklar `_Backup_StarterB1_2026_11_29` tablosundan, balonlar kaynak etiketiyle silinir).
- **Ölçülecek:** B1 okurun 1032'yi bitirmesi ve ikinci metne geçmesi. 12.3'teki tabloyla aynı yöntem; anlamlı sayı için 2–3 hafta.

### 127 ve 140: tırnaklar eklendi
- Metinde değişen yalnız tırnaklar. İki metin de 12 cümlede kaldı (sunucunun bölme kuralıyla denendi), sıra kaymadı.
  - 127: shouting, "It's snowing! It's snowing!"
  - 140: "Oh, I love that author," she said. "I've read all his novels." · "Life rarely goes according to plan," she said, "but that's what makes it an adventure."
- **Önce yedek:** `_Backup_QuoteFix_ReadingTexts/Clips/Glosses_2026_11_29` (2 metin, 24 klip, 1 balon).
- **Ses:** değişen 5 cümle aynı sesle, aynı hızda (0,94) yeniden üretildi: 127 Neural2-C, 140 Erinome. Kalan 19 klibe dokunulmadı. 5'inin de zamanlaması hizalandı; dosyalar yayında (http 200). Sonuç: 12/12 ve 12/12 sesli ve zamanlamalı.
- **Ses farkı:** 127'nin iki klibi eskisiyle aynı süre; Neural2 tırnakları okumuyor. 140'ta Chirp sesi tırnakları duyuyor: "she said" çevresinde iki doğal durak var, 10. cümle 4,8 saniyeden 7,1 saniyeye çıktı. Konuşma süresi neredeyse aynı (4,45 → 4,75 sn); cümle başındaki sessizlik 0,3'ten 0,8 saniyeye çıktı. **Mehmet dinledi (29 Kas): "140'ın yeni sesi kalsın."** Dinlenen dosyalar: `tirnak_127_2026_11_29.mp3`, `tirnak_140_2026_11_29.mp3`.
- 140'taki "that's → bu" balonu yeni cümleye taşındı (anahtar tırnaklı metin). Quiz etkilenmedi.
- Betik `MigrationScripts/QuoteFix_2026_11_29.sql`; geri alma `…_REVERT.sql` (metin, 24 klip ve balon yedekten).
- Yazımla ses üretimi arasında yaklaşık bir dakika bu iki metnin oynatıcısı kapalı göründü; metin okura açık kaldı.
