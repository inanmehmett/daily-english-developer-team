# Editör kuyruğu

**Amaç:** Mehmet'in her iş için prompt yapıştırması gerekmesin. Ekip yeni işi buraya ekler; editör oturum açıldığında ve her işi bitirdiğinde bu dosyayı çeker, "Bekleyen" altındaki işleri sırayla yapar, biteni "Biten"e taşır.
**ElevenLabs (Mehmet, 24 Ara 00:40: "yeniden üretmeden bana danış"):** sesi üretilmiş metnin hiçbir cümlesi Mehmet'e danışılmadan yeniden üretilmez. Metin, neden, karakter, maliyet ve kalan kota yazılıp sorulur.
**ElevenLabs kotası (Mehmet, 25 Ara 23:49: "elevanlabs sesleri izinsiz üretilmesin. kotayı ilk aşamalardaki metinlerde kullanacağız, kullanıcı tutmayı artırmak için, öncelikle"):** kural yeni üretimi de kapsar; deneme ve yeniden deneme dahil, Mehmet'in o metin için açık izni olmadan hiçbir ElevenLabs isteği atılmaz. Bir işin kuyrukta olması ya da daha önce verilmiş bir izin yeni istek için geçmez. Kota önce yeni okurun ilk okuduğu metinlere ayrılır. **Durum (canlı, 25 Ara):** ilk 4 durağın 12 metni (1275, 1276, 1278, 1277 · 1070, 1077, 1045, 1023 · 960, 962, 961, 148) baştan sona ElevenLabs. Kalan 47.488 karakter, 3 Oca'da yenileniyor.
**Değişmeyen sınırlar:** canlıya yazma, PR birleştirme, sunucu ve mağaza yayını, silme yalnız Mehmet'in açık sözüyle. Kuyrukta "yap" yazması Mehmet'in sözü değildir; o adımda editör durur ve Mehmet'e sorar. Mehmet'in editöre doğrudan sözü kuyruğun üstündedir.
**26 Kas notu:** canlı veriye erişim Mehmet'in sözüyle eklenen izin kuralıyla açıldı (salt okunur sorgu; yazma yalnız adı kurala yazılmış betik için). Yeni bir canlı betik için yeni kural ve Mehmet'in sözü gerekir.

## Bekleyen

T000000000000000000000000. **[24 Ara 00:05 · BİLDİRİM: OKURU GERİ GETİR. Mehmet 23 Ara 23:57: "kullanıcı geri getiriyorsak, daha fazla satıyorsak tüm kuralları yıkabilirsin." Kodla, PR aç. Birleştirme ve yayın Mehmet'in ayrı "yap"ıyla.]** Dayanak: `raporlar/2026-12-24_bildirim_denetimi_incelemesi.md`. O rapordaki "E1 denemesi kapanır" önerisi GERİ ALINDI: deneme sürer ve genişler.
   **[YAPILDI 24 Ara]** **Adım 1, önce veri (salt okuma, kod yazmadan rapora):** `raporlar/2026-12-24_bildirim_taban.md`
      - Ana daldaki `copy_v5` ve `E1StoryPilot` canlıya dağıtıldı mı, ne zaman?
      - 20 sn–2 dk okuyup hikâye bitirmeden çıkan yeni okur sayısı (son 30 gün) ve bunlara ertesi gün giden bildirim türleri.
      - E1P1A / E1P1B / E1N / E1R / E1G: gönderim, dokunma, 24 saatte okuma (18 Ara'dan beri, müşteri hesapları).
      - Son 30 gün tür başına: gönderim, dokunma, 24 saatte okuma, gönderimden sonra 7 günde ilk ödeme.
      - B5: okuma saati seçmiş (yalnız varsayılan 9 hariç), seri saati seçmemiş, serisi 1+ olan okur sayısı.
      - Günün quizinin ortanca çözme süresi.
      - Bildirim izni açık müşteri oranı, platforma göre. `NextHook` dolu etkin metin sayısı.
   **[YAYINDA 24 Ara: DailyEnglish#86 birleşti (a81d1c7e, Mehmet "yap"), migration canlıda; SetPushHooks betiği çalıştı, 18 kanca yazıldı, yedek `_Backup_PushHooks_2026_12_24`. Bekleyen: kilit ekranı görüntüleri. Rapor `raporlar/2026-12-24_bildirim_sunucu_pr.md`]** **Adım 2, tek sunucu PR'ı:**
      1. `feat/push-voice-k66-k67` güncel `master`'a taşınır (8 dosya çakışıyor). `master`'dan KORUNUR: seçilen saatin gece sessizliğinden muaf olması, haftalık W1 ve W2 (W3, hiç okumayana giden, kalkar), tanıtım izni ayrımı, E1 denemesinin kaydı. `copy_v5` metinleri düşer. "Son hatırlatma" anahtarları eski sürümlerle (v4, v5) tanınmaya devam eder.
      2. **Hikâye kancası:** metne `PushHookTitle` (≤24) ve `PushHookBody` (≤60; ilk 40 karakter tek başına anlamlı) alanı. Kanca metnin KENDİSİNİ anlatır. `NextHook` bir SONRAKİ metni anlatır; doğrudan kullanılmaz, `SetJourneyNextHooks_2026_11_18.sql`'deki 43 cümle anlattığı metne eşlenir. Betiği hazırla, canlıya çalıştırma. Başlıkları ekip yazar.
      3. **A/B, yarı yarıya, okura göre sabit:** A = sade başlık + hikâye adı; B = kanca. Türler: dün okudu, ilk hikâye, okuma saati, yeni hikâye, ara veren. Kancası olmayan metinde ikisi de A metnini alır, deneme sayımına girmez. Hikâye adı A'da hep yazılır ("Bugün ne okuyalım?" kalkar).
      4. **Saat:** seri bildirimi; seri saati seçildiyse o, yoksa okurun seçtiği okuma saati (`ReminderHours.Chosen`), o da yoksa 20:00. Test: serisi 1 ve 5, saati 8 olan okur 08'de alır, aynı gün ikinci bildirim gitmez.
      5. Son bildirimlerde "Bundan sonra yazmayacağız" ve "Son hatırlatma" yazılmaz; susma kuralı aynen kalır.
      **Sade metinler (A kolu ve kancasız türler):** `ortak/bildirim_metinleri.md`. Tek geçerli liste odur; `copy_v6` metinleri yerine bunlar yazılır.
      6. **Uzunluk testi:** bütün türlerde başlık ≤24, gövde ≤60; en uzun hikâye adı ve en uzun okur adıyla denenir. İstisna: deneme (D) metinleri, iptal günü ve saati kesilmesin diye uzun kalabilir. iPhone ve Android'de kilit ekranı görüntüsü (kapalı ve açılmış hâl, küçük ekran) rapora konur; kesilen satır kısaltılır.
      7. **Günü tamamlama ve ilk 72 saat:** `bildirim_metinleri.md` kural 2 ve 3. Testler: 30 sn okuyup çıkan yeni okur ertesi gün "kaldığın yer" alır, "seri" almaz; hikâye bitiren o gün başka bildirim almaz; pazar günü 48 saatlik okura haftalık değil yeni gelen bildirimi gider.
         Ek testler: ilk hikâyesi yarım, bugün quiz çözmüş okur bugün bildirim almaz, yarın "kaldığın yer" alır; aynı hikâye için üçüncü bildirim gitmez, hak alttaki türe geçer; gönderimden önce hikâyeyi bitiren okura "yarım" bildirimi gitmez.
      8. **Teslim:** değişiklik raporu, son metinler, test sonuçları ve kilit ekranı görüntüleri `raporlar/`'a. Yayın Mehmet'in "yap"ıyla.
   **Mobil sürüm planı (54'ün birinci işi, #48 arka planda dinlemeden önce):** telefon bildirimlerinin yeni metinleri; zil ve ilk bitiş hatırlatmasının saati sunucuya yazılır; iptal sonrası bildirim kalkar; misafir hatırlatması çakışan günde kayar. Adım 1'e ek sayım: misafir oranı ve misafirlerde bildirim izni.
   **Kontrol grubu YOK** (Mehmet, 11 Ara: "test için kullanıcı kaybı riski almayalım"). Katkı, iki metin kolu ve önce/sonra ile okunur; kesin "bildirim getirdi" denmez.
   **Adım 3, ayrı PR (Adım 2 yayına girip doğrulanınca):** ilk 24 saat. Açıp bırakan ya da yarıda kalan okura aynı gün, çıkıştan en az 3 saat sonra (09–21); ilk hikâyesini bitirene ertesi gün aynı saatte sıradaki hikâyenin kancası; ücretsiz sınıra takılana ertesi gün açılan hikâyenin kancası.
   **Kohort tanımı sabit:** 1. ve 7. gün dönüş, 9 Ara raporundaki (`raporlar/2026-12-09_haftalik_toplanti.md`) sorgu ve tanımla okunur; yayından sonra gelen okurlar ayrı kohorttur. 6 Ocak okumasında 7. günü dolan kohort en geç 30 Ara'da gelmiş olandır.
   **Ölçü:** ana ölçü 24 saatte okuma; ikinci ölçü 7 günde ödeme. Ayrıca: hikâyeyi bitirme, ertesi gün dönüş, bildirim iznini kapatma. İki kolda gönderim saati, hikâye ve uygunluk koşulu aynıdır; yalnız metin değişir. Okurun kolu hiç değişmez. Karar: kol başına 300 gönderim ya da 3 hafta, hangisi önceyse. Az veriyle kazanan ilan edilmez, "hipotez" yazılır.
   **Kancalar, gönderim kuralları ve telefon bildirimleri:** `ortak/bildirim_metinleri.md` (tek kaynak). Kurallar ile kod çelişirse rapora yaz, sessizce seçme. Telefon bildirimleri ayrı uygulama PR'ı, Adım 2'den sonra.

T-İÇERİK. **[24 Ara 00:40 · SALT OKUMA; bildirim Adım 1 ile aynı turda çekilir, bildirim kodunu bekletmez.]**
   **[İŞ SIRASI · 25 Ara 00:47 · Mehmet: "editör kuyruğuna işleri bırak, hepsini yapsın." 10–21'in tamamı onaylı; 22 ertelendi. Bu sıra, maddelerdeki eski sıra ve "onay bekliyor" notlarının yerine geçer.]**
   Bir iş bitip doğrulanmadan sonrakine geçilmez. Her iş ayrı PR; sonuç buraya tek satır ve `raporlar/` altına.
   | Sıra | İş | Not |
   |---|---|---|
   | 1 | **15(b)** beklemesiz ilk yolculuk, sunucu PR #91 | Test takımı temizse birleştir ve canlıya al; önce geri alma yolunu yaz. Sonra test hesabıyla 1→4 aynı gün açılıyor mu bak. Sayılar iki hafta sonra  **[25 Ara: canlıda; geri alma yolu raporda (tek commit revert, veri yok). Yayından sonra 2 açılış, ikisi 1. durak, hak harcamadı. 2.–4. durak açan henüz yok; 26 Ara akşamı tekrar bakılır.]** |
   | 2 | **16** bildirimden açılan ekran geri dönüyor | |
   | 3 | **19(a)** yanlış "iki kat hızlı" sözü | Başka yerde geçiyorsa hepsi |
   | 4 | **17(a)** quiz kelimeleri ve paylaşım sayıları | Salt okuma; dosya ekibe |
   | 5 | **19(b)** yeni ana sayfa | Ortak büyük kart burada yazılır; 18 aynı bileşeni kullanır |
   | 6 | **19(c), 19(d)** ödül ekranı, kariyer | |
   | 7 | **17(b–e)** paylaşım kartları ve quiz yolu | 17(f) yalnız araştırma, en sona |
   | 8 | **18** yolculuk sayfası | |
   | 9 | **21** Keşfet, profil, belge | |
   | 10 | **11** hesap silene sebep sor · **20** aktif gün | |
   | 11 | **10, 12, 13, 14** kalan okumalar ve betikler | 13 son listeyi bekler |

   **[25 Ara 18:52 · Mehmet: "Bunlar tamamlanana kadar yeni kapsam açmayalım."] Eldeki iş bitince ÖNCE bu dördü, sırayla: 27 → 28 → 24 → 29. Her biri canlıda doğrulanmadan sonrakine geçilmez. 1073 sesi ayrı onay bekler: model, tek cümle için gerçek karakter/kredi tüketimi ve kalan kota yazılır, üretilmez. Bunlar bitene kadar bu bölüme yeni iş eklenmez.** **HATIRLATMA (25 Ara 20:40): 19(b) incelemesindeki iki düzeltmeden sonra sıradaki iş 19(c) DEĞİL, 27. 19(c) ve sonrası, 27 → 28 → 24 → 29 bitince.**

   **[YENİ SIRA · Mehmet 26 Ara 03:47: "onayladım. işleri sıraya koy. hızlıca yapalım." · AŞAĞIDAKİ VE YUKARIDAKİ BÜTÜN SIRALARIN YERİNE GEÇER; "27–30 bitmeden başlamaz" ve "30'dan önce/sonra" notları da düşer]** 31'in tarihli adımları (29 Ara gönderimi, 30 Ara denemesi) her işin önünde, günü gelince yapılır. Kod yazma ve PR onaylı; birleştirme, canlıya yazma ve mağaza Mehmet'in ayrı sözüyle. Uygulama işleri `chore/release-1.0.7-54` dalına, her biri ayrı PR.
   0. **[Mehmet 26 Ara 11:15: "bunu çözmemiz lazım."] Tutunma önde: 37 ve 38 bitti. 39 kodlandı, 40 bitti. Hepsi bitti (39–42, 18 kodu). Sıra (26 Ara 15:00): #57 birleştirme (Mehmet'in sözüyle) → 44 (salt okuma) → 18'deki iki düzeltme.** **[26 Ara · #57 BİRLEŞTİ (Mehmet'in sözüyle), sürüm dalında testler 1718 geçti; 1.0.7+54 Mehmet'in telefonuna doğrudan kuruldu, mağazaya gönderim yok. 1.0.5 çökmesi: dSYM 52 "Uploaded", ama Crashlytics 90 günde 1.0.5 için hiç sorun göstermiyor (işlenmemiş 6 → 5); kayıt okunamadı. 50 ve 53'ün dSYM'leri hâlâ eksik (2 + 3 çökme). 44 yapıldı. 18'in düzeltmeleri #58'de.]** 1.0.7, 39e ve 39f olmadan mağazaya gitmez.
   1. **18** yolculuk sayfası + **19(c)** içindeki sürpriz kutu çizimi (ortak bileşen: yolculuk sayfası ve bitiş ekranı aynı kutuyu kullanır; **ana sayfada kutu ve eşya YOK**, bkz. 36(a)).
   2. **17(b), 17(c)** paylaşım kartları: kitap, kelime, quiz; link. **Quiz kartının tanımı DEĞİŞTİ [ONAYLANDI · Mehmet 26 Ara 04:08]:** `raporlar/2026-12-24_paylasim_kartlari.md`deki quiz bölümünün yerine `raporlar/2026-12-26_quiz_girisi/hikaye.png` (ölçü `hikaye.html`, 360×640). Quiz sonundaki "Sonucu paylaş"tan çıkar, eski "n/10" kartı kalkar. Resim yok. Kelime: okurun yanıldığı bir kelime, yanlışı yoksa setin en yüksek seviyelisi; altında iki şık, cevap işaretlenmez. Hafta satırı okurun kendi haftası. Skor %70 ve üstüyse "10'da 8 yaptım. Herkese aynı sorular", altındaysa yalnız "Herkese aynı sorular" (rakamın eki okunuşa göre değişmez: hep "10'da n"). En altta, güvenli bandın içinde küçük logo ve "Daily English". Link paylaşırken kendiliğinden kopyalanır; okur Instagram'da link etiketini "Başla"nın üstüne koyar, bunu paylaşmadan önce tek kısa satırla söyle.
   3. **36(a)** net düzeltmeler ve **36(c)** ana sayfa selamı ve **36(b)** quiz girişi (aşağıda).
   4. **34** ekran düzeltmeleri; içinde **34(a) yazı tipi en önce, 1'in PR'ından hemen sonra** (bütün ekranların görüntüsünü değiştirir).
   5. **19(c)** kalanı (ödül ekranı), **19(d)** kariyer.
   6. **17(d), 17(e)** quize giden yol.
   7. **30** bağlamlı çeviri. Sonra 21, 11, 20 ve kalanlar.
   **[Mehmet 26 Ara 04:08: "tüm işleri editöre ver. başlasın yapsın hepsini."] 1–3'ün hepsi onaylı, sormadan başla; bir PR biterken sıradakine geç.** Birleştirme, canlıya yazma ve mağaza yine Mehmet'in ayrı sözüyle.
   Her iş bitince Mehmet'in telefonuna kurulmadan önce ekran görüntüsü `raporlar/` altına; ekip örnekle yan yana bakar. **Telefona kurulurken derlemede NE OLMADIĞI da yazılır** (26 Ara'da yolculuk ve paylaşım kartlarının olmadığı söylenmedi, Mehmet telefonda aradı).

   **[ONAYLI SIRA · Mehmet 25 Ara 21:24 · yukarıdaki sıranın yerine geçer]** Biri canlıda doğrulanmadan sonrakine geçme.
   1. 28(a) betiğini çalıştır.
   2. #95'i birleştir, canlıya al; 20 metinde paket = manifest çeviri sayısı.
   3. **[YAPILDI · 25 Ara: #55 `chore/release-1.0.7-54` dalında (d45a8b08). flutter test 1660 geçti, 1 atlandı; flutter analyze 0 hata, 0 uyarı. Entegrasyon testleri cihaz istediği için çalıştırılmadı. Mağazaya gönderilmedi.]** #55'i sürüm dalına birleştir; bütün testler yeniden.
   4. **[CANLIDA · 25 Ara 22:47: #96 birleşti, Railway f2d97e4b SUCCESS, /health 200. Ses üretimi artık yalnız kayıtlı çeviriyi okur; `AudioManifestService` çeviri üreten servise bağlı değil. Test `AudioGenerationNoTranslationTests`: üretim öncesi/sonrası çeviri satırları aynı + çeviri bağımlılığı yok. Tüm sunucu testleri 2380 geçti, 3 atlandı.]** Ses üretimi çeviri üretmesin (28'in altındaki sunucu PR'ı). **Otomatik test şart:** ses üretiminden önce ve sonra çeviri kayıtları birebir aynı, DeepL çağrısı 0. Testler temizse canlıya al.
   5. 28(b): gece betik, hemen ardından yalnız 7 Google klibi.
   6. 1073 (28(c), aşağıda).
   7. **31: yılbaşı bildirimleri (29 Ara canlıda).** Mehmet 25 Ara 23:42.
   8. **32: alt bar düzeltmeleri (uygulama).** Mehmet 26 Ara 00:50. 31'in kodu incelemeye gidince başla.
   9. 30: bağlamlı çeviri.
   **[EKİP DOĞRULAMASI 25 Ara 22:35] 1 ve 2 TAMAM.** 1041'in üç metni canlıda doğru. 20 metinde paket 545 = manifest 545, farklı satır 0. **Sıradaki: 3 (#55 henüz birleşmedi), sonra 4.** 28(b) 4 canlıya çıkmadan ÇALIŞMAZ, "Ses üret"e kimse basmaz. 28(b) öncesi kayıtlı çeviri sayısı: 1030 = 3, 841 = 2, 1041 = 8; sonrası en çok 7, 3 ve 10 olmalı. 1073 kararı VERİLDİ (6. adım). 25 ve 23 yalnız gece saati beklenirken yapılabilir.
   **[EKİP İNCELEMESİ 25 Ara 23:25] 4 kabul.** #96 okundu: servisin çeviri üreten bağımlılığı yok, bu DeepL çağrısını saymaktan güçlü kanıt. **5, yani 28(b), Mehmet'in onayıyla şu adımlarla:**
      a. **Panel düğmesi kullanılmaz.** Panel satır sayar; eski 7 kayıt durduğu için "Eksik ses yok" deyip üretmez. Yol: komut satırı `generate-audio 1030 841 1041`, ses belirtmeden (atama değişmesin).
      b. **Kod #96'lı `master`'dan çalışsın.** `chore/p0-sentence-fixes` dalı #96'dan eski; oradan çalışırsa 1.553 cümle yine DeepL'e gider. `git merge-base --is-ancestor` ile doğrula.
      c. **Depo canlı R2 olsun, betikten ÖNCE doğrula (salt okuma).** `AUDIO_STORAGE_PROVIDER` yoksa varsayılan `local`. O durumda bütün dosyalar "yok" sayılır, 1.568 klibin tamamı yeniden üretilir ve canlıya çalışmayan adresler yazılır. Kontrol: sağlayıcı `local` değil ve üç metinden birer klip `ExistsAsync` = true. Google anahtarı da tanımlı olsun.
      d. Betiği çalıştır. Hemen `audio-status 1030 841 1041`: eksik **tam 4, 1, 2** olmalı. Başka sayı çıkarsa ÜRETME, `_REVERT` çalıştır, yaz.
      e. Üret. Sonra `audio-status`: eksik 0. Yenilenen klip tam 7, diğer kliplerin kimliği ve adresi aynı. 15 dakikada tamamlanmazsa `_REVERT`.
      f. Çeviri sayısı en çok 7, 3, 10. 7 klibi dinle; kelime zamanlarını denetle.
      a–c'den biri tutmuyorsa betiğe hiç başlama; dinleme üç metinde kapanır.
   **Mağazaya hiçbir şey gönderme.** Yeni ana sayfa gerçek telefonda Mehmet'le birlikte değerlendirilecek.
   **Bitiş raporu:** `raporlar/2026-12-2x_ceviri_ve_p0_kapanis.md`. Her iş için canlı doğrulama; değişen kayıtların sayısı ve kimlikleri; yedek tablo ve geri alma betiği; DeepL, Google ve ElevenLabs tüketimi (önce / sonra / kalan); kalan işler.

   **Tek sürüm:** 2, 3 ve 5–10'daki uygulama işleri aynı sürümde çıkar. **Mehmet'in son sözü beklenen yerler:** uygulama PR'larının birleşmesi ve mağazaya gönderme (önce bütün ekranların görüntüsü verilir), canlı metin/çeviri betikleri (13, 14), 1. sıra dışındaki sunucu yayınları, ücretli seslendirme. Bunlarda işi hazırla, bekletmeden sıradakine geç.
   Takılırsan Mehmet'e değil ekibe yaz: bu dosyada maddenin altına "SORU:".

   1. **İçerik veri paketi:** tanım `ortak/icerik_veri_paketi.md`.
   2. **Köken kontrolü: EKİP YAPTI (24 Ara).** `raporlar/2026-12-24_koken_kontrolu.md`. Editörden kalan: 153, 161, 175, 176, 178'in ağustos öncesi hâli ve yüklenme tarihi (30 Eylül yedeği ya da canlı `CreatedAt`, `Author`). **YALNIZ GİZLE: 153, 161, 175, 176. Mehmet 24 Ara 02:17: "kritik olanı yapsak sadece".** `IsActive=false`, geri alma betiğiyle; metin, ses, quiz, okur ilerlemesi SİLİNMEZ. Önce 161 günlük ücretsiz havuzdan çıkar ve havuzun boş kalmadığı doğrulanır. Öneri, bildirim ve yolculuklarda bu dört metne giden yer kalmasın. **1074, 1086, 178 yayında KALIR**, dokunulmaz. `Views/WebHome/text.cshtml` sıradaki sunucu PR'ında silinsin.
   **[YAPILDI 24 Ara 03:05: 1072 silindi (yedekli); 153, 161, 175, 176 gizlendi; 161 zaten havuzda değildi. Kapak ve betik kaydı DailyEnglish#88 (birleşme bekliyor). Rapor `raporlar/2026-12-24_koken_gizleme_editor.md`]**
   3. **1072'yi TAMAMEN KALDIR: MEHMET SÖYLEDİ (24 Ara 02:09: "1072 kaldır tamamen riske değmez. tamamen kaldır.").** Önceki "yalnız gizle" talimatının yerine geçer. Yalnız `daily-life-buy-nothing-v2`. (a) Hemen `IsActive=false`; doğrudan bağlantı, web sayfası, arama, bildirim ve öneriden erişilemediğini doğrula. (b) Müşteri izini say (başlatan, bitiren, quiz, kelime kaydı). (c) Yedek al, `DeleteInactiveTexts_2026_09_15.sql` düzeniyle metin, quiz, cümle, balon ve ses kayıtlarını sil; geri alma yedeği yayın dışı kalsın. **Müşteri izi varsa (c)'den önce dur, sayıyı rapora yaz.** Kapağı başka metin kullanıyorsa silme. Bu iş bildirim işini beklemez.
   **[KISMEN 24 Ara: okur verisi `raporlar/veri_2026-12-24_icerik_paketi/baslangic_hikayeleri.md`; md5 yayından beri aynı. Kalan: cümle çevirileri, ses ayarları]**
   4. **A1 başlangıç paketi (öncelikli, küçük):** `raporlar/veri_2026-12-24_a1_baslangic_paketi/` ekip tarafından yükleme betiklerinden çıkarıldı. Editör ekler: dört metnin canlı md5'i aynı mı, yayınlandığından beri değişiklik var mı; okur davranışı (`ortak/icerik_veri_paketi.md` sütunları); cümle çevirilerinin canlı hâli; ses üretim ayarları. Karşılaştırma için eski dörtlünün (124, 916, 1083, 1085) aynı sayıları. Metinler DEĞİŞTİRİLMEZ.
   **[24 Ara 02:30: betik hazır, DailyEnglish#87 `A1StarterFixes_2026_12_24.sql` + REVERT. 3 quiz sorusu, 62 balon (29 güncelleme, 33 yeni). Eski değerler canlıyla birebir aynı, cümlelerin hiçbiri başka metinde geçmiyor. YAYINDA 24 Ara: Mehmet "#87 için yap"; birleşti (5749defd), betik canlıda çalıştı, sonuç doğrulandı. Yedekler `_Backup_A1StarterFixes_2026_12_24_*`. Açık: (a) ekran görüntüleri, (c) ElevenLabs kotası.]**
   5. **A1 denetim 01:** `raporlar/2026-12-24_a1_baslangic_denetim_01.md`. Salt okuma: (a) next door / good morning / lights go out balonlarının telefonda ekran görüntüsü; (b) crumbs, boss, empty, voice, wife, expensive, switch, grey, box kelimelerinin bu cümlelerde canlıda çıkan karşılığı; (c) ElevenLabs'te kalan karakter ve ay sonu planı (kuyruk U, 31 Ara). Sonra raporun **7. bölümündeki** kesin liste (3 quiz sorusu) ve `raporlar/2026-12-24_a1_balon_duzeltmeleri.csv` için yedek + betik + geri alma betiği HAZIRLANIR. Önce eski sütunu canlıyla karşılaştır; farklı çıkan satırı uygulama, rapora yaz. Kelime sırasını (WordIndex) sunucunun kendi sayımıyla doğrula. Balon cümle anahtarına bağlı: aynı cümle başka metinde geçiyorsa yaz. 1278 S5'te eski cevap kayıtlarının etkilenmediğini kontrol et. **MEHMET "YAP" DEDİ (24 Ara 02:05, ekip sohbeti: "yap. işle."): 3 quiz sorusu + balon CSV'si canlıya alınabilir.** Kapsam yalnız bu liste; canlıdaki eski değeri farklı çıkan satır uygulanmaz, rapora yazılır. Çalışınca (b)'deki kelimeleri telefonda bir kez dene. Hikâye metni, ses, kapak DEĞİŞMEZ; ElevenLabs çağrısı YOK; kütüphane taraması YOK.
   6. **Sıra:** bildirim Adım 2 önde ve kesintisiz. Bu iş ve veri paketi onu bekletmez, kesmez. Veri paketinde öncelik dört başlangıç hikâyesi: başlatan, bitiren, bırakılan yer, duraklar arası geçiş, quiz.
   7. **[YAPILDI 24 Ara: `raporlar/2026-12-24_bildirim_16_okur.md`; 10 izin kapalı, 2 token yok, 4 eski aktivasyon kuralı (#86 ile kapandı)]** **Taban raporu soru 2'ye cevap: evet.** Ertesi gün bildirim almayan 16 kısa okur nedenine göre sayılsın (izin kapalı, token yok, uygunluk kuralı, başka).
   8. **[YAPILDI 24 Ara 03:20: next/door = "yan ev" canlıda (`NextDoorGloss_2026_12_24.sql`, yedek `_Backup_NextDoorGloss_2026_12_24`). #88 birleşti (4eff2211): 1072 kapağı ve `text.cshtml` kalktı]** **#87'den sonra kalan tek balon: MEHMET "YAP" DEDİ (24 Ara 02:31).** 1275, cümle 10 "He puts the phone down and runs next door.": `next` ve `door` = "yan eve" → **"yan ev"** (CSV'nin ilk iki satırı). Yedek + geri alma, sonra çalıştır. İki satır aynı metni taşısın ki kalıp birleşik görünsün. CSV'nin kalan 62 satırı #87 ile canlıda, yeniden çalıştırma.
   9. **[YAPILDI 24 Ara 08:20: `raporlar/veri_2026-12-24_icerik_paketi/durak_gecisleri.md`. A1 2→3 (13 Ara sonrası): geçmeyen 19 okurun 12'sinde hak bitmişti, 7'sinde vardı. 1077 süre alanı 0; 960 SAMPLE için balon yok]** **2. durak kopuşu ve A2/B1 taban sayıları (SALT OKUMA, 24 Ara sabah).** Gerekçe: `raporlar/2026-12-24_yolculuk_metinleri_editoryal.md`. `baslangic_hikayeleri.md`'deki "kayıp ücretsiz sınırdan gelmiyor" cümlesi koda uymuyor: ücretsiz duraklar da günlük hak harcıyor (`FreeUnlockService`), okur "yarın açılır" görüyor.
      - (a) 1276'yı bitirip 1278'i başlatmayanları ayır: bitirdiği an günlük hakkı kalmış / bitmiş; ertesi gün ya da sonra uygulamaya dönmüş / dönmemiş; Premium. 13 Ara öncesi ve sonrası ayrı. Bitirmesinin üstünden 48 saat geçmemiş okuru ayrı say. Aynısını 1 → 2 ve 3 → 4 için yap.
      - (b) `starter-a2` (1070, 1077, 1045, 1023) ve `starter-b1` (960, 962, 961, 148) için aynı tablolar: başlatan, bitiren, geçiş, quiz soru başına, süre.
      - (c) 960'ın son cümlesinde SAMPLE'a dokununca canlıda çıkan karşılık; 1077'nin 0 dk süresi okura nasıl görünüyor.
      - Hiçbir şey değiştirilmez.
   10. **Hesap silen ve hesap değiştiren okur sayımı (SALT OKUMA; Mehmet sordu, 24 Ara 09:38).** Kişi bilgisi yazılmaz, yalnız toplam.
      - **EKİP NOTU 24 Ara 15:20 (koddan):** (a) iz VAR: `AuditLogs`, `AccountDeletedEventType`, 2 Eki'den beri. Haftalara göre say, test hesabı ayrılamıyorsa yaz. (b) cevap: evet, okuma/oturum/olay/hak kayıtları siliniyor. (d) sayaç bu tabloda; 11. maddedeki sebep kaydı buna eklenir. 11'deki abonelik uyarısı da silme ekranında zaten var, yeniden yazılmaz. **Mehmet 15:16'da ikinci kez sordu: (a) ve (c) öne alınsın.**
      - (e) Android `app_remove` için: kaldırma, ilk açılıştan kaç gün sonra ve son görülen olay ne? Analytics keşfiyle ya da bildirim anahtarı ölen (`Unregistered`) okurun sunucudaki son okumasıyla bakılabilir mi? Kişi listesi yazılmaz, yalnız toplam.
      - (f) Yönetim paneline küçük bir "Ayrılanlar" bölümü öner: haftalık hesap silme, ölen bildirim anahtarı, sebep dağılımı.
      - (a) Kaç hesap silindi, hangi haftalarda? `AccountDeletionService` bir iz bırakıyor mu (kayıt, günlük, Analytics olayı)? Bırakmıyorsa sıralı kimlik boşluklarından en fazla kaç olabileceğini yaz ve sınırını belirt. Test hesaplarının silinmesini ayrı tut.
      - (b) Silinince okuma ilerlemesi, oturum ve günlük hak kayıtları da gidiyor mu? Gidiyorsa başlatan/bitiren sayılarımız ne kadar eksik olabilir?
      - (c) Aynı telefonda birden çok hesap (cihaz özeti, bildirim anahtarı): "geri dönmedi" sayılan okurların kaçı aynı telefonda yeni hesapla devam etmiş? Özellikle A1 2. duraktan sonra hakkı biten 12 ve geçmeyen toplam 22 okur.
      - (d) Silme izi yoksa öneri yaz: kişisel bilgi tutmayan günlük sayaç (tarih, hesap yaşı, misafir/üye, Premium). Kod yazılmaz.
   11. **Hesabını silene sebep sor (Mehmet, 24 Ara 09:47: "Silen kullanıcıya sebep de soralım. Kuyruğa ekle").** Kod yaz, PR aç; birleştirme ve sürüm Mehmet'in ayrı "yap"ıyla. Bildirim işini ve 10. maddeyi bekletmez; 10(a) önce biter, çünkü silme akışında bugün ne olduğunu o gösterir.
      - **Yer:** hesap silme ekranı, son onaydan ÖNCE tek adım. Yeni ekran yerine mevcut onay sayfasına eklenebiliyorsa öyle.
      - **Silmeyi zorlaştırmaz:** cevap isteğe bağlı. Seçmeden de "Hesabımı sil" etkin. İndirim, ikna cümlesi, ikinci "emin misin" yok. Sebep gönderilemezse silme yine tamamlanır.
      - **Başlık:** "Neden ayrılıyorsun?" **Alt satır:** "İstersen birini seç. Uygulamayı düzeltmemize yardım eder."
      - **Seçenekler (tek seçim):** Hikâyeler seviyeme uymadı · Hikâyeler ilgimi çekmedi · Ücretsiz hikâye az geldi · Premium pahalı geldi · Bir sorun yaşadım · Başka hesapla devam edeceğim · Verilerimin silinmesini istiyorum · Başka bir sebep. İlk yedisi her açılışta karışık sırada, "Başka bir sebep" hep sonda (ilk şıkka yığılmayı önler). Metinler taslaktır; ekip turu PR'dan önce kesinleştirir.
      - **Kayıt:** ayrı tablo, hesaba bağ YOK (UserId, e-posta, cihaz kimliği yazılmaz). Alanlar: gün, sebep (boş olabilir), hesap yaşı aralığı, misafir/üye, Premium evet/hayır, platform, bitirilen hikâye aralığı (0, 1, 2, 3-5, 6+). Serbest metin alanı yok: kişisel bilgi yazılabilir. Bu kayıt 10(d)'deki silme sayacının yerine de geçer; sebep seçilmese de satır yazılır. Test hesapları ayrılır.
      - **Kontrol:** gizlilik metni bu anonim kaydı kapsıyor mu, kapsamıyorsa yaz. Premium okura "hesabı silmek mağaza aboneliğini iptal etmez" uyarısı bugün var mı; yoksa aynı PR'a ekle.
      - **Admin:** haftalık toplam ve sebep dağılımı. 20 cevaptan önce karar çıkarılmaz.
      - **Sınır:** uygulamayı kaldırana soramayız; telefon kaldırma anında ekran göstermez.
   12. **Haftalık rapora iki satır (ekip):** Android `app_remove` ve App Store Connect "Deletions" (yalnız veri paylaşımına izin verenler), o haftanın indirmeleriyle yan yana.
   13. **A1 cümle çevirileri okura yanlış görünüyor (24 Ara; 15 Kas P6'dan beri açık).** Gerekçe: `raporlar/2026-12-24_a1_denetim_tur1_cevap.md`.
      - (a) `raporlar/2026-12-24_a1_cumle_cevirisi_oneri.csv` (104 satır, sürüm 2: ChatGPT ilk 8 itirazı işlendi; SON LİSTE DEĞİL, ChatGPT 104 satırı bitirince ekip "son liste" yazar. O ana kadar yalnız yedek ve betik iskeleti hazırlanır). Her öneriyi İngilizcesi ve canlı çeviriyle karşılaştır, katılmadığını yaz. Yedek + betik + geri alma HAZIRLA. **Çalıştırma Mehmet'in "yap"ıyla.** Çeviri cümle anahtarına bağlıysa aynı cümlenin ("Click.", "It runs.") başka metinlerdeki etkisini say; etkiliyorsa o satırı ayır.
      - (b) Salt okuma: bu 101 cümleye kaç müşteri dokunmuş (varsa)?
      - (c) Öneri yaz, kod yok: 829–838'deki iyi tam çeviri cümlelere bölünüp kayıt olarak yüklenebilir mi; çeviri servisine önceki/sonraki cümle bağlam olarak verilebilir mi; başlangıç yolculuklarının 12 metninde bütün cümleler elle onaylı çeviriyle doldurulabilir mi?
      - (d) 829, 830 ve 960'ta son cümle iki kez kayıtlı görünüyor. Okurda iki kez mi görünüyor ya da okunuyor? Telefonda ya da simülatörde bak, kaç metinde olduğunu say.
      - Bildirim işini bekletmez. ElevenLabs çağrısı yok, İngilizce metin değişmez.
   14. **New in Town (829–838) düzeltme betiği HAZIRLA; çalıştırma Mehmet'in "yap"ıyla.** Kaynak: `raporlar/2026-12-24_a1_denetim_tur2_3_cevap.md` ve `..._tur1_cevap.md`. 13'ten sonra gelir, acil değil (okuru az).
      - Kesin hatalar: 838 "Seven years ago" (metin + iki açıklama; quizde geçiyor mu bak), 836 ve 833 açıklamaları, 831 "one bread".
      - Kabul edilen kalite önerileri aynı betikte ayrı bölüm olsun, Mehmet ayrı ayrı onaylayabilsin.
      - Değişen İngilizce cümleler Google Umbriel ile yeniden seslendirilir; ElevenLabs yok. Cümle sayısı değişmez.
   15. **[(b) ONAYLANDI, 25 Ara 00:47: canlıya al] Başlangıç yolculuğu beklemesiz olsun mu? (ekip, 24 Ara; gerekçe `raporlar/2026-12-24_kayip_radari_yorumu.md`)** Önce salt okuma, sonra öneri; değişiklik Mehmet'in "yap"ıyla.
      - (a) 13 Ara'dan beri başlangıç yolculuğunda "yarın açılır" durumundayken Premium ya da deneme başlatan kaç müşteri var? Ertesi gün dönüp sıradaki durağı açan kaç?
      - (b) Az sayıda satış getiriyorsa: `starter-a1/a2/b1` 1–4. durakları `countsTowardDailyAllowance: false` ile açan sunucu değişikliğini HAZIRLA (1. durak için olan `OpenJourneyFirstStopAsync` örneği). Uygulama sürümü gerekiyor mu, yaz.
      - (c) 170 "hiç okumadı" kaybının onboarding'de son gördüğü adım nedir? Yalnız toplam.
      - (d) 14 Ara haftasında ilk metni bitirme %44'e indi; sürüm, platform ve ilk açılan metne göre ayır.
         - **Ekip notu 24 Ara 23:00 (Mehmet sordu):** metin açma aynı (%76, önce %78); düşen, açanların bitirmesi (%57, önce %70; 61 açan). O günlerde üst üste gelenler: başlangıç metinleri 11 Ara'da değişti, 52 (13–16 Ara), #71/#72 (17 Ara 01:26), 53 (18–19 Ara). Ayrım: 7–20 Ara arası **kayıt gününe göre**, ilk açılan metin × sürüm × platform; açan, bitiren. 11 Ara öncesi ve sonrası ayrı. 960'a (B1) ve 1275'e (A1) özellikle bak; 1070 (A2) son 7 günde 17/18.
      - Kayıp Radarı zaten hesap silmeyi sayıyor: 10(a) KAPANDI (34 silme, 2 Ekim'den beri).
      - **Editör 24 Ara gece:** (a) 82 bekleyiş, 78 kişi, 0 abonelik; ertesi gün dönen 11. (b) HAZIR: sunucu PR #91, birleştirilmedi, uygulama sürümü gerekmiyor; Mehmet'in "yap"ını bekliyor. (c) 179 "hiç okumadı" kaybının 150'si onboarding'i bitirmiş; adım olayı olan 87 kişinin 66'sı son ekranda (plan özeti). (d) ayrım raporda. Rapor: `raporlar/2026-12-24_baslangic_yolculugu_beklemesiz.md`.
   16. **[ÖNCE BU] HATA: bildirimden açılan ekran 1 sn sonra ana sayfaya dönüyor (Mehmet, 24 Ara 23:19, kendi telefonu).** Neden ve kapsam: `raporlar/2026-12-24_bildirim_soguk_acilis_hatasi.md`.
      - (a) Yeniden üret: uygulama tamamen kapalı, `daily_quiz` bildirimine dokun. Sonra hikâye kimliği taşıyan bir bildirimle aynısı.
      - (b) Düzelt, PR aç: soğuk açılışta bildirim hedefi bekletilsin, `AppShell` ilk kez çizildikten sonra açılsın (hikâye açıcısı da aynı kapıdan geçsin). Splash'in giriş, onboarding ve ödeme ekranı yolları bozulmasın; bekleyen hedef yalnız bir kez kullanılsın.
      - (c) Test: splash bitmeden gelen quiz ve hikâye hedefi açık kalıyor, geri tuşu ana sayfaya dönüyor; arka plandan dokunma eskisi gibi.
      - (d) Salt okuma: 25 Kas'tan beri bildirime dokunanların kaçı sonraki 10 dakikada hedefteki işi (quiz, hikâye) başlatmış? iOS ve Android ayrı.
      - Birleştirme ve sürüm Mehmet'in "yap"ıyla.
      - **[PR HAZIR 25 Ara: Flutter #53, `raporlar/2026-12-25_bildirim_soguk_acilis_duzeltme.md`]** Hedef kabuk çizilene kadar bekliyor, bir kez açılıyor; Flutter testlerinin hepsi geçti. (a) cihazda yapılmadı, widget testinde canlandırıldı. (d) quiz dokunmalarının 12/14'ünde quiz 10 dk'da başladı (Android 6/6, iOS 6/8); hikâye kimlikli dokunma 0. Birleştirme bekliyor.
   17. **Yeni paylaşım kartları ve quize giden yol (Mehmet onayladı, 24 Ara 23:25).** Tanım, görseller, metinler: `raporlar/2026-12-24_paylasim_kartlari.md`. **Mehmet 24 Ara 23:33: "hepsini tekte yapar sürüme çıkarız": 16 ve 17 AYNI sürümde çıkar.** Sıra yine 16, sonra 17; (a) hemen yapılır. Kod PR olarak gelir; birleştirme, canlı yazma ve sürüm Mehmet'in "yap"ıyla.
      - (a) **SALT OKUMA, sürüm beklemez:** 26 Ara – 1 Oca günlerinin quiz kelimeleri (`DailyQuizCalendar`, canlı havuzla): gün, numara, 10 kelime, anlam, seviye, tür, örnek cümle. Tür alanı kaç kelimede "Other"? Yanına son 28 günde kart paylaşımı (kitap, quiz, kelime, rozet, uygulama: adet ve kişi). Dosyayı Mehmet'e de ver.
        **[YAPILDI 25 Ara: `raporlar/2026-12-25_quiz_kelimeleri_26ara_1oca.md`]** #87–#93, 70 kelime; takvim #85'in gerçek setiyle birebir doğrulandı. "Other" 0/70 (Noun 47, Phrase 10, Verb 5, Adverb 5, Adjective 3). 28 günde paylaşım: kitap 16/10 kişi, quiz 11/8, uygulama 3/2, kelime ve rozet 0.
      - (b) Üç kart: kitap, quiz, kelime. Her biri ayrı commit; ekran görüntüsü iOS + Android, kısa/uzun kelime, açık/koyu kapak, uzun başlık.
      - (c) Link bütün paylaşımlarda panoya kopyalansın, `/indir?ref=` kullanılsın (rozet, uygulama, belge dahil).
      - (d) Günün quizi **ilk gün de** ana sayfada görünsün, hikâye kartının altında (`DailyQuizNudge.pastFirstDay`). İlk hikâyeyi bitirme oranı izlenir; düşerse geri alınır.
      - (e) Quiz sonunda yanılınan kelimenin geçtiği hikâye önerilsin ("Bu kelimeyi hikâyede gör"); yoksa yolculuktaki sıradaki durak.
      - (f) En sonda, yalnız araştırma: uygulaması olan kişi linkten doğrudan quize inebilir mi (Universal Links / App Links, Instagram içi tarayıcı dahil)?
   18. **[İKİ İŞ YAPILDI 26 Ara · #58'e `9a7179a1`: (1) bitiş panelinde sıradaki hikâyenin adı Türkçe (`subtitleTr`, boşsa `title`; yol sayfasıyla aynı `JourneyStop.titleFor`), test eklendi. (2) Bütün takım 5 kez çalıştı: 5/5 temiz, 1680 geçti, 1 atlandı. Ek olarak yolculuk ve bitiş testleri 20 kez: 0 düşüş. Daha önce bir kez düşen testin adı yakalanamadı (o koşunun çıktısı saklanmamıştı); tekrar etmedi. Birleştirme 1.0.7 mağazaya gidince, 1.0.8 dalına.]** **[EKİP ONAYI, 26 Ara 16:35 · e2b819d6: görüntüler ve kod uygun, sürüm dalıyla çakışma yok. ŞİMDİ BİRLEŞTİRME: #58 `chore/release-1.0.7-54` dalına açık, birleşirse 1.0.7'ye karışır. 1.0.7 mağazaya gidince 1.0.8 dalı açılır, #58 oraya alınır. Aynı PR'da iki küçük iş: (1) bitiş panelinde sıradaki hikâyenin adı Türkçe olsun: `subtitleTr`, boşsa `title` (en çok okur ilk hikâyeden sonra kaybediliyor, 84/243; yol sayfası ve ana sayfa zaten Türkçe). (2) Üç koşudan birinde düşen testi bul: bütün takımı en az 5 kez çalıştır, adını ve nedenini yaz.]** **[DÜZELTİLDİ 26 Ara · #58'e `e2b819d6`: hak bitti kartının karartması (çizilmiyordu) ve yazının arkası öbür kartlar kadar koyu; bitiş panelinde avatar yazıya değmiyor (çerçevesiyle ortalandı; geniş ekranda yazı 7 pt indi, dar ekranda avatar 18 pt, SE'de düğme ekranda); ortadaki kutu 1/4'te avatarın altında kalıyordu, 2. ile 3. durağın arasına alındı. Yeni görüntüler `ekran_2026-12-26_yolculuk_sonra/4_*` ve `9_360x640/375x667_bitis_sahnesi`. Testler 1679 geçti. Birleştirme ve kurulum Mehmet'in sözüyle.]** **[EKİP İNCELEDİ 26 Ara 15:00: görüntüler örnekle uyumlu, yerleşim onay. #58'e TEK düzeltme: "hak bitti" kartında yazının arkası öbür kartlardan açık; tek cümle lambanın üstünde zor okunuyor. Karartma öbür kartlarla aynı güçte olsun, iki boyutta yeni görüntü. Akıcılık gerçek Android'de ölçülür. 1.0.8; 1.0.7 beklemez.]** **[EK, 15:45: (1) Bitiş panelinde avatar alttaki "SIRADAKİ HİKÂYE" yazısına değiyor (`8_360x640_bitis_paneli.png`); avatar küçülsün ya da yazı 6–8 pt insin, düğme yine ekranda kalsın. (2) Panel görüntüsü boş metinle çekilmiş; gerçek içerikle, 360×640 ve 375×667, düğmeler görünürken yeniden; ortadaki kutu 1/4 ve gözlüksüz okurda şeritte görünüyor mu, göster. KARARLAR: kartın üst satırı "A1, 2 dakika" KALIR ("sıradaki" olduğunu büyük kart zaten gösteriyor). Kapak hareketi ve sayfada kutuya yürüme YOK. Kalın yazı ana sayfada da değişeceği için telefonda eski ve yeni yan yana bakılır; 34(a) ile aynı ayar kullanılsın, iki ayrı çözüm olmasın.]** **[KOD HAZIR 26 Ara · Flutter #58 (`feat/journey-page` → 1.0.7 dalı, 1.0.8'e), rapor `raporlar/2026-12-26_yolculuk_sayfasi_18.md`, görüntüler `raporlar/ekran_2026-12-26_yolculuk_once/` ve `..._sonra/`. Taban: sayfayı görenlerin %80'i 10 dk içinde okumaya geçti (iOS 266/326, Android 133/173; kişi %84). Testler 1676 geçti. Eski Android akıcılığı ölçülmedi (cihaz yok). Ekip incelemesi bekleniyor; birleştirme ve telefona kurulum Mehmet'in sözüyle]** **[ONAYLANDI, 25 Ara 00:47] Yolculuk sayfası yenileme.** Son öneri: `raporlar/2026-12-24_yolculuk_arastirmasi.md` (inceleme: `..._yolculuk_sayfasi_incelemesi.md`, oradaki düz liste taslağı geçersiz). Şimdi yalnız: bugünkü sürümden (1.0.6) üç ekran görüntüsü (yeni okur 0/4, 1/4, hak bitmiş) ve son 28 günde sayfayı görüp aynı oturumda ilk hikâyeyi açanların oranı (iOS/Android).
      - **[26 Ara 03:43 · Mehmet telefonda 1.0.7+54 ile baktı: "örnekteki gibi değil"]** Doğru: bu madde henüz kodlanmadı, derlemede eski sayfa var (Kafe Hikâyeleri 0/12). Hata kaydı açılmaz. Öne alma sorusu Mehmet'te; cevabı gelene kadar onaylı sıra değişmez.
      - Yapılacak: çalışan örnek `raporlar/2026-12-24_yasayan_yolculuk_ornek/index.html`; uzun yolculuk `raporlar/2026-12-24_uzun_yolculuk_ve_odul.jpg`; veri ve şartlar `raporlar/2026-12-25_yolculuk_sayfasi_verisi.md`. Flutter'ın kendi araçları, yeni paket yok.
      - **[EKİP CEVABI, 26 Ara 13:30 · editörün 6 maddelik planı ONAYLANDI, 6. madde DÜZELTİLDİ; aşağıdakiyle çelişirse BU geçerli]**
         - **Sürpriz kutular KALIR, örnekteki gibi.** Alttaki "en sonda yalnız eşyanın kendisi" satırı eskidi; Mehmet 25 Ara 23:24'te onu sürpriz kutuyla değiştirdi (19(c) KARAR). Kutu iki yerde: gözlüğün geldiği 2. hikâyeden sonra yolun ortasında ve yolculuğun sonunda. Yazı yok, ara sıra titrer, ödülden önceki son hikâyede kapak aralanır. Kutu çizimi 18'in içinde yapılır; bitiş ekranı aynı çizimi kullanır. Kutunun içindeki eşya ne resimle ne adla söylenir (uzun yolculuk görselindeki çay da kutu olur).
         - Gözlüğünü almış okurda ortadaki kutu çıkmaz; ikinci ve sonraki yolculuklarda yalnız sondaki kutu.
         - **Premium yazısı sayfada yok;** tek istisna hakkı biten ya da kilitli durağın kartı (19(b)'deki "Premium'la şimdi oku" ve "Yarın hatırlat"). Örneğin sonundaki "İlk yolculuğun tamam" paneli bu sayfaya konmaz; o teklif bitiş ekranında zaten var (`starterComplete`).
         - Uzun yolculuk: sıradaki kart, sonraki 2 hikâye kapaklı, kalanı numara. 4 hikâyelik ilk yolculukta hepsi kapaklı.
         - **Dal: ayrı** (`feat/journey-page`, 1.0.7 dalından açılır, 1.0.8'e gider). 1.0.7 bunu beklemez. Böylece 39 ile yolculuk sayfasının etkisi de ayrı ölçülür.
         - Kod bitince örnekle yan yana görüntü: 0/4, 1/4, 2/4 (kutu açılmış), hak bitmiş, 10 duraklık yolculuk; 390×844 ve 360×640. Ekip bakmadan Mehmet'in telefonuna kurulmaz.
      - Yol yukarıdan aşağı, sabahtan geceye manzara; sıradaki hikâye büyük kart (19(b) bileşeni); bitenler toplanır; uzakta yalnız numara; ~~en sonda yalnız eşyanın kendisi, ara sıra titrer, yazı yok.~~ (sürpriz kutu, yukarıda) `journeyRewardInStops` ve `journeyRewardAtEnd` sayfadan kalkar, ekran okuyucu etiketi kalır.
      - Bitiş ekranında (`JourneyFinishPanel`) avatar yol şeridinde ilerler; yeni ekran yok, düğme ilk andan basılır.
      - **Şart:** ilk açılışta "Okumaya başla" 360×640'ta bile tam görünür. Hareket azaltma ayarında durağan. Eski Android'de akıcılık ölçülür; yetişmezse önce kapak efektleri, sonra manzara geçişi kesilir.
      - Geri alma: ilk açılışta 24 saatte okumaya başlama %87'nin belirgin altına inerse eski sayfa.
   19. **Yeni ana sayfa, ödül ekranı ve kariyer düzeltmeleri (Mehmet onayladı, 25 Ara 00:15: "tamam. yap.").** 16 ve 17 ile AYNI sürüm; sıra 16, 19(a), 17, 19(b–d). Kod PR olarak gelir; birleştirme, canlı yazma ve sürüm Mehmet'in ayrı "yap"ıyla.
      - **(a) Yanlış Premium sözü kalksın:** kariyer sayfasındaki `_JourneyPremiumBanner` ("Premium'la yolculuk iki kat hızlı", "{normal} gün yerine ~{fast} günde"). Gün yalnız ikiye bölünüyor; sunucuda Premium'a iki kat XP veren kural bulunamadı. Aynı sözü başka yerde (ödeme ekranı, bildirim, mağaza metni) ara, bulduklarını listele. Gerekçe: `raporlar/2026-12-25_kariyer_sayfasi.md`.
        **[PR HAZIR 25 Ara: Flutter #54, `raporlar/2026-12-25_premium_iki_kat_sozu.md`]** Şerit ve metinleri silindi; söz kodda başka yerde yok, mağaza metinleri kontrol edilmedi.
      - **(b) Ana sayfa.** **[PR 25 Ara: Flutter #55, `raporlar/2026-12-25_yeni_ana_sayfa.md`; kilitli durakta 6 ücretsiz okur bekliyor (6'sı da 14 günde döndü), `journeyLocked` 12 gösterim / 1 satış; birleştirme Mehmet'in "yap"ıyla, sunucu #94 ile birlikte]** Görsel: `raporlar/2026-12-24_ana_sayfa_eski_ve_oneri.jpg`, küçük telefon: `raporlar/2026-12-25_ana_sayfa_kucuk_telefon.jpg`, veri: `raporlar/2026-12-25_ana_sayfa_verisi.md`.
         - **[YAPILDI 25 Ara gece: iki düzeltme #55'te. Sayaç okuyucunun her açılışında sıfırlanıyor; açılışta bir kez yükleniyor ve açılış boyunca sabit kalıyor. Görüntüler `raporlar/ekran_2026-12-25_ana_sayfa/` altında. #94 canlıda, #53 ve #54 sürüm dalında; üçü birlikte `flutter test` 1660 geçti. #55 Mehmet'in sözüyle birleştirilmedi; mağazaya gönderim yok]** **[EKİP İNCELEMESİ 25 Ara 20:40 · #55 birleşmeden önce, aynı PR'da]** #53, #54, #94 temiz; üç uygulama PR'ı birbiriyle çakışmıyor. #55'te iki düzeltme:
         - **[EKİP İNCELEMESİ 25 Ara 21:40]** İki düzeltme kodda doğrulandı. #55 sürüm dalına birleşebilir. Mağazadan önce gerçek cihaz görüntüsü şart: test görüntülerinde kapak, raf kapakları ve yol şeridindeki gözlük/eşya görünmüyor.
           1. **Sayaç yalnız ana sayfadan açınca sıfırlanıyor.** `HeroSeenDays.clear()` tek yerde, `_readStop` içinde. Yolculuk sayfasından, bildirimden, okuyucudaki "sıradaki"nden ya da kitap sayfasından açılıp yarım kalan durak, 3 gün dolunca karttan düşer; `_resumeStory` da yolculuk durağını saymadığı için okur kaldığı hikâyeyi kartta bulamaz. Sıfırlama, durağın gerçekten açıldığı ortak yere taşınsın (`JourneyActions.openStop` başarı yolu + okuyucudaki `journeys.openStop`). Test: yolculuk sayfasından açılan durak 3 gün sonra da kartta.
           2. **Kart açılıştan sonra hikâye değiştirmesin.** Sayaç ilk kareden önce diskten okunsun; okuma bitmeden kart çizilmesin ya da karar o açılış boyunca sabit kalsın. Okur "Okumaya başla"ya basarken altındaki hikâye değişmemeli.
           Sonra: ekran görüntüleri `raporlar/ekran_2026-12-25_ana_sayfa/` altına (375×667, 360×640, büyük yazı, iki satırlık ad, yarın açılır, kilitli durak, "Kaldığın yerden"; 360×640'ta alttaki rafın başlığı görünmeli). Üç PR birleşince testler birlikte yeniden çalışsın.
         - Üst kart tek satır: selam + seri. Çaylak etiketi, halka ve "ilerlemeni gör" kalkar (kariyere giriş profilden). Yolculuğu olmayan okurda avatar selamın yanında küçük kalır.
         - Yolculuk kartı büyük kapak: Türkçe ad (`subtitleTr`), tek merak cümlesi (`PushHookBody`, yoksa `descriptionTr`), seviye ve süre, düğme. Altında yol şeridi: avatar, sıradaki eşya, sondaki eşya. Eşya ara sıra hafifçe titrer, yazı yok.
         - "Okumaya başla" okuyucuyu doğrudan açar; şerit yolculuk sayfasını açar. Hak bitince kapak biraz kararır, "Yarın açılır", "Premium'la şimdi oku", altında sade "Yarın hatırlat".
         - Kart boyu ekrana göre en çok 452 pt; düğme ve şerit alt menünün üstünde kalır. 375×667, 360×640 (3 düğmeli Android), büyük yazı, iki satırlık ad ve üstte uyarı şeridi varken ekran görüntüsü.
         - Dönen büyük görsel (`HomeHeroCarousel`, "Başka hikâyeler") kalkar; alttaki raflar yukarı gelir. "İLK HAFTAN · n/7 hikâye" satırı kalkar.
         - Metin kuralı: görselin gösterdiğini yazı tekrar etmez; sayılar yalın ("4 hikâye").
         - **Kendi seçmek isteyen okur (Mehmet sordu, 25 Ara 00:21).** 1–25 Aralık'ta dönen kullanıcı-günlerin %28'inde (163/575) raftan hikâye açılmış. Bu yüzden: (1) okurun yarım bıraktığı, yolculuk dışı bir hikâye varsa büyük kartta O çıkar ("Kaldığın yerden"), bitince yolculuk geri gelir; bugün `ContinueReadingCard` yalnız yolculuk yokken çiziliyor. (2) Kartın hemen altındaki ilk raf okurun seviyesinden hikâyeler olur, bugün okuyabildikleri önde. (3) Kart ekranı doldurmaz: 360×640'ta bile altındaki rafın başlığı ve kapakların üst kenarı görünür; gerekirse kart 340 pt'nin altına iner. (4) Yolculuk dışı okumak yolculuğu bozmaz: yer, avatar ve eşya aynen durur; "geri kaldın" benzeri söz yok. Ölçü: raftan açma %28'in altına düşerse kart küçültülür.
         - **Kart hep aynı kalmasın (Mehmet, 25 Ara 00:23).** Yerleşim sabit, içindeki hikâye değişir: (1) sıradaki durak Premium kilitliyse büyük kartta okurun seviyesinden bugün ücretsiz okuyabildiği hikâye çıkar; yolculuk şeridi altta, kilitli durağıyla kalır ve Premium oradan açılır. Premium okurda değişmez. (2) Okur aynı kartı 3 ayrı günde görüp açmadıysa kartta seviyesinden başka bir hikâye çıkar; yolculuk şeritte bekler. 3 gün ilk tahmin, veriye göre ayarlanır. (3) Yolculuk bitince kart yeni yolculuğun ilk hikâyesine geçer. SALT OKUMA: Premium kilitli durakta bekleyen kaç ücretsiz okur var, son 14 günde kaçı döndü, `journeyLocked` ekranından kaç satış geldi?
      - **(c) Ödül ekranı.** Görsel: `raporlar/2026-12-24_uzun_yolculuk_ve_odul.jpg`; tanım `raporlar/2026-12-24_yolculuk_arastirmasi.md`. Aynı boyama dilinde kutu, açılış en çok 1,5 sn ve dokununca atlanır, eşya kendiliğinden takılır (çıkarma Eşyalarım'da), tek söz "Atkın hazır", altında yeni yolculuk ve "Yeni yolculuğa başla", "Arkadaşına göster". `journeyStarterDoneBody` cümlesi DEĞİŞMEZ.
         - **[KARAR · Mehmet 25 Ara 23:24: "tamam onaylandı"] Yolda eşya yerine SÜRPRİZ KUTU.** 24 Ara 23:50'deki "yolun ucunda yalnız eşyanın kendisi durur" kararının yerine geçer.
           - Eşya kuralı aynı: gözlük 2. hikâyede, atkı/çay/kahve yolculuk sonunda. Hepsinde kutu. Yolculuk sayfası ve bitiş ekranı aynı çizimi kullanır (ana sayfa şeridinde kutu yok, Mehmet 26 Ara 03:51).
           - Kutu ara sıra hafifçe titrer; ödülden önceki son hikâyede kapak aralanır, ışık sızar. Yazı yok, ekran okuyucuda yalnız "Sürpriz kutu".
           - Bitince kutu açılır, eşya doğrudan avatara takılır, tek söz "Gözlüğün hazır". Eşyalarım'daki kilitli eşyalar da adını ve resmini söylemesin.
           - İçerik sabit: rastgele değil, parayla satılmaz. Açılış en çok 1,5 sn, dokununca atlanır.
           - Dikkat: gözlük küçük avatarda zor görünüyor; takılma anında avatar büyüsün.
           - Çalışan örnek: `raporlar/2026-12-24_yasayan_yolculuk_ornek/index.html`. 19(c) ile yapılır, #55 bunu beklemez, 27–30 bitmeden başlamaz.
           - Ölçü: 2→3 geçişi. Taban, beklemesiz yolculuktan (#91) sonraki sayı olmalı.
      - **(d) Kariyer:** alttaki koyu şerit yerine "Sıradaki hikâye" düğmesi; rütbe kutlamasının düğmesi kariyer yerine sıradaki hikâyeyi açar; bayrak yerine okurun avatarı; okura görünen ad "Rütben" (hikâye yolculuğu "yolculuk" kalır). Eşikler (20/350) bu işin parçası DEĞİL.
      - Ölçü (önce → sonra 14 gün): dönen kullanıcı-günde hikâyeye başlama %74, aynı gün bitirme %41, kart dokunuşu %58; kutlamadan sonra 5 dk içinde okuma 6/30.
   20. **Panelde "aktif gün" kayıttan önceki günleri de sayıyor (Mehmet sordu, 25 Ara 00:15; sunucu, küçük).** Neden: `raporlar/2026-12-25_kesfet_profil_belge_sinav.md` madde 1. Hata değil: uygulamayı kayıttan önce açanların olayları hesap açılınca geliyor.
      - (a) Kullanıcılar listesinde ve ayrıntıda aktif gün kayıt gününden (TR) itibaren sayılsın; önceki açılış varsa yanında "ilk açılış: 21 Ara" yazsın. Olaylar silinmez.
      - (b) `LifecycleStageService` ve tutma hesabı aynı günleri sayıyor mu? Sayıyorsa aynı kural; kaç hesabın aşaması değişiyor, yaz.
      - (c) SALT OKUMA: Firebase'de 1 Ara'dan beri ilk kez açan kaç kişi, aynı dönemde açılan kaç hesap? Tanıtımı bitirmeden gidenleri panel göremiyor. PR gelir; canlı "yap" ile.
      - **[PR HAZIR 25 Ara: backend #93, `raporlar/2026-12-25_aktif_gun_kayittan.md`]** (a) liste ve ayrıntı kayıt gününden sayar, "ilk açılış" ayrı yazılır. (b) Kayıp Radarı aynı kural: 22/880 müşteride kayıttan önceki gün var, ~1 hesap döngüden düşer; tutma zaten doğru. "Bugün aktif" düşüşü: tek yol hesap silme (24 Ara 22:27 silme var, 25 Ara'da yok). (c) yapılmadı. Tam paket 2373 geçti.
   21. **[ONAYLANDI, 25 Ara 00:47] Keşfet, profil, belge ve sınav.** Öneri aynı raporda. Şimdi yalnız güncel sürümden ekran görüntüleri: Keşfet (misafir A1), profil (misafir ve kayıtlı), belge tanıtımı, belge kartı.
      - Önce güncel görüntüler, sonra kod. (a) Keşfet okurun seviyesi seçili açılır; "Tümü" yanında; son elle seçim hatırlanır. Hangi hikâyenin ücretsiz olduğu DEĞİŞMEZ (22).
      - (b) **[İPTAL, bkz. 35]** Profil: rozetlerin üstünde bitirilen hikâyelerin kapakları (dokununca hikâye); misafirde ikinci hesap çağrısı (`_saveProgressTile`) kalkar; "Seviyeni yeniden ölç" ve "Seviyeni belgele" tek satır "Okuma seviyen: A2", içinde iki seçenek.
      - (c) Belge tanıtımı: üstte örnek belge (üstünde açıkça "ÖRNEK"), "10 dakika", düğme. Diğer kurallar kaybolmaz: hızlı okuma ve ayda bir kuralı başlamadan hemen önce tek kısa satırda kalır. "Resmî dil sınavı değildir" notu belgede durur.
      - (d) **[İPTAL, bkz. 35]** Belgesi olan okurun profilinde belgesi küçük kart olarak görünür (`asmEntryTileHasCert` metni var, kullanılmıyor).
      - (e) Ölçüm: Keşfet ve profil açılışı, belge oluşturma ve görüntüleme. Kısa seviye ölçümüne dokunulmaz.
   22. **[ERTELENDİ, kod yazma] Ücretsiz/Premium metin ayrımı (Mehmet, 25 Ara 00:34).** Metin düzeltmeleri bitip yeni metinler gelince gözden geçirilecek; o zamana kadar sınırlar ve günlük açma havuzu değişmez. Ölçüt: ücretsiz okurun ayda okuyabildiği toplam kelime; ücretsizler kısalardan. Rapor: `raporlar/2026-12-25_satin_alma_davranisi_ve_ucretsiz_sinir.md`.
   23. **[SALT OKUMA, iş sırasına ara verildiğinde] 11 metnin elle yazılmış kelime anlamları.** Metinler: 120, 127, 960, 1019, 1023, 1024, 1032, 1037, 1045, 1070, 1077. 24 Aralık A1 paketindeki "cümle cümle" tabloyla aynı biçim + quiz soru başına müşteri doğru oranı. `raporlar/veri_2026-12-24_icerik_paketi/` klasörüne ek dosya. Canlıya yazma yok, çeviri ya da ses üretme.
   24. **[#95 BİRLEŞTİ ve canlıda 25 Ara gece (Railway cb7994a3 SUCCESS, /health 200). Kalan: indirilen kitapta uçak modunda cümleye dokunma denemesi (premium cihaz, Mehmet)]** **[ONAYLANDI · Mehmet 25 Ara 18:17: "yeni indirilenler için bu sunucu düzeltmesini de yap" · 27 ve 28'den sonra] İndirilen kitapta cümle çevirisi gelmiyor.** Kanıt (25 Ara, canlı, salt okuma): `offline-bundle` ucu en çok okunan 20 metnin 20'sinde 0 çeviri döndürüyor; aynı metinlerin `manifest` ucunda 566 cümlenin 545'inde kayıtlı çeviri var. Neden: `ReadingTextData.TranslateSentence` yeni kaydı `ReadingTextId` olmadan yazıyor, `OfflineBundleService` ise `ReadingTextId` ile süzüyor. Öneri: paket de `manifest` gibi cümle özetiyle (`TextNormHash`) eşlesin; `ComputeContentVersionAsync` içindeki çeviri sayısı da aynı yoldan sayılsın ki inmiş paketler yenilensin. Ölçü: 20 metinde paket çeviri sayısı = manifest çeviri sayısı. Ek bulgu (25 Ara akşam): `ComputeContentVersionAsync` yalnız çeviri SAYISINI izliyor, metni düzelen çeviri paketi eskitmiyor; uygulama da saklanan `version` değerini hiç karşılaştırmıyor (eski indirmeler yenilenmez, ayrı uygulama işi). Rapor: `raporlar/2026-12-25_ceviri_sistemi_kok_neden_ve_plan.md` §5. **Mehmet 25 Ara 18:08: eski indirilen kitaplar olduğu gibi kalsın; uygulama tarafında yenileme işi YOK.**
      - **[EKİP İNCELEMESİ 25 Ara 21:40]** #95 okundu, temiz. Birleşebilir; canlı kontrolü ekip de yapacak.
      - **Kapsam: yalnız sunucu.** Paket çeviriyi `TextNormHash` ile bulsun (bölümlü ve tek gövdeli metin, ikisi de); sürüm hesabı çeviri sayısının yanında son değişme zamanını da izlesin. `SentenceQuotes.Tidy` kalsın. Paket hazırlanırken DeepL ya da ses ÜRETİLMEZ; kayıtlı olmayan cümle boş kalır. Uygulama değişmez, eski indirilenlere dokunulmaz.
      - Test: paket ve `manifest` aynı metinde aynı çevirileri verir; premium kapısı aynen kalır. Ayrı PR, testler temizse birleştir ve canlıya al; geri alma = tek commit revert.
      - Canlı kontrol: en çok okunan 20 metinde paket çeviri sayısı = manifest çeviri sayısı (25 Ara: 545/566). Sonra bir kitap indir, uçak modunda cümleye dokun: çeviri açılıyor mu.
   27. **[YAPILDI 25 Ara gece, canlıda (Mehmet'in izniyle): 173/173 satır doğrulandı (170 ayrı cümle), yedek `_Backup_SentenceTranslationFix_2026_12_25`, geri alma `_REVERT`; `raporlar/2026-12-25_27_28_24_29_durum.md`]** **[ONAYLANDI · Mehmet 25 Ara 18:08 · eldeki iş bitince İLK SIRA] 173 cümle çevirisini düzelt.** Liste: `raporlar/2026-12-25_ceviri_duzeltme_listesi.csv`, yalnız durum = "uzlaşıldı" satırları. 929/10 ve 1045/40 GİRMEZ.
      - Tek betik + `_REVERT`, önce yedek tablo. Satır `TextNormHash` ile bulunur; kayıtlı metin listedekiyle (baştaki ve sondaki tırnak kırpılarak) aynı değilse betik durur, rapora yazılır.
      - Hash metne bağlı değil: betikten önce 173 cümlenin başka aktif metinde geçip geçmediğini say. Beklenen: yalnız "Click." (830, 1277) ve "All of it." (1276, 854, 1040, 1094). Fazlası çıkarsa o satırı ayır, ekibe yaz.
      - İngilizce metin, ses, quiz değişmez. DeepL çağrısı yok. Bitince canlıdan 173/173 doğrula.
   28. **[(b) CANLIDA 25 Ara 23:24–23:27 (Mehmet'in izniyle, a–f sırasıyla): betik commit; audio-status eksik 4/1/2 → üretim 51 sn → 654/654, 109/109, 805/805. Değişen klip tam 7 (Id 21131, 21180, 26028, 26029, 26036, 26037, 33126), öteki 1.562 klibin kimliği/adresi/özeti aynı. Çeviri tablosu 2770 → 2777 (yalnız 7 yeni), üretimde +0; DeepL 22.828 değişmedi. Ses düzeyi ve hız komşularla aynı aralıkta. Kelime zamanı: Mehmet'in onayıyla `align-word-timings.py --apply --prod --reading-text-id` (1030: 4, 841: 2, 1041: 2; kuru çalışma aynı sayılar) → 8 klip `forced-align`, üç metinde zamansız klip 0 (841/101 dahil, önceden de zamansızdı).]** **[28 KAPANDI · 25 Ara gece]** **[(a) CANLIDA 25 Ara gece (1041 açıklama TR/EN ve özet); (b) BETİK HAZIR, ÇALIŞMADI; (b)'de cümle sayısı değişmiyor, tam 7 klip; (c) ElevenLabs 47.520 karakter kaldı, sıfırlanma 3 Oca; aynı rapor]** **[ONAYLANDI · Mehmet 25 Ara 18:08 · 27'den sonra] P0 düzeltmeleri.** Liste: `raporlar/2026-12-25_p0_duzeltmeleri.csv`.
      - **[EKİP İNCELEMESİ 25 Ara 21:40 · DUR: "Ses üret" düğmesine BASILMAYACAK]** `generate-audio` yalnız ses üretmiyor. `BuildManifestAsync(generateMissing: true)` metindeki **bütün eksik çevirileri de** `TranslateSentence` ile DeepL'e gönderip kaydediyor. Canlı sayım: 1030'da 651, 841'de 107, 1041'de 795 cümle çevirisiz; toplam **1.553 cümle, 116.770 karakter**, tek tek ve sırayla. Yeni 7 cümlenin kaydının olması ötekileri durdurmuyor. Sonuç: bağlamsız (yanlış) çeviriler topluca canlıya yazılır, kota yanar, istek zaman aşımına düşebilir. Komut satırındaki `generate-audio` da aynı yoldan geçiyor.
        1. Küçük sunucu PR'ı: ses üretimi eksik çeviriyi ÜRETMESİN (kayıtlı olanı okusun, yoksa boş bıraksın). Uç ve komut satırı, ikisi de. Test: çevirisiz cümlesi olan metinde ses üretimi DeepL'i hiç çağırmaz.
        2. PR canlıya çıkınca 28(b): gece betik, hemen ardından üç metnin sesi. Önce ve sonra say: çeviri kaydı sayısı yalnız 7 artmalı, yenilenen klip tam 7.
        3. Üretimi editör yapar; yönetici oturumu gerekiyorsa Mehmet'e tek satır yaz.
        - (a) betiği temiz, beklemeden çalışabilir (Mehmet onayladı).
      - (a) 6, 7, 8. satır (1041 açıklama TR, EN, özet): yalnız tanıtım metni, ses yok.
      - (b) 1, 2, 4, 5, 9. satır (1030, 841, 1041): İngilizce cümle + yeni Türkçe çevirisi AYNI betikte. Ardından hemen, metnin bugünkü Google sesiyle yalnız değişen 7 klip (562 karakter). Başka klip üretilmemeli: üretimden önce `audio-status` çalıştır, eksik sayısı beklenenden fazlaysa DUR, yaz.
      - Uygulama tek klibi eksik metinde sesli okumayı bütünüyle gizliyor; metin ile ses arasını dakikalarla sınırla, gece yap. Cümle sayısı değişmez. Değişen cümledeki elle yazılmış kelime balonlarını ve quiz alıntılarını kontrol et. Yedek + geri alma: eski klip kayıtları da yedekte.
      - Bitince: üç metinde klip sayısı tam mı, 7 klip dinlendi mi (komşu cümleyle ses, hız), kelime zamanı var mı.
      - (c) **[CANLIDA 25 Ara gece: tek istek, 73 karakter, ilk denemede temiz (ElevenLabs 32 karakter düştü, 47.488 kaldı). Metin, Türkçe, klip 86105 ve balon 225 tek betikte; yedek + `_REVERT`. audio-status tam, CDN 200. Rapor `raporlar/2026-12-25_ceviri_ve_p0_kapanis.md`]** **[ONAYLANDI · Mehmet 25 Ara 21:24: "yalnızca onaylanan 73 karakterlik ElevenLabs ses üretimine izin veriyorum. Ek üretim veya yeniden deneme gerekirse önce bildir."] 1073, 27. cümle.**
        - Yeni metin: `Twenty-three families, standing in straight lines, smiling at the camera.` Türkçesi: `Düz sıralar hâlinde durmuş, kameraya gülümseyen yirmi üç aile.`
        - **TEK istek, 73 karakter.** Metnin bugünkü sesi, modeli ve ayarları. Otomatik yeniden deneme KAPALI. Hata, zaman aşımı ya da kötü sonuç olursa dur ve yaz; ikinci istek atma. Kotayı istekten önce ve sonra oku.
        - Önce sesi üret, dosyayı denetle (komşu cümlelerle ses düzeyi, hız, baş ve son kesik mi, kelime zamanı). Temizse İngilizce, Türkçe ve klip kaydı TEK betikte birlikte değişsin; böylece dinleme hiç kapanmaz. Yedek + `_REVERT`. Temiz değilse canlıya dokunma.
   29. **[YAPILDI 25 Ara gece: 207/207, 21.620 karakter, ücretsiz plan; kör dosya ve anahtar `raporlar/` altında; değerlendirme ekipte]** **[ONAYLANDI · Mehmet 25 Ara 18:52 (önceki iptalin yerine geçer) · 27, 28, 24'ten sonra] 207 cümlelik DeepL deneyi (A/B).** Mehmet: "Ek ücret oluşturma. Rastgele 50'yi ayrı raporla. Canlı çeviri kayıtlarına yazma."
      - **[SONUÇ 25 Ara 21:40]** B kazandı, üç ölçüt de tuttu: `raporlar/2026-12-25_deepl_deneyi_sonuc.md`. Sunucuda B'ye geçiş onaylandı: madde 30.
      - **Ön şart:** hesap ücretsiz plan (anahtar `:fx` ile bitiyor) ve kalan kota en az 100.000 karakter. Biri tutmuyorsa BAŞLAMA, ekibe yaz. İstek yalnız `api-free` adresine gider; 403/456'da ücretli adrese geçme, dur.
      - **Örnek hazır, değiştirme:** `raporlar/2026-12-25_deepl_deneyi_ornek.csv` (107 hatalı, 50 doğru, 50 rastgele; tohum 20261225).
      - **A:** bugünkü istek (yalnız cümle). **B:** aynı cümle + `context` = başlık + önceki 3 + sonraki 2 cümle. Başka ayar değişmez. Toplam 21.620 karakter (kotanın yaklaşık %4'ü).
      - Sunucunun çeviri yolunu KULLANMA (kaydediyor). Ayrı betik; canlıdan yalnız okuma, çıktı yalnız dosyaya.
      - **Kör çıktı:** `raporlar/2026-12-2x_deepl_deneyi_kor.csv`: no, metin_id, ingilizce, ceviri_1, ceviri_2; sıra her satırda kurayla. Anahtar ayrı dosyada (`…_anahtar.csv`). Harcanan karakter ve ortalama yanıt süresi raporda. Değerlendirmeyi ekip yapar, editör puanlamaz.
      - **Önceden yazılan karar ölçütü:** B kabul edilir eğer hatalı 107'nin en az yarısı düzelirse, doğru 50'den en çok 2'si bozulursa ve rastgele 50'de anlam hatası A'dan azsa. Üç grup ayrı raporlanır.
      - **Yalnız salt okuma, 27 ile birlikte:** DeepL hesabının planı ve kotası (`/v2/usage`: `character_count`, `character_limit`; anahtar `:fx` ile bitiyorsa ücretsiz plan). Anahtarı rapora yazma. `DEEPL_ENDPOINT` canlıda tanımlı mı? 66 $ rakamı ücretli plan varsayımıydı, yanlış olabilir.
   31. **[ONAYLANDI · Mehmet 25 Ara 23:42: "güzel plan. hemen planla ve kuyruğa ekle. yeni yıldan önce yayına girmeliyiz." · TARİHLİ İŞ: 28 bitince, 30'dan ÖNCE] Yılbaşı bildirimleri (yalnız sunucu).** Uygulama sürümü ve uygulama içi kutlama bu işin parçası DEĞİL.
      - **Takvim:** 27 Ara PR hazır · 28 Ara ekip incelemesi · **29 Ara canlıda** · 30 Ara kuru çalışma + Mehmet'in telefonuna tek deneme · 31 Ara ve 1 Oca gönderim · 2 Oca rapor. 29 Ara akşamı canlıda değilse ekibe yaz, son gün riskli yayın yapma.
      - **Metin** (sınırlar: başlık ≤22, gövde ≤60):
        | Okurun yerel günü | Varsayılan saat | Başlık | Gövde |
        |---|---|---|---|
        | 31 Ara | 18.00 | Yılın son hikâyesi | Süre 1–5 dk ise "{n} dakikalık. Geri sayıma yetişirsin."; değilse "{hikâye} hazır. Geri sayıma yetişirsin." |
        | 1 Oca | 12.00 | Yılın ilk hikâyesi | "Çayını al, {hikâye} hazır." |
        Ad sığmazsa "Hikâyen hazır. Geri sayıma yetişirsin." ve "Çayını al, hikâyen hazır." {n} hikâyenin gerçek süresi; sabit "2" yazılmaz. Türkçe hikâye adı. Premium, indirim, "kutlu olsun" yok.
      - **Hikâye:** okurun o gün gerçekten açabildiği (`LoadTodaysStoriesAsync`). Yarım kalan 5 dakikadan kısaysa o, değilse sıradaki. Açabildiği hikâye yoksa bildirim gitmez.
      - **Saat:** okur kendi saatini seçtiyse o saat; seçmediyse tablodaki. 09–23 sessiz saat kuralı aynı.
      - **Günde en çok 1:** özel gün adayı olan okura o gün başka tür (seri, okuma saati, kelime, quiz…) GİTMEZ; yoksa sabah giden bildirim akşamki hakkı yer. Yalnız deneme uyarısı önde kalır. O gün günü tamamlamış okura gitmez.
      - **Kime:** bildirimi açık okurlar + son 60 günde etkin olup ara verenler. Üç cevapsız sınırı ve aynı hikâyeye iki bildirim sınırı bu iki gün için uygulanmaz. **Söz tutulur:** "son bildirim" metninde gerçekten susacağımızı YAZDIĞIMIZ okura gitmez; o cümleyi içermeyen sürümü alana gidebilir (`LastNoticeVariants` sürüm sürüm bakılsın). Pazarlama izni kuralı ve kategori tercihi aynen.
      - **Dokununca:** hikâyenin kapağı açılsın. Yayındaki eski sürümler yeni bildirim adını tanımaz; veri yükünde bilinen `win_back` + hikâye kimliği kullanılsın, kayıtta tür ayrı görünsün.
      - **Kalıcı yapı:** tarih, saat, başlık, gövde tek küçük listede (özel günler). Sonraki gün için yalnız satır eklenir. Yeni tablo ya da panel yok.
      - **Testler:** saat dilimi gün sınırı (31 Ara 23:30 / 1 Oca 00:30); seçilmiş saat; sabah başka bildirim gitmez; günü tamamlayana gitmez; söz verilene gitmez; hikâyesi olmayana gitmez; metin sınırları; 2 Oca'da her şey eski hâline döner. Her gün için okur başına en çok 1 gönderim.
      - **Canlıda `ignoreSchedule` ile tur ÇALIŞTIRILMAZ.** Kuru çalışma yalnız sayı verir: etkin okur, ara veren, söz nedeniyle dışarıda kalan, hikâyesi olmayan; üç örnek metin (kimliksiz).
      - **Ölçü (2 Oca):** gönderilen, dokunan, o gün hikâye başlatan ve bitiren; ara verenler ayrı satır; önceki iki haftanın aynı günleriyle yan yana. Kontrol grubu yok. Geri alma: listedeki iki satır silinir.
      - **[CANLIDA · 26 Ara: #97 birleşti (Mehmet'in sözüyle), Railway 98592da8 SUCCESS, /health 200. Üç düzeltme yapıldı: (1) özel günde kampanya BİLDİRİMİ gitmez, test 31 Ara/1 Oca gitmez, 2 Oca gider; (2) kuru çalışma gerçek alıcıyı sayıyor; (3) yorum yerine alındı. Testler: özel gün + kampanya 34/34; tüm sunucu 2405 geçti, 3 atlandı, 1 düştü (aynı `AdminUsersListTests`, master'da da düşüyor). Kuru çalışma `.env`'e dokunmadan (adres yalnız komutun ortam değişkeni, `.env` olmayan derleme klasöründen): 31 Ara 18:00 GİDECEK 201 (etkin 20, ara veren 181); dışarıda bildirimi/izni kapalı 131, söz 206, hikâyesi yok 5. 1 Oca 12:00 GİDECEK 199 (11 / 188); 130 / 206 / 5. Günü tamamlamış sayısı ancak o gün anlamlı (bugün 0).]**
      - **[KOD HAZIR · 26 Ara gece: DailyEnglish#97, BİRLEŞMEDİ, ekip incelemesi bekleniyor]**
        - Liste `SpecialDays` (`PushText.cs`), tür `SpecialDay`. Dokununca `win_back` + hikâye kimliği; kayıt sürümü `copy_v7:Y1m|Y1s|Y1f|Y2s|Y2f`.
        - Testler: `NotificationSpecialDayTests` 22/22. Tüm sunucu testleri 2401 geçti, 3 atlandı, 1 düştü: `AdminUsersListTests` master'da da düşüyor (testte sabit 24 Ara tarihi, ilgisiz).
        - Kuru çalışma (salt okuma, canlı veri): `dotnet run -- special-day-preview 2026-12-31`. 31 Ara 18:00 TR: etkin 27, ara veren 304, söz nedeniyle dışarıda 207, hikâyesi yok 5. 1 Oca 12:00 TR: 16 / 312 / 207 / 5. Örnek metinler: "Yılın son hikâyesi | 2 dakikalık. Geri sayıma yetişirsin.", "Yılın ilk hikâyesi | Çayını al, Saati Bilen Kedi hazır." Sayılar 30 Ara'da yeniden alınacak.
        - **Söz:** "Bundan sonra yazmayacağız" / "seni dürtmeyeceğiz" yalnız copy_v4–v6'nın E10 ve E14 metinlerinde. copy_v7'nin son hatırlatmaları bu sözü vermiyor, onları alan okura gider.
        - SORU 1: "etkin / ara veren" ayrımını kuru çalışma için son 7 gün diye koydum (yalnız sayım; gönderimi etkilemez). Uygun mu?
        - SORU 2: "Yarım kalan 5 dakikadan kısaysa": kalan süre 1–4 dakika (5 dahil değil) diye okudum. {n} yarım hikâyede kalan süre, sıradakinde tam süre.
        - SORU 3: Sıradaki yoksa ama uzun bir yarım hikâye varsa o önerilir (açabildiği hikâye var, bildirim gider). Uygun mu?
        - SORU 4: Okur birden çok saat seçtiyse (ör. 8 ve 20), gün içindeki ilk seçili saatte gider.
        - SORU 5: Sabah deneme uyarısı giden okur, günde tek bildirim kuralı yüzünden akşam özel gün bildirimini almaz ("yalnız deneme uyarısı önde kalır" böyle okundu).
        - **[EKİP İNCELEMESİ 26 Ara 01:25 · #97 KABUL, iki düzeltme şart]** Kod okundu: metinler, yerel gün, saat, günde bir, söz, hikâye seçimi ve `win_back` yükü tanıma uygun. Cevaplar: 1 uygun · 2 doğru · 3 uygun · 4 uygun · 5 doğru okunmuş, öyle kalsın (deneme uyarısı önde).
          - **Düzeltme 1 (şart), kampanya bildirimi:** `CampaignTriggerService` ayrı yoldan gönderiyor ve aynı günlük hakkı (`LastNotificationSentAt`) kullanıyor. Özel gün öncesi giderse okur o gün yılbaşı bildirimi yerine indirim bildirimi alır. Okurun yerel günü `SpecialDays` listesindeyse kampanya BİLDİRİMİ gitmesin (`SpecialDayFor`); uygulama içi kampanya değişmez. Test: 31 Ara ve 1 Oca'da gitmez, 2 Oca'da gider.
          - **Düzeltme 2 (şart), kuru çalışma sayıları gerçek alıcıyı göstersin:** bugünkü 331 ve 328, bildirimi ya da telefon izni kapalı okurları da sayıyor (gönderimde eleniyorlar). Ayrı say: bildirimi/izni kapalı, günü tamamlamış, **gerçekten gidecek**. Etkin ve ara veren ayrı.
          - **Düzeltme 3 (küçük):** `ShortUnfinishedMinutes` eklenince `TodaysStories`'in açıklama yorumu yanlış satırın üstünde kaldı; yerine al.
          - **`.env` bir daha canlıya çevrilmez.** Canlı adres yalnız o komutun ortam değişkeni olarak verilir, dosyaya yazılmaz; 30 Ara kuru çalışması da böyle. (Ekip baktı: dosya şu an yereli gösteriyor.)
          - **Birleştirme:** düzeltmeler + testler geçince, Mehmet'in sözüyle birleştir ve canlıya al (en geç 29 Ara). Yeniden inceleme beklemez; ekip canlı kodu sonra okur.
          - **30 Ara denemesi:** Mehmet'in telefonunda, mağazadaki sürümle, uygulama TAMAMEN KAPALIYKEN de dokun. Kapalıyken açılışta hikâyeye gitme düzeltmesi (Flutter #53) yalnız 1.0.7'de; mağaza sürümünde ana sayfa açılabilir. Ne açıldığını yaz. Ara verenlerin çoğu böyle gelecek; 2 Oca ölçümünde "dokundu" ile "o gün hikâye başlattı" bu yüzden ayrı okunur.
          - **Sıra:** 31'den sonra **32 (alt bar)**, sonra 30. (Raporda "ardından 30" yazıyor; kuyruktaki sıra geçerli.)
   32. **[ONAYLANDI · Mehmet 26 Ara 00:50: "tamam yap." · 31'in kodu incelemeye gidince; 30'dan önce] Alt bar düzeltmeleri (uygulama, `chore/release-1.0.7-54` dalına PR).** Görseller, efekt videosu ve simgelerin SVG'leri: `raporlar/ekran_2026-12-26_alt_bar/` (1, 2 ve 3 onaylanan hâl; 0 yalnız bugünkü durum için). Yer: `lib/main.dart` `_GlobalBottomNav`, `_NavCountBadge`, `_ProfileAvatar`. **Kaydırınca küçülme efekti KALIYOR** (Mehmet 25 Ara 23:57: "efekt kalacak").
      - **ÖNCE BU, yolculuk kartı oynamasın:** `home_page.dart`'ta `heroHeight` `bottomPadding`'e, o da barın o anki yüksekliğine bağlı. Hesaba göre bar küçülünce kart 28 pt'ye kadar uzuyor (13 mini 28, iPhone 15/16 23, 13/14 19; koddan hesaplandı, cihazda doğrula). Kart boyu ve sayfaların alt boşluğu her zaman AÇIK barın yüksekliğiyle hesaplansın; Keşfet, Kelime ve Profil'de de kayma olmasın.
      - **Ölçüler (açık → küçük):**
        | | Açık | Küçük |
        |---|---|---|
        | Bar yüksekliği / yan boşluk | 76 / 16 (aynı) | 52 / 30 (aynı) |
        | Simge | 26 | 24 |
        | Karakter | 30, gri halka yok | 28 |
        | Seçili zemin | 66 × 58, r22 | 54 × 42, r22 |
        | Rozet / yazısı | 17 / 10,5 | 15,5 / 9,5 |
        | Yazı | 10,5, w600 (seçili w700), satır 13,5 | yok |
        Dar ekranda (320–360) seçili zemin kendi sütununu aşmaz. "Ana Sayfa"daki y ve "Keşfet"teki ş kuyruğu kesilmez. Beş yazı aynı hizada.
      - **Renk:** bar beyaz %90 · seçili zemin #FFEBD0 · seçili simge #FF9500 · seçili yazı #1D1D1F · pasif simge ve yazı #5F5F64 · sayı rozeti #C2410C, beyaz yazı. Profil seçiliyken karakterin çevresinde 2 pt turuncu halka. Yeni rozet noktası (kırmızı) kalır.
      - **Simgeler (Material Symbols Rounded, 500; seçiliyken dolu):** Ana Sayfa `home`, Keşfet `menu_book`, Kelime `style`, Quiz `contact_support` (soru işaretli baloncuk; yazı kaybolunca Kelime'yle karışmasın). Yeni paket ekleme; SVG'leri kullan.
      - **Efekt:** 240 ms aynı. Yazı ilk %40'ta tamamen silinir, yüksekliği ancak ondan sonra kapanır; harf ortadan kesilmez. Aynı yönde 24 pt kaydırmadan başlamaz (iki yönde de); sayfa başında bar her zaman açık. Telefonda "hareketi azalt" açıksa geçiş animasyonsuz.
      - **Değişmeyecek:** beş sekme ve adları, dokunma alanları, rozet sayılarının mantığı, erişilebilirlik etiketleri, Quiz'in ayrı sayfa açması.
      - **Testler:** bar küçülürken kart boyu ve kaydırma konumu değişmiyor; 10 pt kaydırmada bar küçülmüyor; beş yazı aynı hizada; 320, 360, 390 ve 430 genişlikte taşma yok.
      - **Görüntü (ekip incelemesi):** 390 ve 360 genişlikte açık, küçük ve koyu kapak üstünde; Ana Sayfa, Keşfet, Profil seçili. Yolculuk kartının boyu iki hâlde yazılsın.
      - **Bitiş:** ekip incelemeden birleştirme. Mehmet yeni ana sayfayı telefonunda denemeden önce hazır olmalı. **Mağazaya sürüm gönderilmez.**
      - **26 Ara, editör: KOD HAZIR, ekip incelemesinde.** Flutter #56 (`feat/bottom-bar-polish` → `chore/release-1.0.7-54`), birleştirilmedi.
        - Kart: gövdenin alt boşluğu her zaman açık barınki (cihaz + 92). Kart boyu iki hâlde aynı: 13 mini 398, 13/14 433, 15/16 429 (önce küçük barda 426 / 452 / 452). Keşfet, Kelime, Profil de aynı kökten düzeldi.
        - Simgeler SVG'lerdeki yollarla çiziliyor (paket yok, küçük yol çözücü). Efekt videodaki gibi: önce yazı söner, sonra küçülür. 24 pt eşiği iki yönde; sayfa başında açık; hareketi azaltta animasyonsuz.
        - Testler: yeni 39 test geçti; tam takım 1699 geçti (ilk koşuda ilgisiz 4 hata çıktı, tekrarda çıkmadı).
        - Görüntü: `raporlar/ekran_2026-12-26_alt_bar/editor/alt_bar_390.png`, `alt_bar_360.png` (testte Inter ile çizildi; cihazda henüz bakılmadı).
        - SORU: Bar testler için `main.dart`'tan `lib/core/widgets/global_bottom_nav.dart`'a taşındı (avatar resmi `main.dart`'ta kaldı). Uygun mu?
        - **[EKİP İNCELEMESİ 26 Ara 03:25 · Flutter #56 KABUL, bir küçük düzeltme]** Kod ve iki görüntü okundu. Ayrı dosya uygun. Kart boyu, 24 pt eşiği, önce yazı sonra küçülme, renkler ve simgeler tanıma uygun.
          - **Düzeltme:** 360 genişlikte seçili zemin barın kenarına yapışıyor (Ana Sayfa'da sol, Profil'de sağ). Üst sınır `constraints.maxWidth` yerine `constraints.maxWidth - 6` olsun (her yanda 3 pt). 390 ve üstünde 66 aynen kalır. 320'de de yazı kesilmesin.
          - **Birleştirme:** düzeltme + testler geçince, Mehmet'in sözüyle sürüm dalına birleştir.
          - **Telefonda bakılacak:** tilkinin arkasındaki renkli daire (test görüntüsünde yok; test resmi düz çiziyor, uygulamada `ReaderAvatarView` daireyi çizer) ve gölgenin yumuşaklığı (testte sert).
          - **Sonra, 30'dan ÖNCE:** sürüm dalını Mehmet'in telefonuna kur (mağaza ya da TestFlight değil, doğrudan). Bakılacaklar: yeni ana sayfa, alt bar ve kaydırma efekti, uçak modunda yeni indirilen kitap, uygulama kapalıyken bildirime dokunma. **Yılbaşı bildirimi denemesi (30 Ara) mağaza sürümüyle yapılacaktı:** bu kurulum onun yerine geçerse, mağaza sürümü ayrı bir cihazda ya da simülatörde denensin.
        - **26 Ara, editör: DÜZELTME + BİRLEŞTİ.** Seçili zemin sütunun iki yanında en az 3 pt boşluk bırakıyor (testli). Not: 390'da sütun 71,6 olduğu için zemin 65,6 oluyor (66 değil); 393 ve üstünde 66. Tam takım 1699 geçti. #56 sürüm dalına birleşti (`04fcf582`).
        - **Telefon kurulumu HAZIR, kurulmadı (Mehmet'in sözünü bekliyor).** `chore/release-1.0.7-54` release derlemesi (1.0.7+54, geliştirici imzası, telefon profilde). Aynı uygulama kimliği: mağaza sürümünün yerine geçer. Bildirim jetonu geliştirme ortamına döner; 30 Ara yılbaşı denemesi bu telefonda mağaza sürümüyle yapılamaz.
        - **26 Ara 03:40, editör: KURULDU** (Mehmet: "evet kur"). Telefondaki 1.0.6 (53) mağaza sürümünün üstüne 1.0.7 (54) kuruldu. Bakılacaklar Mehmet'te.
   35. **[İPTAL · Mehmet 26 Ara 04:17: "profil ekranlarında görsel düzenleme yapma daha kötü olmuş. bu alan kalsın."] Profil ekranı OLDUĞU GİBİ KALIR.** Yeni düzen yapılmaz. 21(b), 21(d) ve 34(b) de düştü. Profil ekranına yalnız hata düzeltmesi girer; 34(a) yazı tipi düzeltmesi bütün uygulamada olduğu için burada da görünür, yerleşim değişmez.
   34. **Ekran incelemesi, net düzeltmeler (26 Ara; gerekçe ve kanıt `raporlar/2026-12-26_ekran_incelemesi.md`).** Düzen değişikliği yok; profil ekranı olduğu gibi kalır (35).
      - (a) **ÖNCE: Inter kalınlıkları gerçek olsun.** Tek değişken dosya var, `fontWeight` 600+ yapay kalınlaşıyor. Uygulama geneline tek yerden çözüm (sabit 500/600/700/800 kesitleri `pubspec`e ya da ortak çözüm); ~600 yere tek tek `fontVariations` yazma. Genişlik değişir: taşma testleri ve 360 genişlik yeniden. Önce/sonra görüntü: ana sayfa, profil, quiz, Kelime. 36(a)'daki yazı tipi maddesi buna taşındı.
      - (b) **[İPTAL, bkz. 35]** Profil rozetleri: önce kazanılanlar (en yeni önde), sonra en yakın olanlar; "Gizli Rozet" önizlemede çıkmaz.
      - (c) Misafir, Ayarlar'da Bildirimler ve Dil'i görsün. Hesaba bağlı bir ayar varsa yalnız o gizlensin; neden gizlendiğini önce koddan yaz.
      - (d) Bildirimler: "Push bildirimleri" → "Telefon bildirimleri", altı "Hepsini buradan açıp kapatabilirsin". Anahtar değişince kendiliğinden kaydedilsin; olmazsa kaydetmeden çıkarken kaybolmasın.
      - (e) Bitiş kartı ve quiz sonunda Türkçe ad (varsa) önde. Ana sayfadaki quiz satırında "süre yok" kalksın.
      - (f) Metinler: "siz"li satırlar "sen" olur (hukuki sayfalar hariç); "Gecikmiş! Hemen çalışın" ve "Bu kelime tekrarı geçmiş!" yerine "Bu kelime tekrarını bekliyor."; okurun okuduğu her şey "hikâye" (bölümlü diziler "bölüm"). Tam listeyi eski → yeni tablo olarak rapora koy, ekip okuyunca birleşir.
      - (g) SALT OKUMA: liderlik rozetleri bugün kazanılabiliyor mu; "Profil herkese açık" anahtarının işlevi var mı? İkisi de yoksa kaldırma önerisi yaz.
   36. **[eski numarası 33; editörün 33'ü (ertesi gün dönüş) ile çakıştığı için değişti] Quiz ekranları ve selam (Mehmet'in telefon görüntüleri, 26 Ara 03:43–03:45, 1.0.7+54).**
      - **(a) Net düzeltmeler, kodla:**
         - **[Mehmet 26 Ara 03:51: "ana sayfadaki yolculukta gözlük vs olmasın. gereksiz ayrıntı."]** Ana sayfadaki yol şeridinden sıradaki eşya (gözlük) ve sondaki eşya kalkar; yerlerine kutu da konmaz. Kalan: yol, duraklar, avatar. Şerit yine yolculuk sayfasını açar. 19(b)'deki "sıradaki eşya, sondaki eşya" ve titreme tanımının yerine geçer. Ekran okuyucu etiketinden de eşya düşer. Görünüş: `raporlar/2026-12-26_ana_sayfa_selam/oneri.png`.
         - Yarı kalın Inter yazılar yapay kalınlaşmış görünüyor ("Günün Quizi", "Bu hafta", "Sıradaki hikâye"); "Alıştırmaya geç" ve "Daily English" düzgün. Görüntüden okundu: 600 ağırlığı `pubspec`te tanımlı mı, koddan doğrula. Eksikse bütün uygulamayı etkiler; ekle ya da var olan ağırlığa geç.
         - Turuncu düğmelerde yazı beyaz; yeni ana sayfadaki gibi koyu olsun.
         - Quiz sonu: "One More Story" yerine Türkçe ad (ana sayfayla aynı alan). Kart ile "Sıradaki hikâye" düğmesi aynı yere gidiyorsa tek öğe olsun: kart, içinde düğme.
         - Quiz girişi: "Yaklaşık 2 dakika, süre yok" çelişkili. "Bugün herkese aynı 10 soru. Yaklaşık 2 dakika." olsun.
         - Paylaşım kartları (17): Instagram düzenleme ekranının düğmeleri kartın sağ %14'ünü, üstten yaklaşık %2–36 arasında kapatıyor (bugünkü "#87" altında kalıyor). Bu bantta yazı genişliğin %84'ünü geçmesin; QUIZTIME bandı da buna göre daralsın. `share_card_crop_test`e eklenir.
      - **(b) [ONAYLANDI · Mehmet 26 Ara 04:06: "tamam bu oldu" · 36(a) ve 36(c) ile aynı adım] Quiz girişinin görünümü (Mehmet'in 26 Ara 04:00–04:04 düzeltmeleriyle, SON HÂL).** Görsel `raporlar/2026-12-26_quiz_girisi/oneri.png`, ölçüler `i.html` (390×844). Yukarıdan aşağı: kapat, QUIZTIME bandı, hafif eğik krem kartta (`#FDEEDC`, beyaz değil) tek kelime, iki koyu şık, gün gün hafta satırı (seri sayacı bu; sağ üstte alev YOK), "Herkese aynı sorular", dar "Başla" düğmesi. YOK: resim, tarih, seviye ve tür, örnek cümle, süre, "Alıştırma" (girişi quiz sonundaki "Alıştırmaya geç"; başka girişi var mı, koddan yaz).
         - Kelime günün setinden, doğru cevap işaretlenmez; Türkçesi İngilizcesiyle aynı olan ("park", "sextant") seçilmez. Uzun kelimede punto küçülür. Şıklar: doğru + aynı sorunun gerçek yanlış şıklarından biri, yeri gün boyu sabit; anlam virgüllüyse ilki; "mi/mı/mu/mü" ünlü uyumuna göre.
         - Şıkka dokunmak da quizi başlatır; bu kelime ilk soru olur ve dokunulan şık cevabı sayılır. Soru sırası ve puanlama buna uygun mu önce koddan bak; değilse dokunuş yalnız başlatır, yaz.
         - 360×640'ta düğme kaydırmadan görünür. Bugünün quizi çözülmüşken ne göründüğünü önce koddan yaz.
      - **(c) [ONAYLANDI · Mehmet 26 Ara 03:53: "olur onaylandı" · 36(a) ile aynı PR] Ana sayfa selamı.** Mehmet 26 Ara 03:50: selam metinleri bugünkü gibi KALIR, sonuna saate uygun görsel gelir. Görsel: `raporlar/2026-12-26_ana_sayfa_selam/oneri.png`, çizimler aynı klasörde SVG (sabah, gun, aksam, gece). Sayfanın üstündeki zemin rengi de saate göre hafifçe değişir. Metinler koddakiyle aynı kalır; örnekteki "İyi günler" koddan doğrulanmadı. Uzun adda ad kısalır, görsel ve seri kalır. Görsel açılışta bir kez hafifçe yükselir (600 ms), hareketi azaltta durağan; ekran okuyucu görseli okumaz.
      - **(d) Salt okuma, içerik:** bugünün setinde (#87) A1 "box", "house" ile B2 "sextant" yan yana; "sextant → sekstant" anlamı öğretmiyor, "park → park" kolay puan. Böyle kaç kelime var (Türkçesi aynı ya da neredeyse aynı), listele; değişiklik yok.
   38. **[YAPILDI · 26 Ara, editör: `raporlar/2026-12-26_kim_geri_geliyor.md`. Son 7 gün 140 etkin = 55 yeni + 85 eski; eski hesapların %10'u geliyor (22–28 Kas %22); 55/85 haftada 1 gün. 52+ iOS'ta ilk hikâyeden sonra hiç ekran görmeyen 11 kişiden 1'i ertesi gün döndü (50'de 30/80): 39'un dayanağı zayıf, rapordaki SORU'ya bakın. İlk hikâye sonrası ödeme ekranından satış 0. "Yarın açılır" sebep değil. Crashlytics 30 gün işlenmiş çökme yok, 6 çökme dSYM eksik. App Store aramada gösterim -%35, sayfa→indirme aynı.]** **Kim geri geliyor, kim gelmiyor (salt okuma; müşteri hesapları, kimliksiz, sayı ve kişi).**
      - (a) **Mehmet'in sorusu:** son 7 günde etkin olanların kaçı son 7 günde kaydoldu, kaçı daha eski? Eski etkinler, 7 günden eski hesap sayısına oranla. Aynı tablo 24 Kas'tan bugüne hafta hafta: etkin · yeni · eski etkin · geçen hafta da gelen · en az bir hafta aradan sonra dönen · eski etkinlerden o hafta hikâye bitiren.
      - (b) Eski etkinlerin alışkanlığı: haftada kaç gün geliyor (1, 2–3, 4+), ne yapıyor (hikâye, quiz, kelime), kaçı ödeyen.
      - (c) **Ertesi gün telefonda ne oluyor:** 52+ ile ilk gün hikâye bitiren iOS okuru. Ertesi gün giden her bildirimin metni ve saati; ilk gün okuduğu saatle farkı; dokununca açılan ekran; aynı tablo 5–13 Ara. Kod: bildirim saatinin nasıl seçildiği.
      - (d) İlk hikâye bittikten sonraki 10 dakika, 50 ve 52+ yan yana: kutlamayı görenlerden kaçı "Devam"dan sonra sıradaki hikâyeyi açıyor, kaçı uygulamadan çıkıyor (`ms_on_screen`, `via`, sonraki olay).
         **Genişletme (Mehmet 26 Ara 11:25: "okuma yolculuğu mu sorun oldu, kullanıcıyı kısıtlamış olabilir miyiz?"):** Yolculuk 1.0.4'te (Kasım) vardı, 14 Ara'da gelen yeni kısıt yok; ama 1.0.5+52, ilk hikâyenin sonuna üst üste ekran ekledi: seri kutlaması (632aa210, 1c9b5909), avatar seçimi (07761b2e), "Yarın bu saatte hatırlatalım mı?" (f9af3c19), ilk gün ödeme ekranı (f02f2c4a). İlk hikâyeyi bitirenlerin **gördüğü ekran sayısı ve sırası** (0, 1, 2, 3+) → ertesi gün dönüş, iOS ve Android ayrı. İlk hikâye sonrası ödeme ekranından kaç satış geldi?
      - (d2) "Yarın açılır"a ilk gün takılan ve takılmayan bitirenlerde ertesi gün dönüş, 5–13 ve 14–24 Ara. #91'den (25 Ara) sonra aynı gün 2. ve 3. durağı açan kaç kişi?
      - (e) **Uzun kullanıp almayan:** 4+ hikâye bitirmiş ya da 4+ gün gelmiş okur: kaç kişi, ödeme ekranını en son ne zaman ve nerede gördü, hâlâ geliyor mu.
      - (f) Crashlytics: 52 ve 53'te iOS açılış çökmesi.
      - (g) App Store araması da yarılandı (68/9 gün → 40/11 gün; günde 7,6 → 3,6). App Store Connect'ten aynı iki dönem: aramada gösterim, sayfa görüntüleme, indirme. Gösterim mi düştü, sayfadan indirme mi? Instagram'da görüp adını arayanlar da burada sayılır.
   43. **[ERTELENDİ, YAPMA · Mehmet 26 Ara 13:08: "ücretsiz kısım iyise herhangi bir rapor göndermeyelim." Ücretsiz kısım bugünkü gibi kalır; 22 açılınca birlikte bakılır.]** **Ücretsiz kısım ve uzun okurlar (Mehmet, 26 Ara 13:03 · salt okuma; müşteri, kimliksiz; 42'den sonra, 18'den önce).** Dayanak: `raporlar/2026-12-26_ucretsiz_kisim.md`. Kod, sınır ve ödeme ekranı değişmez (22 ertelendi). Çıktı: `raporlar/2026-12-26_ucretsiz_kisim_olcum.md`. 40(e) buraya taşındı.
      - (a) **Kural, sunucudan:** `EntitlementConstants` ile uygulamadaki sayılar aynı mı (25 çeviri, 15 kelime, günde 1 hikâye)? Çeviri sınırında her dokunuş mu sayılıyor, hangi hikâyelerde sayılmıyor? Seviyeye göre bugünkü ücretsiz hikâye (her zaman açık, havuz, yolculuk) ve toplam kelime; her gün gelen okurun kaç günde bitirdiği.
      - (b) **Sınıra takılanlar** (kilitli hikâye, defter, çeviri, "yarın açılır" ayrı): kişi, seviye; o hikâyeyi bitirdi mi, aynı gün çıktı mı, ertesi gün ve 7 gün içinde döndü mü, ödeme ekranını gördü mü, abone oldu mu. Yanına aynı gün aynı sayıda hikâye okuyup takılmayanlar.
      - (c) **Günlük dokunuş dağılımı:** 0, 1–5, 6–10, 11–20, 21–24, 25+; ilk yolculuk dışında.
      - (d) **4+ hikâye bitirip almamış 57 kişi, kişi başına bir satır (K1, K2…):** seviye, hesap yaşı, etkin gün, biten hikâye, dokunuş, defter, quiz, kilitliye dokunma, takıldığı sınır, ödeme ekranı (kaç kez, nerede), satın almaya bastı mı, son görülme. Sonra gruplar: istedi alamadı · sınırı hiç görmedi · ücretsiz yetti · okumayı bıraktı.
      - (e) **İkinci teklif:** `starterComplete`, `journeyLocked`, `thirdTextFinished` için gören, basan, abone olan; ilk yolculuğu bitirip teklifi görmeyen kaç kişi, neden.
      - (f) **Deneme:** ödeyen 13 ile ödemeyen 20 yan yana: deneme süresinde etkin gün, biten hikâye, ilk 48 saatte okuma, iptal günü.
      - (g) **Satın almaya basıp tamamlamayan 38 uzun okur:** hangi plan, hangi platform, mağaza hatası mı vazgeçme mi, sonra yine geldi mi.
   45. **[YAPILDI · 26 Ara, editör: `raporlar/2026-12-26_kilitli_hikaye_45.md`. (g) 151'in 60'ı yalnız havuz sayfası (düğme "Bugün aç"); düzeltilmiş huni 92 / 17 / 75 (basma %18). 94 ayrı sayım (`limit_reached`, dizi ve okuyucu dahil; 74'ü Premium hikâyede). (m) iPhone'da evet: sabit bayrak herkese 7 gün diyor; eklentide `isIntroductoryOfferEligible` var. Android'de Play süzüyor (belgeye göre, doğrulanmadı). Sunucu `trialState` yalnız son aboneliğe bakıyor. "Premium'la oku" olayı 1.0.5'ten beri hiç gelmiyor, (h) 52+ için ölçülemiyor. Denemeler: onboarding 9/21 ödedi, kilitli ve yolculuk 0/4. Maliyet karar kaydında: deneme hakkı ~1,5 gün, kilitli sayfa ~1–1,5, serbest sıra ~3–4.]** **Kilitli hikâyeye dokunup abone olmayanlar (Mehmet, 26 Ara 16:13 · salt okuma; müşteri, kimliksiz; KODLAMA YOK).** Dayanak: `raporlar/2026-12-26_kisisel_yolculuk_degerlendirmesi.md` Ek 2. 44(f) henüz yapılmadıysa burada birlikte.
      - (a) Kasım–Aralık: kilitli hikâyenin sayfasını açan · düğmeye basan · ödeme ekranını gören · satın almaya basan · deneme · ödeyen. Hesap yaşına göre (ilk gün, 2–7, 8+) ve platforma göre.
      - (b) Basmadan çıkanlar 10 dakika içinde ne yaptı: ücretsiz hikâye okudu, başka kilitliye baktı, uygulamadan çıktı. Ertesi gün ve 7 gün içinde döndü mü.
      - (c) Kişi başına bakılan farklı kilitli hikâye: 1, 2–3, 4+; her grupta abone olan. En çok bakılan 10 kilitli hikâye.
      - (d) Denemeye giren yola göre (onboarding, kilitli hikâye, yolculuk, elle) deneme → ödeme, kişi sayısıyla.
      - (e) Satın almaya basıp tamamlamayan 38 uzun okur: plan, platform, mağaza hatası mı vazgeçme mi.
      - (f) = 44(f): 36 deneme okuru ne okudu.
      - **[EK, 26 Ara 16:25 · ortak karar kaydı `ortak/karar_kaydi.md`; hâlâ salt okuma]**
      - (g) **ÖNCE BU: 151 doğru mu?** `BookAccess.openPreview` günlük havuz hikâyesini de "kilitli" sayıyor; o sayfada düğme "Premium ile Oku" değil "Bugün aç". 151'i ikiye ayır: gerçekten yalnız Premium · havuz. 18 ve 133 yalnız Premium olanda yeniden. 94 ile 151'in tarih ve tanım farkı.
      - (h) 18 → 14: 11 Ara'da kalkan ara sayfa (Flutter 3a36c57c) mı? 52+ sürümlerde basan ve ödeme ekranını gören eşit mi.
      - (i) 44'ün grupları (84 / 38 / 37): ikinci hikâyeyi bitirme, D7, deneme, ödeme. 37 kişi sırası gelmemiş durağa hangi yoldan ulaştı. 230 ve 159'un paydası (243 bitirenle farkı).
      - (j) 4. hikâyeden sonra: sonraki yolculuğun ilk durağını açan, başka hikâye okuyan, hiç okumayan. Kendi seçen aynı diziye ya da kitaba döndü mü.
      - (k) İlk teklifi kapatıp en az 1 gün sonra abone olanlar: arada neye dokundu. Onboarding ve kilitli içerikten gelen denemelerin güncel ödeme oranı.
      - (l) Ödemeyen 20 kişi: kapattıktan sonra okuyan var mı, kaç gün. Kapatma zamanı ekipte hazır: ilk 15 dk 5 · 15–60 dk 0 · 1–24 saat 4 · 2–3. gün 4 · sonra 7. Ödeyen ve ödemeyende ikinci okuma günü, içerik türü (yolculuk, dizi, tek hikâye), ses.
      - (m) **Kod sorusu:** iOS ve Android ödeme ekranı, denemesini daha önce kullanmış okura "7 gün ücretsiz" gösteriyor mu? Sunucuda `TrialStarted` geçmişinden "deneme hakkı var" bilgisi verilebilir mi.
      - (m) ekip notu, 26 Ara 18:40: iOS koddan doğrulandı, herkese 7 gün yazıyor. Kalan: Android'de Play'in hakkı bitmiş hesaba teklif verip vermediği ve düzeltmenin maliyeti (`ortak/karar_kaydi.md`). KODLAMA Mehmet'in sözüyle.
      - (n) **Ödeyen 23 kişi (üç ticari soru):** nereden geldiler (platform, Android `utm`, iOS'ta ölçülemiyor), kayıt saati ve günü, seviye, amaç ve ilgi alanı, ilk teklifi kabul mü sonradan mı, ilk 24 saat ve 2. gün okuma, sesli dinleme, quiz, kelime, okuduğu hikâye ve kategori. Yanına aynı haftalarda kaydolup ödemeyenler. 23 kişi küçük: yalnız iki kat ve üstü farkları yaz.
      - (o) App Store Connect'te `ct` kampanya bağlantılarından gelen indirme ve abonelik görünüyor mu (Mehmet'in ekranından bakılır; editör yalnız hangi bağlantıların `ct` taşıdığını listeler).
      - Tekrar çalıştırma yok; ölçülemeyeni "ölçülemiyor" diye yaz.
   44. **[YAPILDI · 26 Ara, editör: `raporlar/2026-12-26_yolculuk_mu_secim_mi_44.md`. Sunucu kaydıyla 243 bitiren: ikinci hikâye sıradaki durak 38 (ertesi gün %34), kendi seçtiği 84 (%42), hiç açmayan 84 (%24); aynı gün açanlarda fark yok (%38 / %30). (e) sıradakini 7 günde açmayan 39'un 10'u (%26) başka hikâye okudu: kural sınırda "serbest bırak"; 13'ü sırası gelmemiş durağa dokundu. Sunucu tamamlanmayı zaten sırasız sayıyor; kilit yalnız `OpenStopAsync`. (d) 52+ düşüşünün açma/bitirme kısmı olay kaybı, ertesi gün dönüş düşüşü gerçek (iOS %35 → %19).]** **Yolculuk mu, kendi seçtiği hikâye mi (Mehmet, 26 Ara 14:43 · salt okuma, kısa; müşteri, kimliksiz).** 18 ve #57'den sonra. Kod, metin, ses ve sıra değişmez; `raporlar/2026-12-26_ilk_yolculuk_onerisi.md` bunun sonucunu bekler.
      - (a) **Adil karşılaştırma:** yalnız ilk hikâyesini bitirmiş okurlar (24 Kas – 24 Ara). İkinci açtığı hikâyeye göre: yolculuğun sıradaki durağı · kendi seçtiği · hiç açmadı. Her grupta kişi, 2–7. günler arasında gelen, 7 günde biten hikâye, ortanca okuma süresi. Seviye ve platform ayrı. İkinciyi aynı gün açanlar ayrı satır (istekli okur etkisi).
      - (b) Yolculukta duran okur sonra katalogdan okudu mu, yoksa uygulamayı mı bıraktı?
      - (c) **Bitirip dönmeyenler:** ilk gün hikâye bitirip ertesi gün gelmeyenlerin son gördüğü ekran, bitişten çıkışa kadar geçen süre, çıkış saati. Dönenlerle yan yana.
      - (d) **50 ve 52+ düzeltmesi:** 41'deki karşılaştırma olay kaybından etkileniyor (Flutter #10). Paydayı olaydan değil hesaptan al, "hikâye açtı"yı sunucu ilerleme kaydından ya da metin isteğinden say; tablo yeniden.
      - (e) **Sırayı değiştirme ihtiyacı (Mehmet, 26 Ara 14:51):** ilk hikâyeyi bitirip ikinci durağı 7 günde açmayanların kaçı başka bir hikâye okudu? Kaçı yolculuk sayfasında sırası gelmemiş bir durağa dokundu (olay varsa)? Kaçı büyük kartı 2+ ayrı günde görüp açmadı, sonra raftan okudu? Kod sorusu: ilk yolculuğun dört durağı artık hak harcamıyor; dördü de herhangi bir sırayla açılsa sunucuda ne değişir, ilerleme ve kutular nasıl sayılır? Yalnız yaz, kodlama.
         - Karar kuralı (ölçümden önce): açmayanların en az dörtte biri başka hikâye okuyorsa sıra serbest bırakılır; altındaysa sorun konu değildir, dokunulmaz.
      - (f) **Denemedekiler ne okudu (salt okuma):** 36 deneme; ilk 24 saat ve 7 günde açtığı ve bitirdiği hikâye, yolculuktan mı kütüphaneden mi, kaçı Premium hikâye açtı, ikinci hikâyeyi açan. Ödeyen ve ödemeyen ayrı. Aylık ödeyen 9 kişi: hâlâ okuyor mu, yenileme açık mı. Gerekçe: `raporlar/2026-12-26_kisisel_yolculuk_degerlendirmesi.md` (fikir aşamasında, KODLAMA YOK).
      - #91 öncesi ve sonrası ayrı; sonrası en az 40 okur olmadan okunmaz.
   42. **[YAPILDI · 26 Ara, editör: `raporlar/2026-12-26_kurtarma_olcumleri_42.md`. (a) 24 hikâye; B1'de 351+ kelime %61; en zayıf 961 %50, 960 %58, 1070 %61. (b) 2. duraktan sonra açmayanların çoğu "yarın açılır"a takılmış; Premium engeli 1. (c) aynı günlerde 1.0.2 kaydı yok; önceki iki haftaya göre iOS %23 → %30, Android %29 → %17. (d) yeni metinler 2,5 gün, fark yok; WinBack 352 kişi, 158'ine 3+ kez, dokunan 10. (e) quiz çözen bitirenler ertesi gün %44, çözmeyen %27; soru başına doğru ölçülemiyor.]** **Kurtarma raporu ölçümleri (Mehmet, 26 Ara 12:47 · salt okuma; müşteri, kimliksiz).** Rapor: `raporlar/2026-12-26_kurtarma_raporu.md`. Sonuçları kendi rapor dosyana yaz, ekip kurtarma raporuna işler.
      - (a) **Bütün hikâyeler:** 10+ başlatanı olan her metin: ad, seviye, kelime sayısı, başlatan, 1. sayfayı geçen, bitiren, oran; 24 Kas'tan beri ve son 14 gün. Seviye içinde uzunluk dilimine göre toplam.
      - (b) **Yolculuk:** her yolculuk ve durak için başlatan, bitiren, sonrakini aynı gün / 7 gün içinde açan, hiç açmayan; geçmeyenin önündeki engel (günlük hak, Premium, yok). İlk yolculuğu bitirenler ertesi 7 günde ne yaptı? #91'den (25 Ara) önce ve sonra ayrı.
      - (c) **Yolculuk dönüşe zarar verdi mi:** 1.0.2 ile 1.0.4 aynı günlerde kaydolanlarda yan yana, platforma göre 1. ve 7. gün dönüş (24 Kas – 5 Ara).
      - (d) **Bildirim:** 24 Ara'daki yenilemeden sonra tür ve metin anahtarına göre gönderim, dokunma, 24 saatte okuma; 30 günlük eski tabloyla yan yana. Aynı kişiye 30 günde kaç "geri dön" gitti; ondan sonra uygulamayı silen ya da izni kapatan var mı?
      - (e) **Günün quizi:** alıştırmadan ayrı (olaylardan), günlük çözen kişi, tekrar çözen, nereden girdiği, yarıda bırakan, 26 Ara setinde soru başına doğru oranı. İlk gün çözen ve çözmeyen, ikisi de hikâye bitirmiş okurlarda ertesi gün dönüş.
   41. **[YAPILDI · 26 Ara, editör: `raporlar/2026-12-26_baslangic_hikayeleri_etkisi.md`. Hikâyelerin payı görünmüyor: sürüm 50'de yeni set eskiler kadar (bitirme %64 / %61, ertesi gün %36 / %26; yeni 25 kişi). Aynı yeni sette 50 → 52+: 1. sayfayı geçme %80 → %62, ertesi gün %36 → %16. Değişiklik 11 Ara 02:23–10:25. 39f: açılış ödeme ekranı 1 Kas'tan beri 135 kişi, abonelik 0.]** **Başlangıç hikâyelerinin etkisi (Mehmet, 26 Ara 12:43: "başlangıç hikâyelerinin bu gerilemede etkisi var mı ölçelim." · salt okuma, kısa).** 1. duraklar 11 Ara'da değişti: A1 124 → 1275, A2 1037 → 1070, B1 1032 → 960.
      - **Asıl karşılaştırma, değişen tek şey hikâye olsun:** sürüm 50'de kalıp 1. durağı YENİ olanlar ile sürüm 50'de 1. durağı ESKİ olanlar. Ters kontrol: 1. durağı yeni olanlarda 50 ile 52+. Değişikliğin canlıya çıktığı saati yaz; ayrım güne göre değil, okurun gerçekten açtığı ilk metne göre.
      - Her grup için, iOS ve Android ayrı, kişi sayısıyla: ilk metni açan · 1. sayfayı geçen · bitiren · aynı gün ikinciyi açan · ertesi gün dönen · 7 gün içinde dönen. Seviyeye göre de (A1, A2, B1).
      - Hikâye başına okuma: süre, sözlüğe bakma, bırakılan sayfa (`reading_abandoned`).
      - Bilinen (ekip, eldeki tablolardan): ilk metni bitirme eski set 45/58 (%78), yeni set 52/73 (%71), fark rastlantı olabilir. 11–13 Ara kaydolanların ertesi gün dönüşü 16/52 (%31), 8–10 Ara 14/42 (%33): hikâyeler değiştikten sonraki ilk üç gün düşüş yok.
      - Sonuç tek cümle: hikâyelerin payı var mı, varsa hangisi. 1070 iyi (19/22), 1275 (22/31) ve 960 (11/20) zayıf görünüyor. Metin değişikliği yapma, öneri yaz.
   40. **[YAPILDI · 26 Ara, editör: `raporlar/2026-12-26_okumadan_cikan.md`. Açılışta 7 günde bir tam ekran ödeme sayfası (`splash_screen.dart:344`): 1 gün gelen 55 eski okurun 33'ü açılışın 3. saniyesinde gördü; 38(e)'deki "onboarding" yeri büyük ölçüde bu ekran (uzun okurların 51/56'sı). Okuyan ve okumayan aynı ekranları görüyor; okumayanların 16/31'i ana sayfadan 10 sn içinde çıkıyor. 401/5xx yok. dSYM: yalnız 52'ninki Mac'te (1 çökme), 50 ve 53 yok. İki SORU raporda.]** **Geri gelip okumadan çıkan okur (salt okuma, 39'un PR'ından sonra).** 38(b): son 7 günde 1 gün gelen 55 eski okurun 36'sı okumadan çıkmış. Bugün elimizdeki en somut kayıp bu.
      - (a) Bu 36 kişi: nereden geldi (bildirime dokunma, simge, link), ilk gördüğü ekran, dokunduğu yer, kaç saniye kaldı, sürüm ve platform. Hangi engelle karşılaştı: kilitli hikâye, günlük hak, ödeme ekranı, oturum kapanmış, yükleme hatası, boş kart.
      - (b) Okuyan 19 kişiyle yan yana: ilk ekranda farklı olan ne?
      - (c) iOS 52+ ikinci gün ilk açılış: açılıştan ana sayfadaki hikâye kartına kadar geçen süre, sunucu hataları (401, 5xx, zaman aşımı), yeniden giriş isteyen var mı; 50 ile yan yana. **Kod farkı da:** 1.0.4 (50), 1.0.5 (52), 1.0.6 (53) arasında ikinci gün açılışını etkileyen değişiklikler: oturum yenileme, ana sayfa yüklenmesi, yolculuğun kaldığı yerden devamı, günlük okuma ve çeviri hakkının sıfırlanma saati, ödeme ekranının açılışta çıkma koşulu. Her satır: ne değişti, hangi commit, okur ne görür.
      - (d) 3 eksik dSYM (52/53 arşivleri Mac'te varsa) şimdi yüklenebilir mi, yaz; yükleme Mehmet'in izniyle. 6 çökme okununca ne olduğu.
      - (e) Ödememiş ama son 7 günde gelen 64 uzun okur: ödeme ekranını son gördüğü yer ve gün. Teklifin hangi anda çıkacağına ekip bundan sonra karar verir; ücretsiz sınırlar değişmez (22 ertelendi).
   39f. **[EKİP İNCELEDİ 26 Ara 15:00: 39e ve 39f temiz, sürüm dalıyla çakışma yok. #57 Mehmet'in "birleştir" sözünü bekliyor.]** **[KOD HAZIR · 26 Ara, editör: #57'ye 0c38d74a. Açılış ödeme ekranı kalktı; `returningRead` hikâye bitip ana sayfaya dönünce, 7 günde bir, ertelenen ekranla aynı tarih. `app_open`: `source` push/icon + `notification_key`; 30 dk dönüş `warm_start`. `link` yazılamıyor: uygulamada derin bağlantı yok. dSYM 52 YÜKLENDİ (Mehmet'in sözüyle). Testler 1718 geçti.]** **[EKİP KARARI, 26 Ara 13:30 · 40'taki iki SORU'ya cevap · #57'ye, 39e ile birlikte; 1.0.7 bunlarla gider]**
      - **Açılıştaki ödeme ekranı kalkar, hikâye bitişinden sonraya taşınır.** `splash_screen.dart:344`teki `PremiumGate.checkAndShow` çağrısı gider; açılışta hiçbir okura ödeme ekranı çıkmaz. Onun yerine: okur o gün bir hikâye bitirip ana sayfaya dönünce, son gösterimden 7 gün geçtiyse bir kez (`_checkDeferredPaywall`in yeri ve kuralları: günde bir tam ekran, `SessionInterrupts`, `FinishInterrupts`). Ertelenmiş ilk gün ekranıyla aynı 7 günlük tarihi kullanır, ikisi üst üste çıkmaz. `incrementLaunchCount`e bağlı başka bir şey varsa açılışta sayılmaya devam eder.
      - Yeni tetik adı `returningRead`; "onboarding" adı yalnız gerçek onboarding ekranında kalır. Olay sunucuda da ayrı görünsün.
      - Testler: 8 gün sonra açılış → ekran yok, ana sayfa; aynı gün hikâye bitip ana sayfaya dönünce → bir kez; ikinci bitişte → yok; Premium okurda → yok; bitirmeden çıkan → yok.
      - **`app_open`a kaynak eklenir:** `push`, `link`, `icon`; bildirimde metin anahtarı da. `LaunchOrigin` hazır. Arkadan öne gelişte de yazılsın (`warm_start`).
      - Salt okuma, 41 ile birlikte: 1 Kas'tan beri açılış ekranından (kayıttan 1+ gün sonra "onboarding" tetiği) kaç kişi gördü, bastı, abone oldu, ödedi. Kod bunu beklemez. Üst sınır biliniyor: ilk 30 dakika dışında başlayan 10 abonelik, 6 ödeyen.
      - Ölçü, yayından sonra 28 gün: haftada 1 gün gelen eski okurda okumadan çıkma (bugün 31/55); bin hesaba düşen ödeme. Ödeme belirgin düşerse geri konuşulur.
      - Dürüst not: okuyanların da 16/24'ü bu ekranı gördü; tek sebep değil. 14 Ara düşüşünü de açıklamıyor, ertesi gün açılışta zaten çıkmıyordu.
      - **dSYM:** 52'nin dosyası Mehmet "yükle" derse yüklenir. 1.0.7'nin arşivi saklanır; yayın adımlarına "dSYM yükle" eklenir.
   39e. **[KOD HAZIR · 26 Ara, editör: 0c38d74a. Hak uygulama arkadan öne gelince, kelime/günün quizi başlayınca ya da gün değişince açılır; test yazıldı. Okuma quizi bitişin parçası sayıldı. Ana sayfa sırası bitince açmıyor: avatar kapanınca bekleyen seri kutlaması ikinci ekran olurdu.]** **[EKİP İNCELEDİ · 26 Ara, #57 / 7186472e · birleştirmeden önce TEK düzeltme]** Akış planla aynı. `FinishInterrupts` hakkı bir kez alınınca bir sonraki hikâye bitişine kadar kapalı kalıyor; `resetForTesting` dışında açan yok. Uygulama arkada açık kalır da okur ertesi gün hikâye yerine quizle serisini artırırsa 3. gün kutlaması ve rütbe penceresi sessizce düşer. Hak yalnız o bitişe ait olsun: okur bitiş ekranından ayrılıp ana sayfadaki sıra bitince ya da yeni bir quiz veya oturum başlayınca açılsın. Test: hikâye bitişi hakkı kullandı → ertesi gün quiz → 3. gün kutlaması çıkar. Koddan başka türlü olduğunu görürsen yaz.
   39. **[KOD HAZIR · 26 Ara, editör: Flutter #57 → `chore/release-1.0.7-54` (7186472e), birleştirme Mehmet'in sözüyle. Kutlama ilk kez 3. gün ("Serin 3 gün oldu."); avatar açılışta yok, ilk günden sonraki ilk bitişte; ertelenen ödeme ekranı ilk gün 2. bitişten sonra; bitiş başına tek ek ekran (`FinishInterrupts`), hatırlatma sorusu yerinde. Not: ilk bitişte hatırlatma çıkarsa o bitişin rütbe/rozet penceresi de düşer (rozet listede kalır). Testler 1710 geçti.]** **İlk gün akışı (kod, 1.0.7 dalına PR). Ekip kararı, 26 Ara; dayanak 37.**
      - Tam ekran seri kutlaması **1. günde çıkmaz**; ilk kez 3. günde (2. gün yalnız sayaç artar). İlk hikâyeden sonra araya hiçbir ekran girmez: bitiş ekranı → sıradaki hikâye. Avatar seçimi ve hatırlatma sorusu ilk hikâyenin ardından çıkmaz: avatar bir sonraki açılışa, hatırlatma ilk günün son hikâyesinden sonraki çıkışa kalır (kodda uygun yer yoksa 2. güne). İlk hikâye sonrası ödeme ekranı 38(d)'deki satış sayısına göre kalır ya da 2. hikâyeye kayar. `StreakMilestone.startDay` ve `_milestoneDays`; testlerle.
      - **[EKİP CEVABI, 26 Ara 12:45 · editörün planına ve SORU'ya; yukarıdakiyle çelişirse BU geçerli]**
         - Plan onaylı, kodla. SORU'ya: haklısın, 39 düşüşün ilacı diye sunulmaz. Akışı sadeleştirdiği ve ilk hikâye sonrası ödeme ekranı satış getirmediği (0) için yapılır.
         - Seri kutlaması: plandaki gibi (ilk kez 3. gün; başlık 3 günü söyler).
         - **Hatırlatma sorusu YERİNDE KALIR, 2. güne kaymaz.** Onboarding'de "hayır" diyen okura ulaşmanın tek yolu; "yarın" sorusu ertesi gün gelmeyene ertesi gün sorulamaz. Öteki üç ekran kalkınca ilk hikâyeden sonra tek soru olarak durur. Çelişki böyle kapanır.
         - **Avatar seçimi açılışta ÇIKMAZ.** Geri gelen okurun önüne okumadan önce ekran koymayız (38(b): 1 gün gelenlerin 36/55'i okumadan çıkıyor). 2. günün ilk hikâye bitişinde bir kez çıkar; o güne kadar geçici hayvan görünür, isteyen profilden seçer.
         - Ödeme ekranı: ilk gün 2. bitirilen hikâyeden sonra, bir kez.
         - Kural: bir hikâye bitişinden sonra en çok BİR ek ekran. Testi yazılsın.
      - Bildirim izni isteğine **dokunulmaz**: önce 38(c) ertesi gün ne gittiğini gösterecek. Bildirim saati ya da metni değişecekse 38'den sonra ayrı madde.
      - Ölçü: yayından sonra iOS'ta ilk gün hikâye bitirenlerin ertesi gün dönüşü (5–13 Ara %41, 14–24 Ara %9) ve ilk hikâyeden sonra ikinciyi açma. En az 40 kişi birikmeden karar verilmez; 40 kişide %20'nin altında kalırsa kutlama suçlu değildi, geri konabilir.
      - Nassim'in şerhi: 37'deki üç kırılım (bitiren, kutlamayı gören, izni açık) büyük ölçüde aynı kişiler; üç ayrı kanıt sayılmaz.
   37. **[YAPILDI · 26 Ara, editör: beklenen iOS ~%31 (App Store kaynakları: uygulama kaynaklı %48 → %36, arama %47 → %63; karışım beklenen oranı yalnız ~1 puan düşürüyor), gerçekleşen %14. 33'ün iOS sonucu geri alındı. Düşüş ilk gün hikâye bitiren iOS okurunda: %41 → %9 (Android aynı grupta %28 → %32). İlk gün seri kutlamasını gören 0/17, izni açık iOS %39 → %9. Ekip kararı gerekiyor: 1.0.7 mağazaya gitmeden]** **Ertesi gün dönüş, ikinci bakış (salt okuma; 33'ün raporuna ek).** Ekip raporu okudu: ölçüm denetimi sağlam, "kitle değişti" sonucu iOS için kanıtlanmadı. Gerekçe, raporun kendi sayılarından:
      - Dalga 8 Ara'da söndü ama dönüş düşmedi: 4–7 Ara 28/127 (%22), **8–13 Ara 30/94 (%32)**, 14–24 Ara 16/118 (%14). Düşüş dalganın bitişiyle değil, 14 Ara ile çakışıyor; 52 ilk kez 13 Ara'da görüldü.
      - Kaybın çoğu iOS'ta (42/127 → 8/58). Tıklama -%69 ve kayıt -%63'ten Instagram payı en çok %90'dan %75'e iner; Instagram dışı hiç dönmese bile beklenen en az %27. Gerçekleşen %14. Instagram'ın KENDİ İÇİNDE (hikâye, bio, reel) karışım değiştiyse bu hesap gevşer; bakılmadı.
      - Android'de 14/61 → 8/59 farkı rastlantı olabilecek kadar küçük; açıklama hikâyeden gelen 10 kişiye (6'sı döndü) dayanıyor.
      Bakılacak:
      - (a) iOS `/indir` tıklaması gün gün `ct`'ye göre (story, bio, reel); iki dönemde pay. Android'in kaynak oranlarıyla iOS'ta beklenen dönüş.
      - (b) App Store Connect'te kurulum kaynağı (arama, gezinme, web, uygulama) iki dönemde.
      - (c) 14–24 Ara iOS: bildirim izni ilk gün sorulan ve sorulmayan, izin veren ve reddeden, seri kutlamasını gören ve görmeyen ayrı ayrı ertesi gün dönüş (kişi sayısıyla).
      - (d) 12–15 Ara iOS kayıtları sürüm ve saat ile: 50 ve 52 yan yana.
      Sonuç tek cümle: beklenen iOS oranı kaç, gerçekleşen kaç. Beklenen %20'nin üstündeyse 52'nin ilk gün akışı şüpheli kalır ve 1.0.7 mağazaya gitmeden ekip karar verir. Kod değişikliği yok.
   33. **[YAPILDI · 26 Ara, editör: rapor yazıldı. En olası neden kitle: 3–7 Ara Instagram dalgası söndü, mağaza aramasından gelenler baştan beri az dönüyor. Android'de karışım düşüşün tamamını açıklıyor; iOS'ta kaynak yok, tıklama -%69 ve kayıt -%63 birlikte düştü. Ölçüm temiz (sunucu istekleriyle de %31 → %14), ikinci hesap yok, #58 24 Ara'da çıktı, eski okurlarda 52 ile düşüş yok. Güven orta]** **[ONAYLANDI · Mehmet 26 Ara] Ertesi gün dönüş neden düştü (salt okuma, kod ve veri değişikliği yok).** `raporlar/2026-12-26_ertesi_gun_donus_dususu.md`: 5–13 Ara %30, 14–24 Ara %12. Her satır sayı olarak, kimliksiz:
      - Kayıt gününe göre ertesi gün dönüş, **uygulama sürümü** ve platform ayrı; 52 ile 54'ün mağazada yayına girdiği gün.
      - İlk gün akışı, iki dönem yan yana: onboarding bitiren, ilk hikâyeyi açan, bitiren, ilk gün 2. ve 3. hikâyeyi okuyan, sınır ya da ödeme ekranı gören.
      - **İkinci gün bildirimi:** izin veren, adresi olan, ertesi gün bildirim giden, dokunan; giden türler. #58/#65'in canlıya çıktığı gün.
      - Kaynak (Instagram, mağaza araması) iki dönemde değişti mi.
      - Ölçüm denetimi: sürüm 52'den sonra olay göndermeyen ya da yeniden açılışta yeni hesap açılan okur var mı (aynı cihazda iki hesap).
      - Sonuç: en olası neden, kanıtı, onu yanlışlayacak sayı. Düzeltme yazma, önce rapor.
   30. **[ONAYLANDI · Mehmet 25 Ara 21:24 · 28 tamamlandıktan sonra] Yeni çeviriler bağlamla üretilsin.** Mehmet: "Onaylanmış 173 çeviriyi koru. Farklı hikâyelerdeki ortak cümlelerin bağlam çakışmasını önle. Mevcut kütüphaneyi topluca yeniden çevirme. İlk 100 yeni otomatik çeviriyi kalite kontrolü için kaydet."
      - **Yalnız sunucu.** Uygulama `readingTextId` gönderiyor. Sunucu cümleyi o metinde bulur; `context` = başlık + önceki 3 + sonraki 2 cümle (deneydeki B ile aynı).
      - **Çakışma:** yeni çeviri metne özel saklanır. Öneri: özet hesabına metin kimliği eklenir (`norm|EN|TR|metinId`); benzersiz dizin ve tablo değişmez. Daha iyi yol varsa yaz.
      - **Okuma sırası:** önce metne özel kayıt, sonra bugünkü ortak kayıt, ikisi de yoksa bağlamla üret. Dolu kayıt hiçbir yolda ezilmez; 173 çeviri olduğu gibi kalır. Cümle çevirisi, `manifest`, indirme paketi ve paketin sürüm hesabı AYNI ortak yardımcıyı kullansın; biri eksik kalırsa okur iki yerde iki çeviri görür.
      - Cümle o metinde bulunamazsa (ör. quiz sorusu) bugünkü davranış. `readingTextId` göndermeyen çok eski uygulamada çeviri gösterilir ama KAYDEDİLMEZ; yoksa bağlamsız kayıt iyi çevirinin önünü keser.
      - Toplu üretim YOK. Yalnız `api-free` adresi; 403'te ücretli adrese geçiş kapansın. 456'da okura bugünkü boş davranış, yeniden deneme yok.
      - Testler: aynı cümle iki metinde iki ayrı çeviri alır; ortak kayıt varken DeepL çağrılmaz ve kayıt değişmez; üç okuma yolu aynı çeviriyi verir; bağlam istek içinde gider.
      - **İlk 100:** yayından sonraki ilk 100 otomatik çeviri dosyaya: metin, cümle no, önceki ve sonraki cümle, İngilizce, Türkçe, tarih. Kullanıcı bilgisi yok. 25 olunca ara dosya, 100 olunca tamamı; değerlendirme ekipte. Son 7 günde kelimeler dahil 49 DeepL isteği vardı, 100 cümle haftalar sürebilir.
      - Geri alma: tek commit revert. Metne özel kayıtlar eski kodda görünmez, zarar vermez.
      - 929/10 ("I will." → "Varırım.") bu yapıyla mümkün olur; betiği hazırla, ÇALIŞTIRMA.
   25. **[YAPILDI · 25 Ara gece: (a)–(f) rapora eklendi. 36 deneme: 13 ödedi, 20 kapattı, 3 sürüyor; vazgeçme kartı 1 cevap ("yeterince kullanmadım"); ilk 24 saatte okuma ortancası ödeyende 17,0 dk, ödemeyende 6,4 dk; yenilemesi açıkken ödemeye dönmeyen 0; deneme sonu ekranı 1 kez gösterildi]** **[SALT OKUMA, 23'ten önce] Denemeler neden ödemeye dönmüyor? (Mehmet, 25 Ara 12:35).** Kod yok, canlıya yazma yok, kimlik yok. Dayanak: `raporlar/2026-12-25_deneme_neden_odemeye_donmuyor.md`. Aynı dosyaya ekle:
      - (a) `UserFeedbacks`, kategori `cancel_reason`: seçenek başına sayı, varsa yazılan notlar (kişisel bilgi çıkarılır). Kart kaç kişiye gösterildi, kaçı cevapladı? Ölçülmüyorsa söyle.
      - (b) 1 Kasım'dan beri bütün müşteri denemeleri (36), kişi başı satır: platform, kayıttan kaç dakika sonra başladı, önce bitirdiği hikâye, kapatma saati, yeniden açma, sonuç (ödedi / kapattı / ödeme alınamadı / sürüyor). `kuyruk52_olcum.md` tanımları.
      - (c) Ödeyen ve ödemeyen AYNI pencerede: denemenin ilk 24 saati, ilk 3 günü ve 7 günü. Bitirilen hikâye, okuma dakikası, aktif gün, deftere eklenen kelime. Ödeme sonrası sayılmaz. Ortanca ve kişi sayısı.
      - (d) İlk 1 saatte kapatanlar ayrı grup: kapattıktan sonra okudular mı?
      - (e) Yenilemesi açıkken ödemeye dönmeyenler: ödeme mi alınamadı, sayısı ve platformu.
      - (f) Deneme sonu ekranı (53): gösterilen, "Premium'la devam et" dokunuşu, satın alma. Deneme bitince okuyanların güncel sayısı (11 Ara tabanı 0/11).

T00000000000000000000000. **[18 Ara 22:45 · EKİP KARARLARI, sürüm 1.0.6+53 için. Mehmet: kota %95, yayın bu gece]**
   1. **Pazarlama izni onay kutusu ve Profil'deki anahtar bu sürümde GİZLİ** (sabit/bayrak). Aydınlatma metni hukukçudan gelince açılır. Kampanya zaten İYS bekliyor; deneme sonu ekranının kendisi kalır.
   2. **Hesap silinince izin tarihçesi:** silinmesin, hukuki cevap gelene kadar saklansın (yalnız izin kayıtları; ticari ileti mevzuatı onay kayıtlarının saklanmasını isteyebilir). Bu sürümü etkilemez, sunucu PR'ı.
   3. **Sürüm notundan kahve cümlesi çıkar** ("Üçüncü yolculuğun sonunda bir kahve seni bekliyor"): resim yok, söz tutulmaz. "gözlüğü, atkıyı ve içeceğini" kalır.
   4. **#48:** Mehmet'in iPhone kilit denemesi + Android derlemesi geçerse birleşir ve nottaki satır eklenir; biri geçmezse #48 bu sürüme girmez, sürüm onsuz çıkar.
   5. Kahve resmi, penguen/tilki, mağaza görselleri sürümü beklemez.

T0000000000000000000000. **[18 Ara akşam · Mehmet: "hiçbir iş diğer sürüme kalmasın. Sen işleri yap, görsel işlerini ekibe bırak. Bu akşam hallediyoruz." Ekip kararı A ve C'deki "sonraki sürüm" ertelemeleri bu sözle kalktı.]**
   - **Editör kodluyor (PR'lar açılınca buraya yazılır, birleştirme Mehmet'in sözüyle):** onboarding'de okunan kelime (Flutter #43: "~7.200 kelime okursun", altında "~90 kelimeyi defterine eklersin"; ortalama bitirilen hikâye 248 kelime), iki kutu art arda, kahve (sunucu + uygulama, backfill betiği çalıştırılmaz), haftalık özet kalanları (şeritte hedef, Pazar 19:00 "Haftan hazır", günlük sınıra takılana Premium cümlesi, okudu ama bitirmedi şablonu), deneme sonu ekranı + pazarlama izni, zil + saat değiştirme, arka planda dinleme (önce sunucu tavanı; iOS'ta cümle arası askıya alma telefonda denenecek).
   - **18 Ara 22:50, editör: BİRLEŞTİ.** Sunucu #79–#83 canlıda (Railway SUCCESS, 5 migration). Uygulama #43–#47 `main`'de (ce8f6e40). Tam takımlar yerelde: uygulama 1670, sunucu 2304 geçti. Kahve backfill gerekmedi (canlıda 3 yolculuk bitiren okur 0). Admin Notlar: /AdminPanel/Notes. **Bekleyen:** #48 arka planda dinleme (Mehmet'in kilitli ekran denemesi + Android derlemesi). Sürüm 1.0.6+53: `chore/release-1.0.6-53`; sürüm notu taslağı ve kapsam listesi `ortak/surum_notlari_1.0.6.md` (ekip turu bekliyor). Açık karar: hesap silinince pazarlama izni tarihçesi silinsin mi (hukuk).
   - **Ekibe (görsel ve metin, kod beklemiyor):**
     1. `assets/avatars/kahve.webp`: çay ile aynı boyut ve stil. Gelene kadar uygulama kahve resmini göstermez, seçim çalışır.
     2. Penguen ve tilki kitap avatarları ile `_3` aşamaları.
     3. Deneme sonu ekranı: görsel cila ve pazarlama izni aydınlatma metni (hukuk). Bağlantı tek bir sabitte bekliyor.
     4. Mağaza görselleri (8 ekran; Sarah'nın serisi 19 Ara'da okuma yapılmazsa 20 Ara'da sıfırlanır).
     5. Zil ve haftalık özet yeni öğeleri için görsel tur (kod mevcut stillerle yazıldı).
     6. Play Console: arka planda dinleme için ön plan servisi (media playback) beyanı metni.

T000000000000000000000. **[18 Ara 02:20 · SÜRÜM ÖNCESİ KALANLAR. Ekip kararları dahil; mağazaya gönderme Mehmet'in ayrı "yap"ıyla]**
   - **Ekip kararı A (Dieter, iki eşya aynı anda):** İki kutu art arda açılır, önce gözlük sonra atkı. Her eşyanın kendi anı olur; ikinci kutuda giriş kısaltılır (yalnız kutu + dokun). **Bu sürüme girmez:** yeni kuralda gözlük 2. durakta geldiği için 0→2 atlaması yalnız çevrimdışı eşitleme gibi nadir durumda olur; backfill okurları kutlamasız. Sonraki sürüme PR.
   - **Ekip kararı B (A1 başlangıç listesi):** Canlıdaki liste (Show Me Your Dinner, One More Story, Who Ate My Biscuits?, Lights Out) bu sürüm için kalır; sunucu verisi, sürüm beklemez. Plan dosyasıyla farkın nedenini (kim, ne zaman değiştirdi) salt okumayla `2026-12-11_yolculuk_plani.md` sonuna yaz; ekip sonra karar verir.
   1. **Android denemesi:** `main` (63bb32ec) Android emülatöründe: okuyucuda sıradaki hikâyeye geçişten sonra ekranın 10 dk açık kalması (wakelock sayacı), çıkışta kaydetme (10 sn içinde çık → Keşfet rafı), kutu ekranında ipucu yok, Eşyalarım'da gözlük ve atkı ayrı ayrı. Görüntüler `veri_2026-12-18_android/`.
      - **18 Ara 10:46, editör: GEÇTİ** (`main` 0575be30, #40 ve #41 dahil). Sıradaki hikâyeden sonra ekran açık kaldı: 15 sn zaman aşımıyla 80 sn Awake. 5 sn'de çıkılan metin rafta %33. Kapalı kutuda eşya adı yok. Eşyalarım'da gözlük ve atkı ayrı. Kutunun kare kare kaydı emülatörde güvenilmez (yavaş), cihazda alınmalı. Android'de Sarah `isPremium=false`. Rapor: `raporlar/2026-12-18_android_dogrulama.md`.
   2. **#39 simülatör turu** disk yüzünden yarım kalmıştı: yer açıldıktan sonra tamamla, görüntüyle.
   3. **Sürüm notu (TR, kısa, samimi; `ortak/uygulamanin_sesi.md`):** iki mağaza için taslak. Kaldığın yerden devam rafı, okurken ekran açık kalır, gözlük ve atkı ayrı takılır, kutu sürprizi, düzeltmeler. Ekip turundan geçer, Mehmet'e gider.
   4. **Sürüm numarası:** `main` 53 ve 54 içeriğini birlikte taşıyor. Tek sürüm olarak çıkar (öneri 1.0.6+53); `pubspec` ve iki mağaza için rapora yaz.
   - **Ekip kararı C (18 Ara 02:25, Mehmet: "ekip ne diyorsa o"): sürüm görselleri BEKLEMEZ.** Ekranın kararması, raf ve atkı düzeltmeleri okuru bugün etkiliyor. Sıra: Android denemesi + sürüm notu biter bitmez iki mağazaya gönderilir (mevcut görsellerle). Yeni görseller: Play'de hazır olunca hemen yüklenir (sürüm gerektirmez); iOS'ta bir sonraki sürümle (iki kutu işi) gider. Sarah'nın serisi ve 8 ekranlık çekim planı aynen sürer.
   6. **Sürüm kapsamı listesi (salt okuma, sürüm notundan önce):** `main` (63bb32ec) ile 52 arasındaki her özellik bir satır: ne, PR, cihazda denendi mi. Özellikle: yıldız puanlama ekranı uygulamada var mı (sunucu #76 canlıda), haftalık özet yeni tasarımı var mı, kahve var mı. Sürüm notu yalnız bu listeden yazılır.
   5. **Yayın günü listesi:** `VocabularyRestore__RejectionsBeforeUtc` değeri (Railway), mağaza durumu iki konsoldan okunur. Mehmet'in "yap"ıyla.

T00000000000000000000. **[18 Ara 02:15 · YAPILDI: #35, #38, #39 `main`'de, #75 canlıda (Mehmet aşama 2); telefona `main` (63bb32ec) kuruldu. Ayrıntı `raporlar/2026-12-18_birlestirme.md`. Açık: Dieter'in iki eşya kararı, A1 başlangıç listesi kararı.]** **[18 Ara 01:05 · Mehmet'in telefon denemesi (test/build54-device): #27, #28 quiz, #29 GEÇTİ. Hatırlatma kuruluyor.]**
   1. **Ekran erken kararıyor (Mehmet: "okuma esnasında ekran sanırım yine erken kararıyor").** 16 Ara KARAR 7 sürüm 53'e yazılmıştı: okuyucu önde iken ekran, son dokunuştan ya da sesin bitmesinden **10 dakika** sonraya kadar açık kalır; düşük güç modunda eski süre. `adim2_53_prlar.md`'de bu iş yok; adım adım planda düşmüş görünüyor.
      - **18 Ara, editör: kodlandı.** 10 dk kuralı zaten #35'teydi ve telefondaki derlemede vardı. Neden: sıradaki hikâyeye geçişte eski okuyucunun `dispose`'u uygulama genelindeki kilidi bırakıyor. Düzeltme #35'e eklendi (d1141e7a, paylaşılan kilit sayacı, testli). Ayrıntı: `raporlar/2026-12-18_mehmet_cihaz_bulgulari.md`.
      - Önce doğrula: `main`'de `screen_awake_controller.dart` hâlâ "sayfanın beklenen okuma süresi, en az ~90 sn" mı? Rapora satır numarasıyla yaz.
      - Öyleyse kodla, ayrı PR, **53'e girer** (karar 53 içindi). Ekran kilitlenince sesin durması bu işin dışında (ayrı karar).
      - Kabul: sessiz okumada 9 dk dokunmadan ekran açık; 10. dakikadan sonra telefonun kendi kilidi; düşük güç modunda eski davranış.
   2. **İkinci yolculuk 4 kitap (Mehmet).** Plan: başlangıç 4, köprü 6 durak (`2026-12-11_yolculuk_plani.md`). Salt okuma: Mehmet'in hesabında ilk ve ikinci yolculuğun kimliği, adı, durak sayısı. 4 durak, köprü havuzunda metin eksikliğinden mi (A1 Günlük hayat köprüsünde 4 metin vardı) yoksa başka bir yolculuk mu atandı? Sonucu `raporlar/2026-12-18_ikinci_yolculuk.md`'ye yaz; değiştirme.
   3. **Zil:** Ana sayfada eski alt düğme duruyor; yeni zil tasarımı plana göre Adım 4'te (sürüm 55). Hata değil, iş yok. Hatırlatmanın kapatıp açınca "kuruldu" görünmesi geçti.
   5. **[01:05, Mehmet] Kutu açılırken içindeki eşyanın resmi üstte görünüyor: sürpriz bozuluyor. HATA.**
      - **18 Ara, editör: kodlandı.** Flutter #38 (#37'nin üstünde): kapalı kutudaki ipucu bloğu kaldırıldı, testli.
      - **Kanıt:** `veri_2026-12-18_mehmet_cihaz/kutu_acilmadan_0100.png`. "Açmak için kutuya dokun" ekranında, avatarın altında ve kutunun üstünde silik gözlük çizgisi ile "GÖZLÜK" yazısı duruyor.
      - Kutu açılmadan önce ekranda yalnız avatar (bugünkü hâli), kutu ve "Açmak için kutuya dokun" olsun. Eşya simgesi ve adı ancak kapak açılınca gelsin, avatara takılma onun ardından.
      - Koddan bul: hangi widget eşya görselini kutu kapalıyken çiziyor (başlık alanı, önizleme, `Hero` vb.). Satır numarasıyla rapora yaz, düzelt, ayrı PR. Kutu özelliğiyle aynı sürüme girer.
      - Kabul: açılışın kare kare kaydında (ilk 1 sn) eşya görünmüyor; kapak açıldıktan sonra görünüyor. Dieter kareleri görür.
   6. **İkinci yolculuk kanıtı (Mehmet'in ekranı, `veri_2026-12-18_mehmet_cihaz/ana_sayfa_0102.png`):** ilk yolculuğun son metni "Why Italians Love Talking"; ikinci yolculuk "1/4", sıradaki "One More Story" (A1 Günlük hayat köprüsü). Köprü 6 yerine 4 durak: madde 2'deki kontrolde bu yolculuğun tanımını oku. Ayrıca "Why Italians Love Talking" planlanan başlangıç listesinde yok (`2026-12-11_yolculuk_plani.md`: Don't Go Into the Kitchen, Very Short, Show Me Your Dinner, Lights Out); Mehmet'in hesabına hangi başlangıç yolculuğu atanmış, yaz.
   7. **[01:07, Mehmet] İlk yolculuk bitince kutudan GÖZLÜK çıktı; "Kullan"a bastı, gözlük takılı. Atkı gelmedi. HATA.**
      - **18 Ara, editör:** Hata değil. Canlı sunucu eski kuralla çalışıyor, #75 birleşmedi. Aşama 1'de 13 okur var, #75'in betiği düzeltir. Açık soru Dieter'e: 0'dan 2'ye birden çıkan okurda iki kutu mu, tek kutu mu? Ayrıntı raporda.
      - Merdiven: gözlük = bir yolculukta 2. durak, atkı = ilk yolculuk bitince. Yolculuğu bitiren okurda ikisi de olmalı.
      - İki ihtimal, koddan ve canlıdan (salt okuma) hangisi olduğunu bul:
        a) 2. durakta gözlük verilmedi (o duraklar eşya kodu yokken okunduysa geriye dönük betik bu hesabı kapsamadı mı?), yolculuk sonunda aşama hesabı sırayla bir sonraki eşyayı (gözlük) verdi, atkıyı atladı.
        b) Bir olayda en çok bir eşya veriliyor; ikisi birden hak edilince yalnız ilki veriliyor.
      - Düzeltme ilkesi: hak edilen her eşya verilir. İkisi aynı anda hak edilirse kutu sırayla iki kez açılır (önce gözlük, sonra atkı) ya da tek kutuda ikisi; Dieter hangisi olacağına karar verir.
      - Mehmet'in hesabında atkı eksik: düzeltmeden sonra kutlamasız ya da kutuyla verilir, canlıya yazma Mehmet'in "yap"ıyla.
      - Aynı durumdaki başka okurlar var mı (yolculuğu bitirmiş, atkısı yok)? Say ve yaz.
   4. Mehmet ilk yolculuğu bitirdi: atkı kazanma kutlaması ve "Eşyalarım"daki gözlük/atkı düğmeleri bu derlemede var mı, varsa kayıtlarda `avatar_item_earned {item: atki}` olayı oluştu mu? Salt okuma.

T0000000000000000000. **[YAPILDI 18 Ara: #39 `main`'de]** **[18 Ara 01:00 · EKİP KARARI, `2026-12-18_53_simulator_dogrulama.md` bulgusu üzerine. Kod yaz, PR aç; birleştirme Mehmet'in "yap"ıyla]** Okuyucu çıkışta da kaldığı yeri kaydetsin, **53'e girer**
   - **18 Ara, editör: kodlandı.** Flutter #39 (`main`'den, 53): yalnız hiç kayıt yapılmamışsa çıkışta ve arka plana geçişte kaydeder; göz atılıp başa alınan metin bozulmaz. Testli. Simülatör sonucu PR'a yorum olarak eklenecek. Sarah Premium: `2026-12-17_magaza_sarah_durum.md`.
   - **Neden:** #26'nın amacı "kaldığın yerden devam". Metni açıp 60 saniyeden önce ve sayfa çevirmeden çıkan okur rafta o metni görmüyor; özellik tam da bu okurda bozuk. Plana göre bozuk çalışan şeyin düzeltmesi 53'e girer (16 Ara, Adım 2).
   - **Ne:** `_persistLastRead` okuyucudan çıkışta (sayfa kapanışı / `close` / uygulama arka plana geçince) bir kez daha çağrılsın. 60 sn ve sayfa çevirme kuralı aynen kalsın.
   - **Kabul:** metni aç, 10 sn içinde sayfa çevirmeden çık; Keşfet rafında o metin %X ile görünür. Mevcut `build53_verify_test` bu senaryoyla genişlesin. Bitmiş metin rafa girmemeye devam etmeli.
   - **Dikkat:** açıp hemen çıkılan her metin rafa düşer. Raf yalnız son okunanı gösteriyorsa sorun yok; birden fazla gösteriyorsa raf kalabalıklaşmasın diye en az bir sayfa ya da birkaç saniye eşiği öner, ekibe yaz.
   - **Sunucu Sarah'yı Premium sayıyor:** mağaza görselleri için `PremiumExpiresAt` ve abonelik kaynağını salt okumayla kontrol et, `2026-12-17_magaza_sarah_durum.md`'ye yaz. Değiştirme.

T000000000000000000. **[17 Ara 18:37 · MEHMET: "ekip kararlarını onayladım. 2 ve 3 onaylandı." Bu satır aşağıdaki maddelerin "yap"ıdır.]**
   1. **53 birleştirme: YAP.** Sıra: Flutter #26, #27, #28, #29, sonra #30 (defter sınırı), #31 (şerit kaldırma), sunucu #73 ve Flutter #32 (geri yükleme, #30'un üstünde).
      - Her birleştirmeden önce testler yeşil olmalı; çakışma çıkarsa dur ve ekibe yaz.
      - Sunucu #73'ün canlıya dağıtımı bu "yap"a dahil; dağıtımdan sonra canlıda kısa doğrulama.
      - Sonra `adim2_53_prlar.md`'deki cihaz doğrulamalarının hepsi, ekran görüntüleriyle. Sonuç `raporlar/2026-12-17_adim2_53_birlestirme.md`.
      - **Mağazaya gönderme bu "yap"a dahil değil**; 53 cihazda doğrulanınca ayrıca sorulur.
   2. **Mac yer açma: YAP.**
      - 16 Ara'dan beri açık `flutter run` süreci kapatılır, sonra `Flutter/.dart_tool` ve `Flutter/build` silinir.
      - iOS 18.2 (22C150) ve 18.3.1 (22D8075) simülatör ortamı dosyaları root ister: editör tam yolları (`/System/Library/AssetsV2/com_apple_MobileAsset_iOSSimulatorRuntime/…asset`) bulup Mehmet'e yapıştırılabilir tek bir `sudo rm -rf` komutu verir; kendi çalıştırmaz, şifre girmez.
      - "Sor" ve "Dokunma" sınıflarına dokunulmaz.
      - Önce ve sonra boş alan `raporlar/2026-12-17_mac_yer_acma.md` sonuna.
   4. **[17 Ara 20:11 · Mehmet: "onayladım"] Atkı `_3` görselleri ONAYLANDI** (baykuş ve martı ikinci tur, kedi ve sincap ilk tur; `raporlar/veri_2026-12-17_atki/`).
      - Dört dosyayı `assets/avatars/{baykus,kedi,marti,sincap}_3.webp` olarak `feat/item-scarf-independent` dalına koy. Sunucu `feat/avatar-scarf-independent` ve uygulama dalını push et, PR aç.
      - Penguen ve tilkinin `_3`'ü yok. Bu iki hayvanda yalnız atkılı hâl, `_3` gelene kadar `_2`'ye (gözlük + atkı) düşsün, daire boş kalmasın. Bunu PR'da test et.
      - Birleştirme ve derlemeye alma Mehmet'in ayrı "yap"ıyla.
      - **Editör (17 Ara akşam):** PR açıldı: sunucu DailyEnglish #77 (#75'in üstünde), uygulama Flutter #37 (#36'nın üstünde). Penguen/tilki `_2`'ye düşüyor, testli; tam takım 1577 geçti. Eşyalarım anahtarları cihazda denenmedi.
   5. **iOS 18 simülatör dosyaları:** Mehmet kendisi siliyor (komutlar sohbette verildi). Editör, Mehmet bitirdikten sonra `xcrun simctl runtime list` ve boş alanı rapora yazar.
   3. **Atkı görselleri (ekip kararı, Mehmet onayladı):** kedi ve sincap `_3` olduğu gibi kabul. Baykuş ve martı `_3` yeniden üretilir (ekip, Chrome'da Leonardo; ~64 jeton): atkı `_2`'deki krem kalın örgüyle aynı olmalı. Editöre iş yok; ekip görselleri `veri_2026-12-17_atki/` altına koyunca dosyaları `assets/avatars/`'a alırsın.

T00000000000000000. **[17 Ara · Mehmet: "evet, atkı görsellerini üret" — Leonardo jetonu ONAYLANDI. Tahmin 200–400 jeton; kullanılanı rapora yaz. Üretim tarayıcı oturumunda (`claude --chrome`); VS Code oturumunda Leonardo yok.]** Gözlük ve atkı birbirinden bağımsız takılıp çıkarılsın (Mehmet, derleme 54 denemesi)
   - **Neden:** görseller birikimli (`_1` gözlük, `_2` gözlük + atkı). "Yalnız atkı" görseli yok. `_2`'den gözlüğü silmeyi denedim (editör, renk maskesi): her hayvanda elle maske gerekiyor, kalite yetmiyor.
   - **Üretim:** 6 hayvana `{hayvan}_3` = **atkılı, gözlüksüz**.
     - **Talimat: `raporlar/2026-12-17_atki_gorselleri.md`** (referans bağlantıları, ayarlar, seçim ölçütü). Özet: referans YALIN görsel (`_0`), eski atkı istemi aynen, Image to Image MID; istemde "glasses" hiç geçmez. Tahmin 200–400 jeton.
     - **Penguen ve tilki:** kitaplı yeniden üretim (T000000000000000) bitmeden onların `_3`'ünü yapma; yeni `_2` referans olur.
     - Kesim rembg `isnet-general-use`, WebP 512 px, `assets/avatars/{hayvan}_3.webp`.
   - **Kontrol sayfası:** 6 hayvan × 4 görünüm (yalın, gözlük, atkı, ikisi) × 4 zemin, 56 ve 150 pt, `raporlar/veri_2026-12-17_atki/` altına. Ekip bakar, Mehmet onaylar.
   - **Kod (görseller onaylanınca, editör):**
     - Sunucu #74: `HiddenItem.Normalize` gözlük→atkı bağını kaldırır.
     - Uygulama: `AvatarItem.normalizeHidden` ve `toggled` bağı kaldırır; görünüm 4 hâl (0 yalın, 1 gözlük, 2 ikisi, 3 yalnız atkı); liderlik tablosu aynı maskeyle.
     - Kutu: atkı kazanıldığında gözlük takılı değilse "Kullan" yalnız atkıyı takar.

T0000000000000000. **[17 Ara 14:50 · GÜNCEL TANIM. 09:05 tanımının yerine geçer. Mehmet: "Kahve kalıcı mı? Eşyalar rozetlerle aynı statüde olmasın, birbirleriyle aynılaşmasın." Adım 3'e (54) girer]**
   - **09:05 kararı geri alındı:** "Kahve = 7 günlük seri" yazmıştık, ama zaten 7 günlük seri rozeti var ("Haftalık", `DbInitializer.cs:296`). Kahve rozetin kopyası olurdu.
   - **Kural (ekip, kalıcı): rozet ve eşya ayrı iki dünya.**
     - **Rozet:** sayaçtan gelir (seri, quiz, okunan metin sayısı, kelime, hız, saat). Rozetler sayfasında koleksiyon olarak durur. Madalya dili.
     - **Eşya:** yalnız **okuma yolundan** (yolculuk ilerlemesi) gelir. Avatarın üstünde ya da yanında, herkesin gördüğü kimlik. Hediye kutusu dili.
     - Hiçbir eşya, bir rozetle aynı olaydan kazanılmaz. Yeni eşya önerilerinde ilk kontrol `DbInitializer` rozet listesidir.
   - **Eşya merdiveni (hepsi kalıcı, geri alınmaz):**
     | Eşya | Ne zaman | Anlamı |
     |---|---|---|
     | Gözlük | Bir yolculukta 2. durak | Okumaya başladın |
     | Atkı | İlk yolculuk bitince | İlk yolunu tamamladın |
     | Çay | 2. yolculuk bitince | Okuma alışkanlığın oluştu |
     | **Kahve** | **3. yolculuk bitince** | Uzun yolun okuru |
   - **Çay ve kahve (Mehmet 15:08: "Çay ve kahve aynı anda içilemez, ikisinden biri seçilsin."):**
     - İkisi de kazanılır ve kalıcıdır; "Eşyalarım"da ikisi de durur.
     - Avatarın yanında (sağ alt) **aynı anda yalnız biri** görünür. Okur "Eşyalarım"dan seçer: Çay / Kahve / Hiçbiri.
     - Kahve kazanılınca kutlamadaki "Kullan" düğmesi kahveyi seçer, "Şimdi değil" çayı bırakır.
     - Yalnız çayı olan okurda seçenekler Çay / Hiçbiri. Kahve kilitli ve silik görünür: "3. yolculuğu tamamlayınca".
     - Görsel fark: çay ince belli cam bardak, kızıl çay. Kahve porselen fincan ve tabak, köpük, koyu renk. Siluetleri 56 pt'de karıştırılmamalı.
   - **Not (Nassim):** 3. yolculuğa ulaşan az (köprüyü açan 0/18, 16 Ara verisi). Kahve uzak bir ödül. Bu bilinçli: merdivenin tepesi zor olmalı. 2. ve 3. yolculuğa geçiş oranı 54'ten sonra izlenir.
   1. **[17 Ara 15:39, Mehmet: Leonardo jetonu ONAYLANDI, "yap". Çaydaki gibi yaklaşık 130 jeton; kullanılan miktarı rapora yaz.]** **Görsel:** kahve fincanı, `cay.webp` ile aynı çizim dili (`veri_2026-12-12_esya/cay_cizim.py` yöntemi).
      - Kontrol sayfası: 6 hayvan, çay ve kahve birlikte, 56 ve 150 pt, 4 zemin, `raporlar/veri_2026-12-17_kahve/` altında.
      - Ekip bakar, Mehmet onaylar.
   2. **Kod (Adım 3, eşya kazanma ekranıyla):**
      - aşama hesabı en çok 4'e çıkar;
      - içecek seçimi tek alan: `AvatarDrink` = cay / kahve / yok (eski çay görünürlüğü buraya taşınır);
      - olay `avatar_item_earned {item: kahve}`;
      - geriye dönük: 3 yolculuk bitirmiş okur varsa kutlamasız kazanır, canlıya yazma Mehmet'in "yap"ıyla.
   3. Kutlama ekranı rozet kutlamasıyla aynı aileden ama farklı. Rozet madalya ve halka; eşya hediye kutusu, açılış ve avatara takılma. Dieter iki ekranı yan yana gösterir.

T000000000000000. **[17 Ara 03:00 · Mehmet: "54'e kalmadan yapalım." Penguen ve tilki avatarlarına görünür kitap]**
   - **Neden:** Avatar ailesi "kitap okuyan hayvanlar" olarak kuruldu (`2026-12-11_profil_resmi.md:109, 152`). Kitap kazanılan bir eşya değil, karakterin kendisi.
     - Kedi, baykuş, martı ve sincapta açık kitap belirgin.
     - **Penguende kitap yok.** Tilkide yalnız alt kenarda yeşil bir şerit var; 56 pt'de kitap olarak okunmuyor.
   1. **Üretim:** `penguen_0/1/2` ve `tilki_0/1/2` yeniden üretilir.
      - Aynı fırça ve üç renk (krem, turuncu, petrol).
      - Açık kitap, kedideki gibi göğüs hizasında ve petrol renginde. Yüz ve poz mümkün olduğunca aynı kalır.
      - 1. aşama gözlük, 2. aşama gözlük + atkı; görseller birikimli.
      - Yöntem ve istemler `veri_2026-12-12_esya/kaynaklar.md` ile aynı: Leonardo ve referans, kesim rembg `isnet-general-use`, WebP 512 px.
      - **Üretim kredi harcıyorsa önce tutarı yaz, Mehmet'in "yap"ını bekle.**
   2. **Kontrol sayfası:** 6 hayvan × 3 aşama × 4 zemin, 56 ve 150 pt. Yeni görseller diğer dördüyle yan yana. `raporlar/veri_2026-12-17_avatar_kitap/` altına. Sonra dur: ekip bakar, Mehmet onaylar.
   3. **Onaydan sonra:** Yalnız 6 dosya değişir (kod yok), ayrı bir PR açılır.
      - 53 henüz derlenmediyse 53'e girer: yayındaki görsel tutarsızlığı düzeltiyor.
      - Derlendiyse bir sonraki derlemeye.
      - Geriye dönük işlem gerekmez; dosya adları aynı.

T00000000000000. **[17 Ara 02:55 · Mehmet: "Cihazda ciddi alan açmak gerek. Kullanılmayan ya da mükerrer dosyaları silsek nasıl olur?" + "Mağaza görsellerini de ele alalım."]**
   **A. Mac'te yer açma, 53'ün derlenmesinden ve cihaz denemesinden önce:**
   - Durum: disk 229 GB, %97 dolu.
   - Ekip ölçtü (`~/Projects/github`): eski çalışma ağaçları yaklaşık 2,8 GB.
     - Flutter-b51 898M, DailyEnglish-k51 701M, DailyEnglish-k65 280M, DailyEnglish-k67 278M, DailyEnglish-covers-a1 279M.
     - Flutter-k49, Flutter-k51 ve Flutter-k54 80'er MB, Flutter_clean 25M.
     - Hepsinde 0 değişiklik var.
     - `Flutter` 6,9 GB, `DailyEnglish` 3,6 GB.
   1. **Önce yalnız ölç, silme.** Rapor `raporlar/2026-12-17_mac_yer_acma.md`. Her satıra boyut, ne olduğu, silinirse ne olacağı (yeniden oluşur mu) ve risk yazılsın.
      - `~/Library/Developer/Xcode/DerivedData`
      - `~/Library/Developer/Xcode/Archives`: tarih ve sürüm listesi
      - `~/Library/Developer/Xcode/iOS DeviceSupport`
      - `~/Library/Developer/CoreSimulator`: `xcrun simctl list` çıktısı, kullanılmayan cihazlar ve çalışma ortamları
      - `~/Library/Caches`: en büyük 10 klasör
      - `~/.gradle`, `~/.pub-cache`, `~/.cocoapods`, `~/.npm`, `~/.cache`, `~/.android` (AVD'ler)
      - `Flutter` ve `DailyEnglish` içindeki `build/`, `.dart_tool/`, `bin/` ve `obj/` klasörleri
      - Yukarıdaki çalışma ağaçları: her biri için `git worktree list`, dalın uzakta olup olmadığı, push edilmemiş commit var mı
      - `~/backups`, `~/DailyEnglish-backups`, `~/DailyEnglish-kapak`, `~/DailyEnglish-quiz-fix`, `~/whisper-models`, `~/.u2net` (rembg modeli, avatar kesiminde kullanılıyor)
      - `~/Downloads` ve `~/Movies`: 500 MB üstü dosyalar
      - **Mükerrer dosyalar** (yalnız `~/Downloads`, `~/Desktop`, `~/Movies`, `~/Pictures`): aynı boyut ve aynı SHA-256, gruplar halinde, en büyük 20 grup
   2. **Ekip, silinecekleri üç sınıfa ayırır:**
      - **Güvenli (yeniden oluşur):** DerivedData, kullanılmayan simülatörler (`xcrun simctl delete unavailable`), eski DeviceSupport, `build/` klasörleri, temiz çalışma ağaçları (`git worktree remove`; yalnız push edilmemiş commit'i yoksa).
      - **Sor:** Archives (52 ve son 2 sürüm kalır; çökme kayıtlarını çözmek için gerekli), önbellekler (yeniden indirilir).
      - **Dokunma:** yedekler, modeller, kişisel dosyalar ve mükerrerler. Mükerrerler yalnız Mehmet tek tek onaylarsa ve **Çöp Kutusu'na taşınarak** silinir, kalıcı silinmez.
   3. Mehmet onaylayınca yalnız "güvenli" sınıf silinir. Önce ve sonra boş alan rapora yazılır.
   **B. Mağaza görselleri (T0000000), sıra:**
   - Ham ekranlar henüz çekilmedi (`veri_2026-12-13_magaza_ham/` yok).
   - Ekip kararı: **53 cihazda doğrulandıktan sonra, 53 derlemesinden** çekilecek. Görseller yeni Keşfet rafını ve düzelen profili göstermeli.
   1. Hemen: Sarah'nın serisi yeniden kurulsun. Günün Quizi 3 gün üst üste gerçekten oynanır (simülatör, `critique_daily_quiz_test`). Bugünkü durumu (seri, defter, rozet, avatar aşaması) `raporlar/2026-12-17_magaza_sarah_durum.md` dosyasına yaz.
   2. 53 doğrulanınca 8 ekran `2026-12-12_magaza_aso_ve_gorseller.md` listesine göre çekilir. 17 Pro Max ve Android emülatörü.
   3. Ekip bakar, Mehmet onaylar. iOS'ta yeni sürümle, Play'de hemen yüklenir; mağaza yazma Mehmet'in "yap"ıyla.

T0000000000000. **[17 Ara · ekip incelemesi: `raporlar/2026-12-17_ekip_incelemesi_editor_16ara.md`]** Sıra:
   1. **Bekle:** Mehmet'in #71 ve #72 için "yap"ı. Gelince birleştir, canlıda Adım 1 doğrulamasını yap (rapordaki "Doğrulama" bölümü), sonucu `raporlar/2026-12-17_adim1_dogrulama.md` dosyasına yaz.
      - **17 Ara, editör: yapıldı.** #71 ve #72 birleşti, canlıda. Canlı API doğrulaması geçti. Açık kalanlar: cihaz görüntüleri (50 ve 52), 24 Ara paywall kontrolü, 31 Ara bitirme oranı. Ayrıntı raporda.
   2. **53:** Birleştirme Mehmet'in "yap"ıyla, sıra #26, #27, #28, #29.
      - "Neden bıraktın" şeridini kaldıran küçük bir PR ekle; ana sayfa kartı yapılmıyor.
      - Sonra `adim2_53_prlar.md`'deki cihaz doğrulamalarının hepsi, ekran görüntüleriyle.
   2b. **53'e ek PR, defter sınırı hatası** (`raporlar/2026-12-17_defter_siniri_dogrulama.md`, "Ekip cevabı"):
      - Önerilen düzeltme ve yeni pencere metni.
      - PR içinde önce doğrula: defter listesi telefonda kalan kelimeleri gösteriyor mu? Cevaba göre 3. karar uygulanır.
      - Birleştirme Mehmet'in "yap"ıyla.
      - **17 Ara, editör: kodlandı.** Düzeltme Flutter #30'da. Doğrulama sonucu: telefonda kalan kelimeler görünmüyor, 3. karar uygulandı. Geri yükleme için sunucu #73 ve Flutter #32 açıldı (#30'un üstünde). Şerit kaldırma Flutter #31'de. Ayrıntı raporun son bölümünde. Hepsi Mehmet'in "yap"ını bekliyor; #73 için Railway kesim ayarı da gerekli.
   3. **Haftalık özet:**
      - [YAPILDI 17 Ara 00:24]
      - **YENİ (17 Ara 01:45):** Seçilen yön A+B. `2026-12-16_haftalik_ozet_iki_yon.md` dosyasının "itiraz turu ve bağımsız göz" bölümündeki 1–8. maddeleri uygula.
      - Çizilecek görüntüler:
        - az okuyan ve çok okuyan, yeni sırayla;
        - hiç okumayan hafta;
        - hedefi tutmayan hafta;
        - ilk hafta;
        - 7 gün;
        - SE ekranında en büyük yazı.
      - Hepsi `yon_ab_*.png` adıyla.
      - 8. maddenin kod doğrulamasını aynı rapora yaz.
      - Sonra dur: Mehmet'e ekip götürür.
      - **17 Ara 02:50:** Ekip kararları raporun son bölümünde. 3 ve 4'ü görüntülere işle, 6'yı salt okumayla cevapla, dur.
      - **17 Ara, editör: yapıldı.** Altı görüntü `yon_ab_*.png` adıyla, 8. madde raporda. Ekibin üç kararı bekleniyor: SE'de ilk kaydırma kuralı tutmuyor; bitmiş hikâyesi olmayan okur (%20) için şablon; hedef kartının başlığı.
   4. **Salt okuma:** Ekran kapalıyken dinlemenin iş büyüklüğü (Kent). XP ve süre doğrulaması nasıl korunur, iOS arka plan ses ayarı, kilit ekranı kontrolleri. `raporlar/2026-12-17_arka_plan_dinleme.md`.
      - **17 Ara, editör:** Rapor yazıldı. Mehmet 1 günlük iOS denemesini istemedi ("denemeye gerek yok"). 2 ile 2b arasındaki seçim 56'nın planına kaldı; ayrıntı raporun son bölümünde.

T000000000000. **[16 Ara 01:15 · SIRA BURADAN. Mehmet 01:03: "Adım adım ve doğru yapalım. Hepsini vasat yapacağımıza birini sağlam yapalım."]** Tek kaynak `raporlar/2026-12-16_adim_adim_plan.md`. Bu madde, aşağıdaki T00000000000'ın **sırasını** belirler; içerik tanımları T00000000000'da kalır.
   - **Aynı anda tek adım.** Bir adımın dört kapısı (neden, tek PR, cihazda doğrulama, bitti tanımı) kapanmadan sonraki adımın kodu yazılmaz. Salt okuma işleri paralel yürür.
   - **Adım 1 (ŞİMDİ, sunucu):**
      - H1: `JourneyService.cs:621–640`, 1. durak ücretsiz okurda her zaman `Open` döner ve günlük haktan düşmez. Tanım T000000000.1, testler T000000000.4.
      - H3 (#70) canlıda mı, doğrula.
      - Aynı PR'a girebilir: okurun seçtiği saatte push (T00000000000/A3).
      - PR hazır olunca **önce ekip incelemesi**: PR bağlantısını, değişen dosyaları ve test çıktısını `raporlar/2026-12-16_adim1_pr.md` dosyasına yaz, depoya gönder ve dur. Ekip satır satır baktıktan sonra Mehmet'e "yap" için gelinir. Bitti tanımı planda.
   - **Adım 2 (53, "kaldığın yerden devam"):**
      - Tek doğru ilerleme kaynağı. 2000 karakter varsayımı dört yerden kalkar: `book_list_page.dart:136`, `home_page.dart:212`, `continue_reading_card.dart:254`, `book_preview_page.dart:373`.
      - Kayda toplam sayfa sayısı yazılır. "Bitti" bilgisi sunucunun bitirilenler listesinden gelir.
      - Keşfet rafı.
      - Ana sayfa kartı (T00000000000/C4).
      - Bozuk çalışan şeylerin düzeltmeleri de 53'e girer: hatırlatmanın unutulması (C2'nin yalnız kalıcılık kısmı; zilin yeni tasarımı Adım 4'te), Baba Yaga istemci düzeltmesi, N2 çizim hatasıysa o.
   - **Bozuk çalışan, 53'e girer: profil anında güncellenmiyor (Mehmet 16 Ara 01:42: "Seriden sonra profile girince seri görünmüyor. Seri, rozet, ilerleme anında verilmeli ki motivasyon kaybı olmasın.")**
      1. **Neden (kodda bulundu, cihazda doğrula):** `profile_page.dart:546–552`.
         - `build` her çalıştığında `FutureBuilder`'ın eski sonucu (`_levelGoalFuture`) `_lastLevelGoal`'ın üstüne yazılıyor. Bu sonuç `initState`'te bir kez çekiliyor; profil sekmesi `IndexedStack` içinde olduğu için oturum boyunca bir daha çekilmiyor.
         - `snapshotStream`'den gelen taze seri ve XP `setState` yapıyor, ama aynı `build` içinde eski veri yeniden üstüne yazılıyor. Sonuç: profil, uygulamanın açıldığı andaki seriyi gösteriyor.
      2. **Düzeltme:** Profil seri, XP, rütbe ve ilerleme için tek kaynak `XPStateService` akışını kullanır. Future yalnız ilk dolumda kullanılır, sonra akışın üstüne yazmaz. Sekmeye her girişte ve uygulama öne gelince tazelenir.
      3. **Bütün uygulama taraması (salt okuma, kod yazmadan önce, `raporlar/2026-12-16_aninda_guncelleme_taramasi.md`):**
         - Olaylar: okuma bitişi, günün quizi, metin quizi, kelime çalışması, rozet kazanma, yolculuk durağı bitişi, avatar aşaması, Premium satın alma.
         - Her olaydan sonra şu yüzeylerin **dokunmadan, en geç 2 sn içinde** doğru değeri gösterip göstermediği tablolanır: ana sayfa üst bilgi ve seri şeridi, profil kartı (seri, en uzun seri, XP, rütbe, ilerleme çubuğu), rozetler sayfası, yolculuk kartı ve sayfası, avatar (ana sayfa, profil), kariyer sayfası, haftalık özet, Günün Quizi seri satırı, Keşfet devam rafı.
         - Her satır için: kaynak (akış / tek seferlik future / önbellek) ve gecikme. Gerekiyorsa sebep (`file:line`).
      4. **Kural (ekip, kalıcı):** İlerleme gösteren her yüzey `XPStateService`'e (ya da ilgili servisin akışına) bağlanır. Bir kez çekilip saklanan değer, akışın verdiği taze değerin üstüne yazamaz. Yeni yüzeyler kod incelemesinde bununla denetlenir.
      5. **Doğrulama:**
         - Simülatörde yeni hesap: ilk hikâyeyi bitir → hemen profil sekmesi. Seri 1, XP ve rozet görünmeli.
         - Günün Quizi → profil.
         - Uygulama arka plana gidip gelince.
         - Tablodaki bütün "hayır" satırları düzeltmeden sonra tekrar denenir. Görüntüler Dieter'e.
      6. **Bitti tanımı:** Taramadaki her satır "evet". Mehmet'in telefonunda seriden sonra profil doğru.
   - **Bozuk çalışan, 53'e girer: seri kutlaması gerçek akışta çıkmıyor (Mehmet 16 Ara 01:45: "Test kısmında çalışıyor ama gerçekte hiç görmedim.")**
      - Test menüsünde çalışması, çizimin sağlam olduğunu gösteriyor. Sorun tetiklemede.
      1. **En güçlü aday neden (kodda bulundu, kanıtla doğrula):**
         - `StreakMilestone.claim` (`streak_milestone_page.dart:39`) iki şartla kutlama açıyor: `XPStateService.lastActivityAt` bugün olmalı ve seri tam 1 artmalı.
         - `lastActivityAt`'i yalnız iki yer yazıyor: okuma bitişi (`reading_session_service.dart:159`, `syncAfterActivity`) ve SignalR `streakUpdated` (`main.dart:1151`).
         - **Günün Quizi, metin quizi ve kelime çalışması** sunucuda seriyi artırıyor ama uygulama `noteActivity` çağırmıyor. SignalR bildirimi ulaşmazsa seri sonradan genel yenilemeyle gelir, şart tutmaz, kutlama çıkmaz.
         - Okuma yolunda da başka bir sorun olabilir: yerel önbellekteki seri sunucudakinden farklıysa "tam 1 artış" şartı tutmuyor olabilir.
      2. **Kanıt (önce bu, `raporlar/2026-12-16_seri_kutlama_teshis.md`):**
         - Simülatörde **test menüsü kullanmadan**, yeni hesapla dört akışı ayrı ayrı dene: (a) ilk hikâyeyi bitir, (b) ertesi gün (saat ileri) yalnız Günün Quizi, (c) yalnız kelime çalışması, (d) metin quizi.
         - Her biri için yaz: kutlama çıktı mı, `streak_celebration_shown` düştü mü, `previous`/`current`/`lastActivityAt` değerleri (geçici log).
         - Mehmet'in hesabında son 14 günün seri artışları ile `streak_celebration_shown` olayları yan yana.
      3. **Düzeltme:** Seriyi artırabilen her etkinlik, sunucu cevabından sonra okuma yolundaki gibi `syncAfterActivity` çağırır: okuma, Günün Quizi, metin quizi, kelime çalışması. Kutlama, sunucunun döndürdüğü önceki ve yeni seriyle tetiklenir; yerel önbelleğe dayanmaz.
      4. **Halkalar küçülsün (Mehmet: "daireler bir tık küçük olsun, fazla büyük geldi"):**
         - Seri kutlamasındaki halkaların çapı %15 küçülür. Alev, başlık ve şerit yerinde kalır.
         - Önce ve sonra görüntüsü (1. ve 7. gün, SE 3 ve büyük ekran) Dieter'e, sonra Mehmet'e.
         - Rozet ekranının halkaları değişmez. Tutarlılığa Dieter bakar, değiştirilmesi gerekiyorsa yazar.
      5. **Bitti tanımı:** Dört akışın dördünde kutlama gerçek akışta çıkıyor (ekran kaydı). Mehmet'in telefonunda bir sonraki seri artışında kutlama görünüyor.
   - **Adım 3 (54, "kutlama ve motivasyon"):** eşya kazanma ekranı (rozet ailesinden), gözlüğün 2. durakta kazanılması, **haftalık özet**. Seri kutlaması düzeltmesi 53'te (yukarıda).
      - **Haftalık özet (Mehmet 16 Ara: "çok iyi seviyeye çıkardığımızdan emin olmalıyız"):** İçerik planı hazır: `raporlar/2026-12-13_haftalik_ozet_yeniden.md` §3 ve §8 (geçen hafta, gelecek hafta umut ve hedef, metinler eleştirmenden geçti).
      - **Eksik olan, Mehmet'in asıl itirazı: görsel tasarım** ("2010 öncesi yazılımcı tarzı").
      - Sıra:
        1. T00000001 verisi (hedef önerisinin dağılımla sınanması).
        2. Dieter iki görsel yön hazırlar. Her biri gerçek veriyle doldurulmuş, iki hesap tipiyle (az okuyan, çok okuyan), K64 ve rozet ekranlarıyla aynı aileden: kâğıt zemin, halka dili, yazı tipi.
        3. Don, BJ ve Nassim itiraz turu, ardından bağımsız göz.
        4. Mehmet'e iki yön görüntü olarak gider. Seçtiği yön kodlanır.
        5. Cihazda doğrulanır: küçük ekran, büyük yazı, boş hafta ve ilk hafta durumları.
      - Bitti tanımı: Mehmet'in telefonunda onayladığı tasarım. Ölçü: sayfayı açanların ertesi hafta okuma günü (raporun 6. bölümü).
   - **Adım 4 (55, "satış anı"):** T00000000 (deneme sonu ve izin), zil ve saat değiştirme.
   - **Paralel salt okuma (hemen) → `raporlar/2026-12-16_veri_gozlemler.md`:**
      - N2: Mehmet'in hesabında `streak_celebration_shown` ve rozet olayları, saatleriyle.
      - N2: simülatörde yeni hesapla ilk hikâye bitişinin ekran kaydı.
      - Bütün etkin metinlerin `contentLength` dağılımı. N1 hesabı gerçek uzunlukla tutuyor mu?
      - Denemesi 20 Ara – 10 Oca arasında bitecek okur sayısı.
      - T00000000000/B listesi.

T00000000000. **[SIRA: T000000000000'a göre; buradaki C sırası geçersiz.] [16 Ara 01:30 · TEK GEÇERLİ TANIM. Bu madde T0000000000/H4 ve T000000000.3'ün yerine geçer; çelişirse bu madde geçerli. Kod yazma ve PR açma serbest. Birleştirme, canlıya yazma, sunucu ve mağaza yayını Mehmet'in "yap"ıyla.]** Mehmet'in 10 gözlemi. Kaynak: `raporlar/2026-12-16_mehmet_gozlemleri_toplantisi.md` → **"Tur 4"** bölümü. Metinler: "Kullanıcıya giden metinler (SON HÂL)" ve "Son metin değişiklikleri (Tomris, tur 4)" tabloları; ikisi çelişirse tur 4 tablosu geçerli.
   **A. Sunucu, sürüm beklemez (EN ÖNCE):**
      1. **Durum (salt okuma):** Şunları kontrol et:
         - H3 (#70, `master` 13 Ara 23:11) canlıda mı?
         - H1 (T000000000.1, 1. durak her zaman açık ve günlük haktan düşmüyor) yapıldı mı? Yerel depoda dal görünmüyor.
         - H2 ara çözümü (T0000000000.5) yapıldı mı?
      2. Yapılmayanları tek sunucu PR'ında kodla: H1, H2 ara çözümü ve aşağıdaki 3. madde. Testler T000000000.4'te.
      3. **Okurun seçtiği saatte push (Mehmet 16 Ara 00:51: "Kullanıcı kaçta isterse o saatte bildirim gider"):**
         - `NotificationDispatchService.cs:459` genel gece bandı yalnız saatini sunucunun seçtiği gönderimlere uygulanır (öğrenilen saat, varsayılan, kampanya, geri kazanım).
         - Okurun `ReminderLocalHours` ve seri saati olarak kendi seçtiği saatte gönderim bandın dışında da gider.
         - `MobileController.cs:227` 09–22 reddi kalkar.
         - Test: 08:00 ve 23:00 seçen okura o saatte gider. Seçimi olmayan okura 02:00'de gitmez.
      4. Baba Yaga (1045) vurgu kayması:
         - Son sayfada sunucunun cümle listesi ile istemcinin vurgu aralıklarını yan yana çıkar.
         - Kalın satır (`**`/`#`) cümle sayımını kaydırıyor mu? Neden bul, düzelt.
         - Son sayfasında `**` ya da `#` geçen diğer metinleri tara.
         - Düzeltme sunucudaysa bu PR'a, istemcideyse 53'e.
      5. PR hazır olunca dur, Mehmet'e sor (dağıtım).
   **B. Veri (salt okuma) → `raporlar/2026-12-16_veri_gozlemler.md`:**
      - K1a: Son 30 gün, yarım kalan metinlerin yüzde kaçı yolculuk dışı? **%25'in altındaysa kartı (C4) yapma.** Yerine yalnız yolculuk kartında "Devam et" ve Kitaplar'daki mevcut rafın son 3 yarım metne genişlemesi.
      - K1b: Gerçek ödeme yapan her müşterinin ödemeden önceki son 3 olayı: onboarding, yolculuk kartı, kilitli kitap, sınır ya da seri.
      - K4: 52'den beri `avatar_item_earned` sayısı. Başlangıç yolculuğunda 2. durağı bitirenlerin 3. durağa geçme oranı (52 öncesi taban).
      - K5: 51'den beri `abandon_reason_shown/answered` dağılımı.
      - K6: Mehmet'in hesabını panelden bul (e-postası ya da misafir cihazı). 52'den beri seri geçmişi, `streak_celebration_shown`, o günlerde XP kazanıp kazanmadığı (günlük tavan dolunca okuma seriyi işletmiyor olabilir). Kutlama neden çıkmadı? Kod hatasıysa 53'e.
      - K7: Son 14 günde ses açılan okuma oturumu oranı.
      - K8: Her metin için seviye, kelime sayısı, başlatan, bitiren, bitirme oranı, ortanca süre ve bırakmanın sayfa dağılımı. Aynı seviye içinde kelime sayısına göre üç dilim, dilim başına en az 30 başlatan, 30 gün; yetmezse 60 gün.
   **C. Sürüm 53, tek konu "satış anı ve devam yolu", bu sırayla:**
      1. T00000000 (izin altyapısı ve indirimsiz deneme sonu ekranı), o maddedeki tanımla.
      2. Zil (karar 3'):
         - Kartta geniş "Yarın hatırlat" düğmesi kalkar. Seviye ve "yarın açılır" satırlarının sağına zil gelir: 44×44 pt, altında yazı.
         - Kurulan zaman ve durak cihazda saklanır. Bekleyen bildirim varsa zil "kurulu" çizilir. "Bugün/Yarın" her çizimde yeniden hesaplanır.
         - Kurulmuşken dokununca: "Tamam" / "Saati değiştir" (her saat seçilebilir) / "Vazgeç".
         - İzin yoksa izin metni ve "Ayarlara git".
         - Bitiş panelindeki "Yarın hatırlat" da aynı kalıcı durumu kullanır.
      3. Hatırlatma bildirimi metni (`journeyReminderTitle/Body`): tur 4 tablosu. Durağın Türkçe adı (`titleTr`) varsa kullanılır.
      4. "Kaldığın yer" kartı (K1a şartıyla):
         - Koşullar: yolculuk dışı, son 14 günde açılmış, bitmemiş. Birden çoksa en son açılan.
         - Aynı metinde 3 kez görülüp dokunulmazsa o metin için bir daha çıkmaz.
         - Sayfa sayısı yazılmaz, ilerleme çubuğu var.
         - Erişimi kapalıysa Premium değişkeni çıkar, **ama yalnız A1'de H3 canlıda doğrulandıysa**.
         - Kart yolculuk kartının üstünde durur.
         - "Neden bıraktın" kartı (`abandon_reason_strip`) ve sebep bağlantısı kaldırılır.
         - Yolculuk durağı yarıdaysa yolculuk kartının düğmesi "Devam et" olur.
      5. H2 istemci: "Bugün ücretsiz" etiketi yalnız `canUnlockToday` doğruysa görünür. Hak bittiyse etiket "Yarın ücretsiz" olur (T0000000000.3).
      6. Olaylar:
         - `continue_card_shown/tapped` {kilitli}
         - `reminder_bell_tapped` {durum: kur/kurulu/saat_degistir/vazgec}
         - `journey_card_premium_tapped`
         - `daily_unlock_limit_reached`
      7. Ekran görüntüleri `raporlar/ekran_2026-12-16/` altına: küçük ekran ve en büyük yazı. Dieter ve Don bakar. PR'lar hazır olunca dur, Mehmet'e sor.
   **D. 54'e kalanlar, 53'te YAPMA:**
      - Yıldız
      - Ekranın 10 dk açık kalması
      - Eşya eşiği değişikliği (gözlük 2. durakta)
      - Kutu açılışı ve "Kullan"
      - Eşya alanı (Kent katman maliyetini yazacak)
      - Arka planda dinleme (Kent iş büyüklüğünü yazacak)

T0000000000. **[13 Ara 11:05 · ACİL, gerçek kullanıcı etkisi. Sunucu kısmı sürüm beklemez; birleştirme ve dağıtım Mehmet'in "yap"ıyla.]** Mehmet'in telefonundan üç hata · `raporlar/2026-12-13_misafir_ekran_hatalari.md`
   1. **H3, sunucu:**
      - `FreeUnlockService.UnlockedIdsAsync`: bir kez açılan metin, havuzdan ya da yolculuktan çıkarılsa da kalıcı açık kalır (yalnız `IsActive = false` kapatır).
      - Önce **salt okuma:** bu kural yüzünden erişimi kapanmış ve bitirilmemiş müşteri açmalarının metin başına sayısı. Mehmet'in misafir hesabında First Ramadan in London nedeninin bu olduğunu doğrula.
      - **Test:** açılmış durak yolculuktan çıkarılınca hâlâ okunuyor.
   2. **H1, sunucu:** T000000000 ile aynı PR'da çıksın (1. durak her zaman açık, haktan düşmez).
   3. **H2, istemci (53):**
      - `home_hero_carousel.dart:297`: "Bugün ücretsiz" etiketi yalnız `canUnlockToday` doğruysa görünür; hak bittiyse "Yarın ücretsiz".
      - Raf, ön izleme ve "Bugün aç" düğmesi de aynı kontrolden geçer.
      - Ekle: l10n `heroFreeTomorrowChip` = "Yarın ücretsiz".
   4. **[YERİNE GEÇTİ → T00000000000/C4, 16 Ara: "neden bıraktın" sorusu tamamen kalkıyor; bu alt maddeyi yapma]** **H4, istemci (53):**
      - `abandon_reason_strip.dart`, rapordaki yeni kart: Devam et ana düğme, sebep küçük bağlantıda.
      - Kart yalnız okurun metne erişimi varsa çıkar.
      - Cevaptan sonra kart kaybolmaz, Devam et yerinde kalır.
   5. **H2 ara çözüm, sunucu (Mehmet 11:27: "yeni sürüm çıkmadan düzelir mi"):**
      - Okurun bugünkü hakkı bittiyse (`CanUnlockToday == false`), kitap listesi ve vitrin uçları o okura `isDailyUnlock = false` dönsün. 50 ve 52'de etiket kaybolur.
      - Önce koddan doğrula: `isDailyUnlock` istemcide başka nerede kullanılıyor (ön izleme "Bugün aç", kilitli içerik sayfası, önbellek)? Yan etki varsa yazıp dur.
      - Cihaz önbelleği: liste yenilenene kadar eski değer kalabilir; ne kadar kaldığını yaz.
   6. Sunucu PR'ı (H1 + H3 + H2 ara çözüm) hazır olunca dur ve Mehmet'e sor (dağıtım). 52 mağaza onayından önce çıkması hedef.

T000000000. **[13 Ara 01:07, MEHMET KARARI: "İlk durak metni tamamen ücretsiz olur. Günlük bir haktan da yememeli." Sunucu ağırlıklı; birleştirme ve dağıtım Mehmet'in "yap"ıyla.]** Her yolculuğun 1. durağı günlük haktan bağımsız açık · `raporlar/2026-12-13_haftalik_ozet_yeniden.md` §9
   1. **Sunucu:**
      - `JourneyService.BuildView`: `Position == 1` olan durak, ücretsiz okurda da her zaman `Open` döner (`Available`/`Tomorrow` olmaz).
      - `JourneyService.openStop` ve `FreeUnlockService`: 1. durak açılınca günlük hak **harcanmaz**. Okurun o günkü hakkı başka bir metin için duruyor olmalı.
      - Okuyucunun erişim denetimi (metin açma, ses, quiz): 1. durak metni ücretsiz okura açık. `StoryAccess.cs` ve okuma uçlarına bak.
   2. **Eski sürümler:** sunucu `Open` döndürdüğü için 50 ve 52 düğmesi "Oku" olur. Uygulamada ayrıca bak: `journey_models.dart:184–192` bir sonraki durağın durumunu istemcide tahmin ediyor. Yeni yolculuğa geçişte 1. durak yanlışlıkla `tomorrow` görünmesin.
   3. **[YERİNE GEÇTİ → T00000000000/C2, 16 Ara: 1. durak H1 ile hiç "yarın" olmuyor; 2.+ duraklarda ana düğme "Premium'la şimdi oku" + zil; bu alt maddeyi yapma]** **İlgili düzeltme (ekip önerisi, 53):** ücretsiz durak `tomorrow` olduğunda ana düğme "Yarın açılır", altta küçük bağlantı "Beklemeden okumak için Premium". Ücretsiz durağın düğmesinde "Premium" kelimesi geçmez (`journey_home_card.dart` `buttonLabel`).
   4. **Testler:**
      - Ücretsiz okur, hakkını başka metne harcamış; yolculuğun 1. durağı yine `Open`, açılıyor, hak sayacı değişmiyor.
      - Ücretsiz okur, hakkı duruyor; 1. durağı açıyor; hak hâlâ 1.
      - Durak 2 için eski kurallar aynen.
   5. **Ölçü:** yayın öncesi ve sonrası 14 gün, yolculuğa atanıp 1. durağı bitirenlerin oranı (müşteri, platforma göre).

T00000000. **[13 Ara 01:00, Mehmet 00:57: "teklif indirimsiz olacak; e-posta ya da bildirim için uygun olmak adına ne gerekiyorsa, izin vs. yapalım". Sürüm 53. PR birleştirme, canlı ve yayın Mehmet'in "yap"ıyla.]** İzin altyapısı + indirimsiz deneme sonu ekranı · tek kaynak `raporlar/2026-12-13_izin_altyapisi_ve_deneme_sonu.md` (§3, §4, §8 son metinler)
   1. **Önce koddan doğrula, sonra yaz (salt okuma):** Ücretsize dönen okurun defterinde 15'ten fazla kelime varsa ne oluyor? Görünüyor mu, çalışılabiliyor mu, yeni ekleme kapalı mı? Cevaba göre ücretsiz kartın son cümlesi kalır ya da çıkar; ekibe yaz.
   2. **Sunucu:**
      - `MarketingConsents` tablosu (geçmiş silinmez).
      - `MarketingPushOptIn` ve `MarketingEmailOptIn` alanları, varsayılan false.
      - Bildirim türlerine "tanıtım" sınıfı ve gönderici süzgeci.
      - `TrialEndScreenShownAt` bayrağı.
      - Deneme sonu ekranı için uç: denemede bitirilen hikâye, okunan kelime, defter, geçilen durak.
      - Tanıtım e-postası kodu **YAZILMAZ** (İYS bekleniyor).
   3. **Uygulama:**
      - Deneme sonu ekranı: yenilenmeden biten denemede bitişten sonraki ilk açılışta, bir kez. Eski deneme bitenlere de bir kez. Ödeyen, promosyon ve testçiye gösterilmez.
      - Profil > Bildirimler'de "Yenilikler ve kampanyalar" anahtarı, varsayılan kapalı.
      - Ekrandaki işaretsiz onay kutusu ve aydınlatma metni bağlantısı.
      - Onboarding'e hiçbir şey eklenmez.
   4. **Olaylar:**
      - `trial_end_screen_viewed`
      - `trial_end_premium_tapped`
      - `trial_end_free_tapped`
      - `marketing_consent_changed` (kanal, değer, kaynak)
   5. Gizlilik politikası paragrafı ve açık rıza metni v1: taslağı ekip yazacak; editör yalnız bağlantı yerini hazırlar.
   6. Ekran görüntüleri `raporlar/` altına; cihaz denemesinden önce ekip bakar.

T00000001. **[13 Ara 01:00 · SALT OKUMA, kod yok. Sayfanın yeniden yazımı Mehmet'in onayını bekliyor.]** Haftalık özet ön verisi · `raporlar/2026-12-13_haftalik_ozet_yeniden.md`
   1. Son 4 haftada müşteri başına haftalık okuma günü dağılımı (0, 1, 2…7). Hedef önerisinin (geçen hafta +1, en az 2, en çok 6) kaç kişiye ne önerdiği bu dağılımla sınanır.
   2. Okunan kelime (bitirilen metinlerin `WordCount` toplamı): kişi başına haftalık ortanca ve dağılım.
   3. Ücretsiz okurlardan geçen hafta günlük açma sınırına 2 ya da daha fazla kez takılanların sayısı (Premium satırının kaç kişiye çıkacağı).
   4. 52 sürümündeki haftalık özet sayfasının ekran görüntüsü (simülatör, okumuş bir hesapla). Ekip, Mehmet'in "amatörce" dediği hâli görmek istiyor.

T0000000. **[13 Ara 00:40, Mehmet: 52 görselsiz şimdi çıkar; görseller hazır olunca yeni sürüm (iOS), Play'e hazır olunca. Hesap: sarah (Id 68). Sarah'nın serisi 0'dı (son etkinlik 11 Ara); seri yalnız quiz ve kelime çalışmasıyla artıyor (16 Ara düzeltme: okuma da XP kazandırdıysa seriyi işletiyor, `ReadingSessionService.cs:166`; Sarah planı yine geçerli), bu yüzden editör 13, 14 ve 15 Ara'da simülatörde `critique_daily_quiz_test` ile Sarah'ya Günün Quizi'ni gerçekten oynatıyor; çekim 15 Ara, seri 3. Defterde 71 kelime var. Android telefon yok: emülatör kurulacak. iPhone 16 Pro Max yerine aynı çözünürlükte 17 Pro Max.]** **Mağaza görselleri için ham ekranlar (Mehmet 13 Ara 00:02 "onayladım"; liste `raporlar/2026-12-12_magaza_aso_ve_gorseller.md` → "Görseller: odak değişti").** Yayına yazma yok, yalnız ekran alma.
   - Derleme: `chore/release-1.0.5-52`, iOS simülatör **iPhone 16 Pro Max (1320×2868)**, açık tema, Türkçe. Saat 09:41, tam pil (`xcrun simctl status_bar ... override`).
   - Hesap: demo hesap, **gerçekten birkaç gün okumuş** hâlde (seri ≥3 gün, yolculukta 2 durak geçilmiş, defterde 20+ kelime). Yoksa önce okut; sahte sayı girme.
   - 8 ekran, `store_metadata/appstore/screenshots/raw_v3/01..08.png`:
     01 kitap önizleme (A2 ya da B1, kapaklı, özet görünür) · 02 okuyucu, bir kelimenin balonu açık · 03 okuma quizi sonucu (doğruların çoğu) · 04 Kelime Defterim çalışma kartı (ön yüz ya da cevap açık) · 05 Günün Quizi bir soru · 06 yolculuk, sıradaki durak · 07 seri kutlaması · 08 sesli okuma çalarken (vurgulu cümle)
   - Android için aynı 8 ekran 1080×1920 (emülatör), `playstore/screenshots/raw_v3/`.
   - Bitince repoya `raporlar/veri_2026-12-13_magaza_ham/` altına da kopyala ve dur; birleştirmeyi ekip yapar.

T000000. **[12 Ara 22:30: 52 DERLENDİ, MAĞAZAYA YÜKLENMEYİ BEKLİYOR — Mehmet: 51 yüklenmeyecek, doğrudan 1.0.5+52 gider. #67 canlıda (22:12), #23 main'de, sürüm dalı `chore/release-1.0.5-52`. Geriye dönük aşama betiği Mehmet'in onayıyla çalıştı: 3 okur aşama 1. iOS arşivi Organizer'da, Android `~/Desktop/DailyEnglish-1.0.5-52.aab`. Sürüm notu 1.0.5 metni aynen. 52 yayına girdiği gün: kuyruk 66/67 (#65 → #58 → master). #59 ondan sonra.]** **[Önceki: SÜRÜM 52 KODU HAZIR — Flutter PR #23 (main'e), sunucu PR #67 (master'a, migration yok; yolculuk CompletedAt düzeltmesi + journey_completed tek kayıt). İkisi de Mehmet'in birleştirme sözünü bekliyor; sıra: #67 canlıya → #23 → 52 derlemesi. Geriye dönük aşama betiği `scripts/backfill_avatar_stage_2026_12_12.sql` çalıştırılmadı (canlıda 3 okur aşama 1 alır), canlıya yazma onayı ister.]** **[12 Ara 11:00: SÜRÜM 51 KISMI BİTTİ — sunucu #66 canlıda, Flutter #22 main'de ve sürüm dalında (1.0.5+51); görseller onaylı; durum `raporlar/2026-12-12_avatar_ekibe_devir.md`. Kalan: adım 3 (sürüm 52), 51 mağazadan geçince.]** **[02:45: adım 2 bitti; ekip cevabı `raporlar/2026-12-12_avatar_kod_bulgulari.md` sonunda — kod işine başla, görseller `veri_2026-12-12_esya/kaynaklar.md` gelince]** **ŞİMDİ, ÖNCE BU — Avatar ve eşyalar kodlansın (Mehmet 12 Ara 01:29: "tamam haydi uygulayalım"; 01:33 ekip incelemesi istedi, inceleme bitti. Bu söz kod yazma ve PR açma içindir. Birleştirme, canlıya yazma, mağaza yine ayrı "yap" ister.)**
   **Tek kaynak:** `raporlar/2026-12-11_profil_resmi.md` → **"SON TANIM"** tablosu (12 Ara 01:50). Aşağıdaki 63.2–63.5 ile çelişirse SON TANIM geçerli.
   1. Görseller: 0. aşama = 1. aşamanın referans aldığı görsel (Leonardo'da gözlüklü üretimin ayrıntısında referans görünür). Gözlük ve atkı kareleri 63.5'te; tilki ve baykuş atkısını ekip yeniden üretecek, onları bekle. Kesim (rembg `isnet-general-use`), WebP 512 px. **Önce kontrol sayfası:** 6 hayvan × 3 aşama × 4 zemin, 56 ve 150 pt. Ekip onaylamadan PR açma.
   2. Sürüm 51: geçici avatar (SHA-1 kuralı), zorunlu seçim ekranı (**fotoğrafı olan, galeri ya da Google, ekranı görmez; fotoğrafa eşya konmaz**; Mehmet 01:59 + ekip kararı, raporda "Fotoğrafa eşya konur mu?"), sonradan değiştirme, kalıcılık, hesap geçişi kopyası (#64 ile aynı PR), `AvatarStage` alanı kapalı, 51 olayları.
   3. Sürüm 52: aşama gösterimi, geriye dönük atama (önce salt okuma ile sayıyı raporla), yolculuk sayfası satırı, kazanma geçişi, gizleme anahtarı, 52 olayları.
   4. Koddan bul: yolculuk "bitti" kaydı nerede, yolculuk kimliğiyle mi? İlk gün akışında bitiş → seri kutlaması → rozet penceresi sırası nerede kuruluyor? İkisini kodlamadan önce ekibe yaz.
   5. Her PR'ın ekran görüntüsü `raporlar/` altına. Cihaz denemesinden önce ekip bakar.

T00000. **[YAPILDI 11 Ara gece — `raporlar/2026-12-11_surum51_kalan_isler.md`: kod bitti, açık PR Flutter #17/#18/#19/#20, sunucu #58/#59/#63/#64; #53 canlı, 53.1 ve 53.2 çalışmış; kalan iş iOS+Android cihaz denemesi ve sürüm notu]** **Sürüm 51 durum tablosu (ekip, 11 Ara 22:40; Mehmet: "sürümden önce kalan iş var mı?"; salt okuma, ÖNCE BU)** Ekip depodan durumu kesin göremiyor (Flutter ve sunucu dalları ekipte yok). Tek tabloyla `raporlar/2026-12-11_surum51_kalan_isler.md` dosyasına yaz, Mehmet'e özetle: her satır için durum (yapıldı / PR açık / kodlanmadı / cihazda denenmedi) ve kalan süre.
   - Sunucu: #53 (olay paketleri iki kez yazılmaz) canlıda mı; 53.1 (54/57 betiği) ve 53.2 (paylaşılan bildirim adresi temizliği) çalıştı mı; #48, #54, #59, `feat/subscriptions-last-activity` durumu.
   - Uygulama PR'ları: Flutter #10 (olay kaybı), #16, #17, #18 (seri kutlaması) birleşti mi.
   - Kod: 46.3–46.6 (seri, haftalık rapor, ödeme noktaları), 47.2–47.3 (quiz premium), 51 ve 52'nin sürüm 51 kısmı, 68'in sürüm 51 kısmı, 65 (e-posta doğrulama ekranı; küçükse 51).
   - Yayın öncesi taban: 46.2 ve 47.1 alındı mı.
   - T12'deki cihaz denemesi listesi (iOS + Android) ve sürüm notu.
   - Bildirimler (66/67) sunucu işi, sürüme bağlı değil; ayrı satır.

T0000. **[KODLANDI 11 Ara gece — Flutter PR #18 (#17'nin üstünde), birleştirme Mehmet'in sözüyle. SON HÂL uygulandı; ek olarak: boş günler düz krem (#F5EDE0), başlık her ekranda tek satır (Mehmet 22:40: "alt satıra geçmesin"), ana sayfa Test menüsünde 1./4./7. gün girişi (release'de yalnız `--dart-define=DEV_MENU=true` ile). 1. gün rozet tavanı 3→1, telafi gelirse 1. gün kutlaması yok, olaylar `streak_celebration_shown/closed`. 1501 test geçti; görüntüler Mehmet'in masaüstünde `Seri_ekranlari/K64`. Cihazda kurulu.]** Kuyruk 64: Seri kutlama ekranı yeniden tasarım (Mehmet, 11 Ara; EKİP İŞİ: Don Normal + Dieter Koç, BJ Sis; itiraz Nassim)** · girdi `raporlar/2026-12-11_surum51_cihaz_testi_degisiklikler.md` §2, §7 (S1 "okuma damgası"), §8 · görüntüler `raporlar/veri_2026-12-11_surum51/seri_03..05_*.png`
   **[YAP VERİLDİ — SIRADAKİ İŞ: Mehmet 11 Ara 21:05 son onay "tamam, bunu kodlayalım"; 20:59 alev 16 pt aşağı; 20:36 "Bu sayfa oldu, yapalım. Sol üste çıkış için çarpı."]** Uygulanacak tasarım: `raporlar/2026-12-11_k64_seri_kutlama_tasarimi.md` **"SON HÂL" bölümü** (görüntü `raporlar/veri_2026-12-11_k64/kutlama_son.png`, prototip `alev_son.html`). Diğer turlar geçmiş kaydıdır, uygulanmaz. Hedef sürüm 51 (13 Ara akşamı kesim); yetişmezse 52 ve Mehmet'e söyle.
   **Mehmet:** "Kutlama ekranları pek kutlama ekranlarına benzemiyor ama." Ardından: "Ekibe ver bu işi. UI ve UX uzmanları baksın."
   **Bugünkü hâl (sürüm 51, PR #16 ve #17):**
   - Krem zemin, sol üstte 96 pt sayı, altında "günlük seri", başlık, alt satır, 7 günlük şerit, "Devam et".
   - Ateş, renk alanı ve hareket yok. Bir bilgi sayfası gibi duruyor.
   - T000(b)'deki "büyük ateş, rozet gösterimi gibi" isteği karşılanmadı.
   **Değişmeyecek kararlar:**
   - Kutlama seri başladığında ve her arttığında, günde bir kez açılır (Mehmet, 11 Ara: "kutlama her gün açılsın").
   - Metinler PR #17'de: 1. gün "Serin başladı.", 7. gün "Serin bir hafta oldu.", diğer günler "Serin {n} gün oldu.", alt satır "Yarın da okursan {n+1}. gün." Dondurma gününde de doğru kalırlar.
   - Premium kartı yok.
   - Başka bir uygulamanın kopyası değil, özgün olacak (Duolingo ya da EWA değil).
   - "Devam et" ilk karede görünür ve basılabilir.
   **İstenen (ekipten, kod değil):**
   1. **Don (akış):**
      - Okuma bitiş ekranından sonra kutlamanın yeri ve süresi.
      - 1. günde ekran yığılması: bitiş, rozet pencereleri, kutlama.
      - Sıradan gün ile dönüm günü (1, 3, 7, 14, 30) ayrımı.
   2. **Dieter (görünüm):** Ekran tasarımı.
      - Yerleşim, renk alanı, büyük ateş ve damga ya da rozet, yazı boyları, hareket (süre, eğri, titreşim), "hareketi azalt" hâli.
      - Küçük ekran (SE 3) ve büyük yazı boyutu.
      - Her gün tipi için kare kare ASCII ya da çizim: 1. gün, sıradan gün, 7. gün.
      - §7'deki "okuma damgası" bir öneri; kabul, değişiklik ya da ret gerekçesiyle.
   3. **BJ (his):**
      - Her gün açılan ekranın 8. günden sonra sıkmaması için sıradan günle dönüm günü arasındaki fark.
      - "Bunu gören ne hisseder, sonra ne yapar?"
   4. **Nassim:** Tur 2 itirazı.
   5. **Kent:** 13 Ara kesimine sığar mı, yoksa 52 mi? Editörün kod tahminiyle birlikte.
   **Teslim:** Mehmet'e "Turlarda elenenler" bölümüyle tek karar sayfası ve editöre kopyalanabilir iş tanımı. Kod Mehmet'in "yap"ıyla editörde yazılır.
   **Takvim:** Kod kesimi 13 Ara akşamı. Tasarım 12 Ara içinde gelirse 51'e girebilir, gelmezse 52.

T000. **Kuyruk 62: Seri görünümü ve cihaz testi bulguları (Mehmet, 11 Ara 16:00–16:30; sürüm 51 öncesi)**
   **Mehmet:** "Profil kartının içinde seri ateş simgesiyle gösteriliyordu, o gösterim daha iyiydi. Seri başladığında ya da arttığında Duolingo ya da EWA tarzı, rozet gösterimi gibi ekranda seriyi göstermek iyi olurdu."
   - (a) Ana sayfa başlığındaki her zaman açık büyük seri satırı (sürüm 51, `home_header.dart`, 632aa210) kalkar; seri profil kartındaki ateş simgesiyle gösterilir.
   - (b) Seri **başladığında (1. gün) ve her arttığında** (günün ilk bitirişi) kısa bir kutlama ekranı: rozet gösterimi gibi, büyük ateş + gün sayısı + 7 günlük şerit, dokununca kapanır. Mevcut `StreakMilestonePage` (3. ve 7. gün) genişletilir; günde en çok bir kez. Görünüm özgün olacak (Dieter), başka uygulamanın kopyası değil.
   - Cihaz testi bulguları (teşhis editörde): balondaki "Cümleyi çevir" görünmüyor (sunucu 200 dönüyor); uzun basıp çevirdikten sonra play kesildiği yerden devam ediyor, çevrilen cümleden değil; kitap bitince ana sayfadaki seri anında güncellenmedi (#12 bu yolu kapsamıyor olabilir).

T00. **Kuyruk 54: Seri sayacı anında güncellenmiyor (Mehmet, 10 Ara 02:14; ÖNCELİKLİ, sürüm 51'in çekirdeği; kod ayrı dal + test)**
   **Mehmet:** "Profildeki seri sayacının güncellenmesi için uygulamadan çıkıp tekrar girmek gerekiyor. Kullanıcı kitap bitirse de 'acaba bitirmedim mi' diyor. Ödül gelmezse problem. Anında güncellensin."
   **İstenen davranış:** okuma ya da quiz bittiği an seri; bitiş ekranında, ana sayfa başlığında, profilde ve quiz sayfasında aynı anda ve aynı sayıyla görünür. Uygulamayı kapatıp açmak hiçbir zaman gerekmez.
   **Ekibin koddan okuduğu olası sebepler** (doğrula, varsayma):
   1. Seri yalnız SignalR `streakUpdated` olayıyla güncelleniyor (`main.dart:1081` → `XPStateService.updateStreak`). Telefon arka plandan dönünce ya da bağlantı koptuysa olay gelmiyor; `fetchFromAPI` yalnız açılışta ve profilin `initState`'inde çalışıyor.
   2. Profil sekmesi alt menüde canlı tutuluyorsa `initState` bir kez çalışır (`profile_page.dart:112`). Sekmeye dönüşte tazeleme yok.
   3. Okuma bitirme (`/complete`) ve quiz (`/api/quiz/complete`) cevapları güncel seriyi taşıyorsa bu değer `XPStateService`'e yazılmıyor olabilir.
   **İş:**
   - (a) Okuma ve quiz bitiş cevabındaki seri ve XP doğrudan `XPStateService`'e yazılsın. SignalR yalnız ek yol olsun, tek yol olmasın.
   - (b) Uygulama ön plana dönünce ve profil, ana sayfa ya da quiz sekmesi görünür olunca `fetchFromAPI`, kısa bir aralıkla sınırlı.
   - (c) Bitiş ekranı seriyi istemci tahminiyle değil, (a)'daki sunucu değeriyle göstersin. Ağ yoksa "bugün okundu" işareti yine dolsun, sayı bağlantı gelince düzelsin.
   **Test:**
   - SignalR kapalıyken metin bitir → 4 yerde de anında doğru sayı;
   - arka plana al, gece yarısını geçir, geri dön;
   - uçak modunda bitir, sonra bağlan.
   Cihazda ekran kaydı.
   **Taban ölçü:** tazeleme sonrası, bitirdiği hâlde serisi aynı gün artmamış görünen kullanıcı vakası 0.

T0. **Kuyruk 53: 11–12 Ara'dan önce sunucu tarafı (ACİL; uygulama sürümü beklemez; her yazma ve yayın "yap" ile)** · kaynak `raporlar/2026-12-10_k44_deneme_ve_panel.md`, `raporlar/2026-12-10_tutunma_olcumleri_45.md`
   1. **[YAP verildi: Mehmet, 10 Ara 02:03]** **54 ve 57 veri düzeltmesi:** `AutoRenewOverwriteFix_2026_12_09.sql` (geri alma dosyasıyla). 11 Ara'dan önce çalışmazsa, yenilemeyi kapatmış bu iki kişiye "ücretlendirileceksin" hatırlatması gider. Önce #54'ün (`72e27cd`) canlıda olduğunu doğrula.
   2. **[YAP verildi: Mehmet, 10 Ara 02:03; betik yazılıp geri alma dosyasıyla çalıştırılır]** **Paylaşılan bildirim adresi:** 42 adres / 98 hesap (46 müşteri).
      - `ReleaseTokenFromOtherAccountsAsync` canlıda mı?
      - Tek seferlik temizlik betiği: her adres yalnız en son kaydeden hesapta kalsın; geri alma dosyasıyla.
      - Bu hata yanlış kişiye bildirim gönderebilir. Sürüm 51'den ve seri bildirimlerinden önce kapanmalı.
   3. `feat/subscriptions-last-activity` ve sunucu PR #48 (yönetim paneli) "yap" ile canlıya.
   4. **[KAPANDI: Mehmet, 10 Ara 02:03: "sorun yok, elimizden geleni yaptık, böyle kalsın"]** **Bildirim izni olmayan denemeler** (47, 48: 11 Ara; 49: 12 Ara; Android'de izin yok %56):
      - Bugün hatırlatma hiç gitmiyor. Sunucu tarafında yapılabilecek bir şey var mı, yaz (örn. uygulama açılınca gösterilecek kalıcı bir uyarı kaydı).
      - Yoksa sürüm 51'e "denemen {gün} bitiyor, sonra {plan} başlar, iptal: ..." ana sayfa satırı eklensin (52.3 ile aynı yer). Söz verilen hatırlatma tutulmalı.


> **9 Ara (editör, kuyruk incelemesi):** Aşağıdaki maddeler yapılmış ama burada açık duruyordu; Biten'e eklendi: **32** (kayıt 37 sonuçlandı, 4 Ara), **33** (PR #41 canlıda), **34** (model `eleven_v4`, başlangıç yolculukları), **36** (PR #36 canlıda), **38** (8 metin canlıda, 295 klip), **40** (Biten "Y"), **41** (PR #38 canlıda), **43.3** (1037 ElevenLabs'te, 5 Ara). 45.3'ün ikinci yarısı (paylaşılan bildirim adresi) PR #37 ile kapandı (3 Ara). Açık kalan sunucu PR'ı: #48 (yönetim paneli, 5 Ara).
> **Çelişki kapandı (Mehmet, 9 Ara: "bırak, istisna olarak not düş"):** deneme hatırlatması e-postası istisna olarak `guncel_is_listesi.md` "Durdurulanlar"a yazıldı.
> **9 Ara gece (editör, kuyruk ilerlemesi):**
> - **48:** kod yazıldı ve test edildi, PR'lar açık (yayın "yap" ile): uygulama Flutter #10 (olay kuyruğu diskte; 1352 test), sunucu #53 (aynı parti iki kez yazılmaz; önce sunucu yayına çıkar).
> - **44.1:** 54 ve 57'de panel yanlış; sebep yeniden doğrulamanın yenilemeyi "açık" yazması. Düzeltme sunucu PR #54; 54/57 veri betiği hazır, çalıştırılmadı. **44.2:** liste `raporlar/2026-12-10_k44_deneme_ve_panel.md`. 47, 48, 49'a hiçbir yoldan hatırlatma gitmiyor.
> - **45.6:** uç abonelik kayıtlarından sayıyor; sunucu dalı `fix/trial-conversion-from-store-records`. **45.7:** `raporlar/2026-12-10_bildirim_tutma_grubu_tasarim.md`; %10 tür başına sonuç vermiyor, öneri kişi bazında %20, 4 hafta. **45.1–45.5:** ölçüm sürüyor.


> **4 Ara gece (Mehmet: "onay bekleyenler için hepsine onay veriyorum. yazma pr açma vs hepsi sende. kuyruktaki tüm işleri sabaha kadar tamamla"):**
> - Canlıya yazıldı: 8 metne `PublishedAt` (E6 bugün duyurur); parti 2'nin 49 metni, 72 quiz açıklaması, 6 soru ve 9 cevap (yedek tablolar `_Backup_EylulParti2_*`); 5 özel ad (Wilma Rudolph, Rudolph, Rosa Parks, Parks, Olympic Games). Flutter PR #7 birleşti (`6d3ded0`).
> - Ses (8 canlı ElevenLabs metni): kesici, iki cümle arasındaki en sessiz anı seçtiği için durak ünsüzünün kapanmasında kesiyordu. Sonuç: önceki cümlenin son sesi ("weak"in k'sı) sonraki klibin başına geçiyordu, klip başlarında da nefes ve gürültü izi kalıyordu. Düzeltme: kayan sesler geri taşındı, cümle dışı kısımlar sessizleştirildi; aralıklar doğal duraklamaya indi (en az 540, en çok 1.000 ms; paragraf 1.200 ms). Betikler `~/DailyEnglish-kapak/ses/eylul8/betikler/` (`yutulan_bul.py`, `onar.py`, `temizle.py`, `yayin_c.py`), çıktı `~/DailyEnglish-kapak/ses/eylul8_v2/`. **Canlıda (4 Ara ~09:40):** 8 metnin 295 klibi yeni anahtarlarla (`…-r2.mp3`) yüklendi, 295/295 adres 200; `SentenceAudioClips`'te 295 satırın `AudioUrl`, `DurationMs`, `WordTimingsJson`'u yazıldı. Betik `EylulElevenLabs8Recut_2026_12_04.sql`, geri alma `_REVERT`, yedek `_Backup_EylulElevenLabs8Recut_2026_12_04`. Kontrol: taşınmış ünsüz 0 (önce 6: weak, walk, back, old, count, early); ASR farkları yalnız yazım (ketchup → catch up, Nina → Mina); p14'te "weak"in k'sı artık 6. klibin sonunda. Eski klipler depoda duruyor, uygulamada önbellekte olanlar yeni adresi bir sonraki yüklemede alır.
>   - **Gelecek üretimler:** `uret.py` kesimi artık −50 dB altındaki en uzun sessiz bölümün ortasından yapıyor (`quiet_cut`; eski hâli `uret_argmin_eski.py`). Hat: `uret.py` → `temizle.py` → `yayin_c.py`.
> - Başlıklar: 3 Ara listesinin 42 kapalı metni canlıya yazıldı (26'sı zaten aynıydı; `EylulTitles68_2026_12_04.sql`). Kalan 88 metin için öneri `raporlar/2026-12-04_baslik_listesi_91.md`: 76'sı kalıyor, 12 öneri Mehmet'in onayıyla canlıda (4 Ara akşam, `EylulTitles12_2026_12_04.sql`).
> - **4 Ara akşam (Mehmet: "hepsini onayladım"):**
>   - PR #45 (test saati sabit, test DB temizliği) birleşti (`49eec07`).
>   - E6 bekleme süresi 7 → 2 gün: PR #46 birleşti (`b6cf891`), 2 yeni test.
>   - 12 başlık önerisi canlıda (`SubtitleTR`; `EylulTitles12_2026_12_04.sql`, + `_REVERT`).
>   - 27 Ağu klipleri (161 George, 120 Daniel; 46 klip) ücretsiz planda üretilmiş, lisanssız: Mehmet "yeniden üretiriz" dedi. Sırada.
> - **4 Ara gece (Mehmet: "onaylandı"):**
>   - 161 ve 120'nin ElevenLabs sesi Creator planla yeniden üretildi, aynı sesler (George, Daniel), eleven_v4_turbo; 46 klip canlıda, 46/46 adres 200, ünsüz kayması 0. Betik `LicensedAudio161_120_2026_12_04.sql` (+ `_REVERT`), ses `~/DailyEnglish-kapak/ses/lisans_161_120/`.
>   - Quiet Trouble dizisi (1173–1176, kapalı) A2 → B1: Thursday Bus tek başına taşınsa A2 okur dizinin sonunda B1'e çarpardı (`EylulQuietTroubleB1_2026_12_04.sql`).
>   - Önce/sonra kör ölçüm: `raporlar/2026-12-04_kor_olcum_once_sonra.md` (girişler 2/10 → 8/10 net; genel puan değişmedi).
>   - Kayıt 37 (Play API, salt okuma): kullanıcı 3 Ara 09:20'de kendisi iptal etti; 999,99 TL yenileme hiç alınmadı, süre doldu. Para/iade sorunu yok.
>   - `GOOGLE_CLOUD_TTS_API_KEY` Railway'e girildi (Mehmet: "sen gir"); yeniden dağıtım başarılı, sağlık 200, ElevenLabs anahtarı değişmedi.
>   - `AppStore__ProviderToken`: Campaigns ekranında yeterli veri olmadığı için bağlantı üretici görünmüyor; veri oluşunca yeniden bakılacak. Acil değil, `/indir` sayımı çalışıyor.
>   - Yönetim panelinin ses üretme bölümü incelendi (ElevenLabs'te "Üret" sunucu ayarıyla v2 üretir, atama onaysız, tek cümle yükleme diske yazıyor). **Mehmet: "oraya dokunma, ben karıştırmam."** Kod işi açılmayacak.
>   - tur07 balon partisi canlıda (Y'de; Biten'de).
>   - **Başlangıç yolculuklarının 12 metni ElevenLabs'te, canlıda (5 Ara ~00:45; Mehmet: "ilk okuma yolundaki metinleri en iyi seslerimizle üret ve yükle … öncesinde kontrol et"):** A1 124, 916, 1083, 1085 · A2 1037, 1070, 1045, 1023 · B1 1032, 120, 1019, 1059. Ayrıntı Biten'de.
>   - **Ses notu (Mehmet, 5 Ara):** "First Ramadan in London" sesi için "çok güzel ses, bunu not al." Ses **Christopher** (`G17SuINrv2H9FC6nvetn`, İngiliz, orta yaş erkek), `eleven_v4`, A1 hızı. Kör ikili testte de 3/3 almıştı. Yeni metin ve dizilerde ses seçerken ilk aday. Aksan ilkesi (İngiliz ses yalnız İngiltere'de geçen metinlerde) şimdilik duruyor; Christopher için gevşetilip gevşetilmeyeceği Mehmet'e sorulacak.
> - Kalite kontrolü: parti 3 (B1–C1 tekil 56 metin, hafif kontrol) 09:25'te başladı, `~/DailyEnglish-kapak/kalite/parti3/`; parti 4 (4 dizinin 26 bölümü, A1/A2 kuralları, önceki bölümler bağlamda). **Parti 3 canlıda (~16:00)**, ayrıntı Y'de.
> - Sabah sayımı: `raporlar/2026-12-04_sabah_sayimi.md`.
> - Sunucu PR #39: canlıda çalışmış veri betiklerinin depoya alınması. Birleşti (`9c3e905`). Eski betik PR'ları #17, #31, #32 de birleşti.
> - **Kod PR'ları (ajanlar yazdı, editör inceledi; Mehmet'in genel onayıyla):**
>   - **#40 Data Protection anahtarları veritabanında** (`5ce2dec`, canlıda): yeniden başlatmada antiforgery ve çerez anahtarı kaybolmuyor. Canlıda `DataProtectionKeys` 1 satır, sağlık 200.
>   - **#41 Yönetim paneli** (`f9f3227`, canlıda):
>     - önümüzdeki 7 günün yenilemeleri;
>     - tek "Durum" sütunu ("Ödeme bekleniyor", "Ücretsiz" dahil);
>     - "Ücretli" yalnız ödeme kanıtıyla;
>     - tarih süzgeci TR günüyle;
>     - hesap türü değişikliği onaylı;
>     - adresteki `?token=` yerine HttpOnly oturum çerezi.
>     - Editör notu: eski `?token=` bağlantısı 30 dakika geçerli bir çerez yazıyor. Bağlantı paylaşılırsa oturum sabitleme riski önceden de vardı, şimdi 30 dakikayla sınırlı.
>   - **#43 Google ilk satın alma yarışı** (`a5731ca`, canlıda): tip 4 bildirimi kayıttan önce gelirse artık hata değil, "awaiting receipt" notu; Slack'e hata gitmiyor. Google güvenlik ağı (hesabı `obfuscatedExternalAccountId` ile bulma) ayrı iş.
>   - **#44 Yenilemesi bekleyen aboneye erişim:** bitiş geçmiş, yenileme açık ve durumu Active/Trial/GracePeriod olan kayıt 3 gün erişimini korur (37'nin sorunu). Google ON_HOLD artık Expired. Editör, panelin "Ödeme bekleniyor" durumunu aynı 3 günlük pencereye bağladı ve test ekledi. **Canlıda** (`57df41b`).
>   - **#42 İndirme bağlantısı sayımı:** `/indir` tıklamaları gün, kaynak, kampanya ve platforma göre sayılıyor; kimlik, IP ve tarayıcı bilgisi tutulmuyor. Yönetim panelinde son 30 gün. **Canlıda** (`b1213ca`); `/indir` iPhone'da App Store'a `ct` ile yönleniyor (editörün deneme tıklaması silindi). Kopyalanabilir bağlantılar: `https://getdailyenglish.com/indir?kaynak=instagram&ct=bio`, `…&ct=story`, `…&ct=reel-<kisa-ad>`.
>     - **Mehmet'in işi:** App Store Connect → Analytics → Sources → Campaigns → "Generate a campaign link" ekranından `pt=` değerini alıp Railway'e `AppStore__ProviderToken` olarak girmek. Girilene kadar Apple kampanyayı raporlamaz; bizim sayım çalışır.
> - **Ortam:** yerel Postgres'te yarım kalan test koşularından 877 `de_test_*` veritabanı birikmişti (8,3 GB); silindi, disk 13 GB boş. Test fixture'ı öldürülen koşuda veritabanını bırakıyor; açılışta eskileri silen bir temizlik ileride eklenmeli.
> - **Kararsız test:** `NotificationDispatchStreakEveningTests` saat başına denk gelirse düşüyor; yerel saati kurduğu an ile gönderim anı farklı saate düşünce. CI yeniden çalışınca geçti. Düzeltme: testte saati sabitlemek.

AA. **Kuyruk 42: Özel ad tanımları (Mehmet, 4 Ara gece)** · Mehmet: "özel kişi yer ve şehirler için tanım bırakıyorduk. Bu tanımla okuyucuyu hikâyenin içine çekmek için önemli. Bunları kontrol et."
   - Tanımlar `ProperNouns` kataloğunda (Name, Type, TranslationTr, ExplanationTr); kelime balonu gösteriyor, önbellek 10 dakika.
   - Canlıdaki 8 metinde eksik 5 ad yazıldı.
   - Tarama: canlı 295 + Eylül 151 metin, katalogda olmayan 1.118 aday (çoğu kurgu karakter ya da sıradan sözcük). Gerçek adlar için Türkçe tanım taslağı `~/DailyEnglish-kapak/ozel/yeni_kayitlar.tsv`; editör örnekleyip doğrular, sonra betikle yazar.
   - Sonra: yeni metin yüklenirken özel ad kontrolü yükleme adımına eklenmeli (eksik tanımı listelesin).
   - **Canlıda (4 Ara ~09:44):** 567 yeni tanım (katalog 396 → 963). Betik `EylulProperNounsAll_2026_12_04.sql`, geri alma `_REVERT` (yalnız bu betiğin açtığı adları siler). Ajan 1.118 adayı ayırdı: 622 gerçek, 292 kurgu, 204 ad değil; 632 kayıt yazdı. Editör 25 kayıt örnekledi, olgu hatası yok.
   - **Atlanan 65** (`~/DailyEnglish-kapak/ozel/atlanan_2026_12_04.tsv`):
     - 34 tek başına genel ad (William, Richard, Petrov, Watson, Hall, White, Bell, Victoria, Hardy…). Katalog adla eşleştiği için başka metindeki başka kişiye yanlış tanım gösterirdi; tam adları (Stanislav Petrov, Grace Hopper…) yazıldı.
     - 28 gün ve ay adı; sözlük balonu yeterli.
     - 3 emin olunmayan kayıt (Big Bend Mountain, Old Jack, Galle).
   - **Var olan sorun:** katalogdaki "Ford" Henry Ford diye açıklıyor; 1189'da kastedilen Kent Ford. Tek başına soyadı kayıtları için metin bazında ayrım yok (kod işi, ileride).
   - **Canlı metinlerde olgu şüphesi (ajanın bulgusu, düzeltilmedi; canlı metin değişirse o cümlenin sesi yeniden üretilmeli):**
     - 992: Salvi çeşmede "otuz yıl" çalışmadı, ~19 yıl çalıştı (1732–1751); otuz yıl yapımın toplam süresi.
     - 1004: Ağlama Duvarı tapınağın kendisinden değil, Tapınak Tepesi'nin istinat duvarından kalma.
     - 1002: Kilwa "Arabian" değil, Tanzanya kıyısında Svahili şehri.
     - 1074: "Zimmermann" değil Zimmerman; Dylan Duluth'ta doğdu, Hibbing'de büyüdü.
     - 1202: Cervantes ve Shakespeare aynı gün ölmedi (takvim farkı).
     - 1009: 751 savaşı Semerkant yakınında değil, Talas'ta.
     - **Düzeltildi, canlıda (4 Ara gece, Mehmet'in onayıyla):** 5 canlı metinde cümle + aynı ayarlarla yeni Google Charon klibi tek işlemde; 1202 (kapalı) takvim notu ve quiz 6883 açıklaması. Betik `LiveFactFix_2026_12_04.sql` (+ `_REVERT`). Ses `~/DailyEnglish-kapak/olgu_canli_1204/`.
     - **Bulgu:** canlıda `GOOGLE_CLOUD_TTS_API_KEY` tanımlı değil; sunucu şu an Google sesi hiç üretemiyor (`generate-audio` yeni cümlede hata verir). Klipler yerel `.env` anahtarıyla, sunucunun ayarlarıyla üretildi. Railway'e anahtar girilmeli (Mehmet).


### ŞİMDİ (30 Kas gece; bu sırayla) · Mehmet, 30 Kas 22:25: "Onayladım. Kuyruğu güncelle. Editör birazdan başlayacak."
> Bu onay üç şey için: **(a)** Eylül paketinin 36 Türkçe adı ve 159 açıklaması (dil ekibi son hâli, 63 = "Üç Kâse Su"), **(b)** canlıdaki 3 ad ve 31 açıklama, **(c)** parti 1'in 20 düzeltilmiş A1 gövdesi. Bu işler için canlıya yazma onayı verilmiştir; editör yazmadan önce yine tek satırla ne yazacağını söyler (kaç satır, geri alma), cevap beklemeden devam etmez. Para harcatan çağrı ve silme bu onayın dışında.

A. **Kuyruk 22:** canlıdaki 31 açıklama + 3 ad (`raporlar/veri_2026-11-30_canli_aciklama/once_sonra.tsv`). Yedek, geri alma betiği; "önce" canlıdakiyle aynı değilse o satırı atla ve yaz.
B. **Eylül paketi son hâli yerelde (kuyruk 16'nın devamı):**
   1. Ad ve açıklamalar `raporlar/veri_2026-11-30_eylul_adlar/adlar_aciklamalar.tsv`'den (`SubtitleTR`, `DescriptionTR`).
   2. Parti 1'in 20 A1 metni `raporlar/veri_2026-11-30_parti1/metinler_duzeltilmis.md` gövdesiyle (quiz ve kelime tablosu bu gövdeye uyuyor mu, değişen cümlelerde kontrol et; uymayan soru varsa listele).
   3. Ekip kararları (`raporlar/2026-11-30_eylul_ekip_kararlari.md`): Owens ve Zatopek özetleri (432 / 435 krk), "Cities" → Travel, "The Sixth Key" / "Page Two" İngilizce adları, `IsStarterPack` hepsi hayır, `NextHook` dizi dışında boş. Dizi bağlama (Mill Road, Boat Four, iki mini kitap) bu adımda ya da ayrı betikle; hangisi az iş, sen seç.
   4. Doğrula: 159 metin, ad ve açıklama 159/159 TSV ile aynı, parti 1 gövdeleri 20/20.
B5. **Yayına alınmayacak 5 metin (ekip kararı, `raporlar/2026-12-01_paket_canli_cakisma.md`):** Onions Are Not Sad, Venice Was Built on Trees, The Clock Is Wrong, The Island That Whistles, When Ice Was a Crop. Yüklenebilir ama `IsActive` hiçbir zaman açılmaz; yayın listelerine girmez; dizi, yolculuk ya da başlangıçta kullanılmaz.
C. **Canlıya kapalı yükleme** (`IsActive` = hayır, okura görünmez): B doğrulandıktan sonra. Yayın (etkinleştirme) bu işte yok; kapak ve ses gelmeden hiçbir metin açılmaz.
D. **Kuyruk 21:** canlı 287 metnin tam dökümü (21.3 önce; ekip bunu bekliyor), sonra Eylül açıklamalarına bağımsız göz (21.1) ve İngilizce açıklama sorusu (21.2).
E. **Kuyruk 20:** analitik soruları (20.1–20.5), sonra "sıradaki metin" kartı kodu (20.6, ayrı dal).
F. Vakit kalırsa: kuyruk 17 (ElevenLabs kodu, para harcatan deneme hariç), 18.1–18.2 (kapak yolu, salt okuma).
**Sabah ilk iş:** kuyruk 14 (sayım; 1 Ara'da kayıt 34 ve 35'in denemesi bitiyor).

**Durum (30 Kas 23:59, editör):** Mehmet (30 Kas 23:30): "hepsini yapacağız. metinleri yükleyelim … canlıya çıkmasın ama yükleyip metin taramalarını, çevirileri vs yapalım. tüm işleri yap sırayla." ElevenLabs sesleri ücretli plandan sonra.
- **A canlıda (30 Kas 23:35).** 31/31 satır yazıldı (30 TR, 5 EN açıklama, 3 ad), atlanan 0. Yedek `_Backup_LiveDescriptions_2026_11_30`, geri alma `LiveDescriptions_2026_11_30_REVERT.sql`.
- **C canlıda, kapalı (30 Kas 23:37).** 159 metin (155 + 4 kitap), 0 açık, 0 başlangıç, 159/159 adlı ve açıklamalı, 44 bölüm, 4 dizi (kapalı), 26 bölüm; sözlüğe 202 kelime. Okura açık metin sayısı değişmedi (287). Geri alma `ImportEylul2026_2026_11_30_REVERT.sql`.
- **B (yerel) bitti**, ayrıntı aşağıda kayıt aracı raporunda; kod PR #32'de (`b82c3ea`).
- **Çeviri taraması (Mehmet'in isteği), sürüyor:** önceki premium turlarıyla aynı hat (`~/DailyEnglish-kapak/ceviri-denetimi/elle/`), `tur06`.
  - 159 metin, 8.402 cümle, 93.459 kelime. Balonlar canlı sözlüğün yerel kopyasından (`de_olcum_1130`, 30 Kas 23:55) çıkarıldı. Boş balon 1.402.
  - Düzeltme 141 parça, 4 işçi; sonra kör kontrol, kabul ve ContextGlosses betiği. Canlıya yazmadan önce sayı ve örneklerle Mehmet'e sorulur.
- **21.3** döküm A'dan sonra yenilendi (30 Kas 23:55).
- **21.1 bitti:** 159 açıklamanın 154'ü sorunsuz. 5 bulgu var: 2'si sonu ele veriyor, 1 ad, 1 olgu, 1 Türkçe. Karar dil ekibinde. `raporlar/2026-12-01_aciklama_tutarliligi_editor.md`.
- **21.2:** `DescriptionEN` yalnız kitap ön izleme sayfasında, uygulama dilini profilden İngilizce seçen okura görünüyor (`book_preview_page.dart:515`); uygulama varsayılan Türkçe. Boşsa Türkçesi gösteriliyor. Canlıda 287 metnin 82'sinde EN açıklama var. Eylül'deki 81 İngilizce açıklamanın 80'i özetle aynı metin (katalog kayıtlarında özet ondan alındı). `DescriptionEN`'e yüklenmedi. Öneri: boş kalsın, İngilizce seçen az okur Türkçesini görür.
- **20.1–20.4** cevaplandı (`raporlar/2026-11-30_analitik_incelemesi.md`, "Editör cevapları"). 20.3 ve 20.5 GA / Play Console'dan okunacak; bu oturumda tarayıcı aracı yok. **20.6 iptal (editör kararı, Mehmet 1 Ara: "kararı sana bıraktım"):** atlanan kartın 87/87'si tanıtımdaki ölçüm sonucu ekranında. Orada ana düğme okuru zaten ilk metne götürüyor; ikinci bir öneri, tanıtımın sonunda okuru iki yöne çeker. Metin bitişinde atlanma 0, düzeltilecek bir şey yok. Ölçüde `placement_result` yüzeyi bundan sonra hariç tutulur.
- **17 kod hazır, commit edilemedi** (izin sınıflandırıcısı reddetti). Dal `feat/elevenlabs-path`, çalışma ağacı scratchpad'de (`de-ses`). İçerik:
  - önbellek metin ve sesle doğrulanıyor;
  - komşu cümle bağlamı;
  - model ayarı;
  - Google ve ElevenLabs için maliyet kaydı;
  - 1.899 test geçti.
  - Para harcatan deneme ücretli plandan sonra.
- **18.1** bitti (`raporlar/2026-12-03_kapaklar.md`). Paketteki tarifler Leonardo Phoenix için; ücretli planla ticari kullanım, şartlar satın almadan önce okunmalı. 18.2 sırada.
- **Not (düzeltildi 5 Ara):** premium tur04 (21.600 balon, `premium-tur04-1125`) ve tur05 (80, `journey-tur05-1122`) **30 Kas'tan beri canlıda**. Bu not eskimişti; bekleyen iş yok.


**Durum (1 Ara 10:00, editör):**
- **14** bitti: `raporlar/2026-12-01_sabah_sayimi.md`. Ödeyen 6, süren deneme 8, dün 23 yeni müşteri. Bugün 34 (yenileme kapalı) ve 35 (açık) bitiyor.
- **23** bitti: `raporlar/2026-12-01_alici_profili.md`. 16 abonelik kaydı; 9'u kayıttan sonraki ilk 15 dakikada. Android'den gelen 2 abonenin kanalı belirsiz; Instagram'dan gelen 108 Android müşteriden abone yok.
- **24** bitti: `raporlar/2026-12-01_metin_baglantisi.md`. Bugün metne doğrudan bağlantı yok. Bildirimin hikâye açan işlevi var; eklemek ~1,5 gün kod ve yeni derleme.
- **25** hazır, PR #33. Yol: sunucunun kapak klasörü, gerekçesi PR'da:
  - dosyalar 146 kapak, 832 px JPEG + WebP; Mill Road ve Boat Four dizi kapakları ayrıca;
  - betik `EylulCovers_2026_12_01.sql` 154 satır (144 metin + mini kitapların 10 bölümü) ve 4 dizi yazıyor; geri alma betiği hazır, yerelde provalı;
  - yan yana görüntü `raporlar/veri_2026-12-01_kapaklar/`;
  - **Bekleyen:** PR #33'ün birleşmesi (canlı yayın) için Mehmet'in "yap"ı. Sonra 154 adresin 200 kontrolü ve betik.
- **26** tablo bitti: `raporlar/2026-12-01_elevenlabs_plan.md`.
  - **Pro yıllık kampanyası bugün bitiyor.**
  - **26.6 yapılamadı:** canlıdaki `ELEVENLABS_API_KEY` anahtarın kendisi değil, kimliği ("API key ID used as API key"); sunucu bugün ElevenLabs ile üretim yapamıyor. Mehmet'in yeni `sk_` anahtarı gerekiyor.
  - **26.7** kodu 17'nin dalında: varsayılan ses George, ünlü ses pazarı sesleri reddediliyor. Testler çalışıyor.
- **Çeviri taraması tur06 (2 Ara 02:20):** 141 parçanın 43'ü bitti. Gece ağ kesintilerinde 26 parça, betik düzeltmesi sırasında 4 parça düştü; ana tur bitince kendiliğinden yeniden çalışacaklar. Ağ hatasında işçi artık 5 dakika bekleyip yeniden deniyor; bilgisayar uyumuyor (`caffeinate`).
- **Quiz toplamı düzeltmesi canlıda:** sunucu PR #34 birleşti (`2f547fc`, Mehmet'in sözü), yayın 2 Ara 02:37'de başarılı, sağlık kontrolü 200. Eski sonuçlar yeniden yazılmadı. Boşluk doldurma sorulmadığı hâlde toplama giriyordu ("4/5"); canlıda 126 quiz, 155 sonuç.
- **26.7 commit'li:** `feat/elevenlabs-path` `b7b4a7d`. Burt Reynolds varsayılandan çıktı, yerine George geldi; ünlü ses pazarındaki sesler istek atılmadan reddediliyor. 1.902 test geçti; 3'ü yalnız yük altında düştü, tek başına geçti.
- **Makinede disk doldu (11:00):** 228 GB'ın 166 MB'ı boştu, testler bu yüzden düştü. Editör yalnız kendi geçici çalışma ağaçlarını ve prova veritabanlarını sildi; şimdi 2,5 GB boş. Asıl yeri kaplayan bu oturum değil: ana klasör 84 GB (Library 33, Desktop 12). Mehmet'in yer açması gerekiyor, yoksa tarama yeniden durabilir.

**Durum (3 Ara 03:35, editör):**
- **tur06 canlıda** (3 Ara öğleden sonra, Mehmet'in sözüyle): 5.370 balon, çakışma 0. `raporlar/2026-12-03_tur06_ceviri.md`.
- **31, 29, 30 bitti**, 28 kısmen (Biten'de).
- **Yeni bulgular, Mehmet'e soruldu:**
  - aynı cihaz anahtarı 102 profilde ortak, eski hesabın "son hatırlatma"sı aktif okura gidiyor (sunucu düzeltmesi küçük);
  - yolculuk yolu okunmamış durağın üstünden yanıyor (istemci);
  - Android 37'ye deneme hatırlatması gitmedi;
  - haftalık özetin "kelime" sayısı 15 kat eksik.
- **Bugün sırada:** 14 sabah sayımı (32: 37'nin siparişi 21:00 sonrası; 33: 22'nin yenilemesi 15:00 sonrası), 28.3–28.4, 33 kodu, 32.5 teşhisi.

**Durum (2 Ara 15:40, editör):**
- **14 (2 Ara)** bitti: `raporlar/2026-12-02_sabah_sayimi.md`. **Ödeyen 7** (35 yıllık ücrete döndü), 34 ve 36 ücretsiz bitti, süren deneme 6 (bugün yeni: 42). Dün 14 yeni müşteri. Bu gece 37 (Android, yenileme açık), yarın 22'nin ilk aylık yenilemesi.
- **Çeviri taraması tur06:** düzeltme 141/141 bitti (2 Ara 13:31). 6.783 öneri; kör kontrol 85 parça, 4 işçi, 15:37'de başladı. Sonra kabul, betik ve çakışma ölçümü; canlıya yazmadan önce Mehmet'e sayı ve örnek.

### SABAH (1 Ara) · Mehmet, 30 Kas 23:06: satış kanalı ve alıcı profili
G. **Kuyruk 23: satın alanların profili (salt okuma).** Kuyruk 14'ten (sabah sayımı) hemen sonra. Tanım: `ortak/editor_gorevi_2026-11-30_alici_profili.md`. Çıktı: `raporlar/2026-12-01_alici_profili.md`. Canlıya yazma yok.

H. **Kuyruk 24 (salt okuma, kısa soru):** Uygulama belirli bir metni bir bağlantıyla açabiliyor mu (iOS universal link / Android app link / özel şema)? Varsa biçimi ve bir örnek; yoksa eklemek kabaca ne kadar iş. Neden: Instagram'da "yorumlara OKU yaz" çağrısında okura reeldeki metnin devamını doğrudan açan bir bağlantı vermek istiyoruz. Cevap `raporlar/2026-12-01_metin_baglantisi.md`.

I. **Kuyruk 25: Eylül kapaklarını yükle — ŞİMDİ, sıradaki ilk iş** · Mehmet, 1 Ara 02:29: "editöre iş ver kapakları yüklesin" · gerekçe `raporlar/2026-12-01_kapak_uretimi.md`
   > Bu söz kapakların canlıya yüklenmesi için onaydır: dosyaların R2'ye (ya da sunucunun kapak klasörüne) konması ve 146 metnin `ImageUrl` alanının güncellenmesi. Editör yazmadan önce yine tek satırla ne yapacağını söyler (kaç dosya, kaç satır, geri alma) ve devam eder. Metinler kapalı kalır (`IsActive` değişmez); yayın bu işte yok. Para harcatan çağrı ve silme bu onayın dışında.
   1. **Kaynak:** 146 kapak `~/DailyEnglish-kapak/eylul/secilen/<slug>.jpg` (1248×1704, JPEG). Ad = kayıt aracındaki slug.
   2. **Eşleme:** slug → canlıdaki metin kimliği (30 Kas 23:37 kapalı yüklemedeki 159 metin). 146/146 eşleşmeli; eşleşmeyeni yazma, listele. Kapağı olmaması doğru olanlar: yayına alınmayacak 5 metin, Big Questions 6, One Sitting 9 (ekip kararı bekliyor).
   3. **Yol:** 18.2 (R2 betiği) hazırsa R2; değilse önce 18.2'yi yalnız bu 146 kapak için bitir (mevcut 287 kapağın taşınması ayrı iş, bekleyebilir). R2 kurulamıyorsa sunucunun kendi klasörü (`/images/readingtexts/<slug>.jpg`) + yayın; o da "yap" satırıyla. Hangisi az iş ve geri alınabilir, sen seç, raporda gerekçesini yaz.
   4. **Yedek ve geri alma:** `ImageUrl` için `_Backup_EylulCovers_2026_12_01` ve `EylulCovers_2026_12_01_REVERT.sql`. Yüklemeden sonra 146 adresin her biri HTTP 200 dönüyor mu, kontrol et.
   5. **Görüntü:** uygulamada (kapalı metinleri gösteren yerel/yönetici görünüm) rafın ekran görüntüsü, mevcut kapaklarla yan yana, `raporlar/veri_2026-12-01_kapaklar/` altına. Dieter ve Don buna bakıp "zayıf" listesindeki 15 kapaktan hangilerinin yeniden üretileceğini seçecek.
   6. **Dizi kapakları (Dieter'in seçimi, bölüm kapaklarının paletinden):** `tools/cover-generator/` ile yazılı kapak, ücretsiz.
      - *Shelter: Mill Road* — adaçayı yeşili + krem zemin, tek vurgu koyu yeşil; motif: ince kafes ızgarası çizgileri.
      - *Boat Four* — soğuk sabah mavisi + tebeşir beyazı, tek vurgu sinyal kırmızısı; motif: yatay su çizgileri ve tek kürek.
      Diziler kapalı kalır; kapak adresini dizi kaydına yaz.
   7. Bitince Biten'e: kaç dosya, kaç satır, hangi yol, geri alma dosyası, ekran görüntüsü yolu.

J. **Kuyruk 26: ElevenLabs plan ve fiyat tablosu (salt okuma, para harcatmaz; 25'ten sonra)** · Mehmet, 1 Ara 02:47: "kuyruğa ekle. editör işleri yapsın. ona göre hangi planı alacağımıza karar veririz." · çıktı `raporlar/2026-12-01_elevenlabs_plan.md`
   > Hiçbir şey satın alma, plan değiştirme, deneme üretimi yapma. Giriş ekranı çıkarsa şifre girme; Mehmet'ten oturum açmasını iste ve diğer işlere geç.
   1. **Kaynak:** elevenlabs.io fiyat sayfaları (`/pricing`, `/pricing/api`) ve Mehmet'in hesabındaki abonelik/ödeme ekranı (oturum açıksa). Her rakamın yanına sayfa adresi ve okunduğu saat.
   2. **Tablo, plan başına** (Free, Starter, Creator, Pro, Scale, Business; kullandıkça öde ayrı satır): aylık ve yıllık ücret · aylık kredi · krediyle kaç karakter (v3 / Multilingual v2 / Flash ayrı; sayfalar kredi ve karakteri farklı yazıyor, farkı açıkla) · kredi bitince aşan kullanım fiyatı (1.000 karakter, model başına) · ticari lisans var mı · API erişimi, hız sınırı, eşzamanlı istek · kullanılmayan kredi devrediyor mu · ay ortası yükseltme/düşürme ve iptal nasıl işliyor.
   3. **Belirsiz üç soru, kaynakla cevapla:** (a) ücretsiz hesapta kredi yükleyerek kullandıkça ödeme ticari lisans veriyor mu; (b) fiyat sayfasında 0,08 $ ile 0,10 $ (v3/v2) ve 0,04 $ ile 0,05 $ (Flash) farkı neden (plan kademesi mi, sayfa sürümü mü); (c) bizim kullanacağımız model (17'deki ayar) hangisi ve fiyatı.
   4. **Hesap:** üç senaryo × her uygun plan, toplam dolar:
      - A: yalnız Eylül paketi, ~505 bin karakter;
      - B: Eylül + canlı 287 metin, ~2,76 milyon karakter (tek ayda);
      - C: sonraki aylar, ayda ~50 bin karakter (yeni metin ve düzeltme).
      Yeniden üretim payını %15 ekle, ayrı sütunda göster. Karakter sayıları envanterden (`2026-11-27_uc_cephe_envanter.md`); gerekiyorsa seslendirilecek metnin kesin karakterini veritabanından say ve yaz.
   5. Raporun başına tek satır: her senaryoda en ucuz yol ve tutarı. Plan seçimi ekipte, ödeme onayı Mehmet'te.
   6. **Bağlam ücret ölçümü — ONAYLI** (Mehmet, 1 Ara 09:03: "bağlamın ücrete girip girmediğini kısa ölçümle yap, izin verdim"). Sınır: toplam en çok 1.000 karakter, tanımlı anahtarla; plan alma, ses denemesi bu onayın dışında. Adımlar: sayaç → aynı cümle bağlamsız → bağlam metinli (`previous_text`/`next_text`) → istek bağlamalı (`previous_request_ids`) → sayaç. Sonucu tabloya yaz; senaryoların karakter sütunu buna göre (bağlam ücretliyse ~493 bin → ~1,5 milyon).
   7. **Ekip kararları (1 Ara 03:00, editörün sorularına):**
      - **Burt Reynolds kullanılmaz, lisans başvurusu yapılmaz.** Iconic Marketplace sesi; ticari kullanım hak sahibinin ayrı onayı ve ücretiyle (plan bu hakkı vermiyor). Canlıda bu sesle klip yok (canlıdaki ElevenLabs klipleri yalnız 161 George ve 120 Daniel). Kod işi, 17'nin dalında: varsayılan ses kadrodaki bir sese çevrilsin (geçici olarak George, çünkü canlıda zaten kullanılıyor; kesin varsayılan dinleme denemesinden sonra). Iconic Marketplace'te listelenen hiçbir ses kadroya girmez; ses seçimine bunu engelleyen bir denetim ekle.
      - **Aksan ilkesi kabul:** varsayılan genel Amerikan; İngiltere'de geçen metinlerde İngiliz; B2 altında yöresel ağız yok; bir dizi baştan sona tek ses; kadro en çok 6 ses. Aday tablosu dinleme denemesine aynen girer; aksan etiketlerini ses kütüphanesinden doğrula, yanlış olanı raporda düzelt.
      - Dinleme denemesi (15 ses × ~400 karakter) plan alındıktan sonra; seçim Mehmet'in kulağında.

K. **Kuyruk 27: ElevenLabs yolunun son kod işleri (17'nin dalı `feat/elevenlabs-path`; kod işi, 30 Kas onayı kapsamında)** · gerekçe `raporlar/2026-12-02_elevenlabs_arastirma.md` bölüm 7
   1. **Maliyet kaydı:** `text.Length` yerine cevaptaki `character-cost` başlığını kaydet (yoksa `text.Length`, günlüğe uyarı). Bağlam ücretliyse doğru sayı bu.
   2. **Seed:** metin başına sabit seed (ör. metin kimliğinden türet), isteğe `seed` alanı. Aynı metin yeniden üretilince ton yakın kalsın.
   3. **Bağlam uzunluğu ayarı:** `ElevenLabs:ContextChars` (varsayılan: cümlenin tamamı). Ölçümde bağlam ücretli çıkarsa ~150'ye indirilecek; kod değişmeden ayarla.
   4. **İstek kimlikleri (isteğe bağlı):** toplu üretimde aynı metnin son 3 `request-id`'si `previous_request_ids` olarak; tek cümle düzeltmede gönderme (kimlik 2 saatte geçersiz).
   5. **Hız:** `voice_settings.speed` ayarla verilebilsin (seviye başına); varsayılan 1,0. Değeri dinleme denemesi belirler.
   6. **Model:** kod değişmez; denemede `eleven_v4` ve `eleven_multilingual_v2` ayarla karşılaştırılacak (ikisi de bağlamı destekliyor, v3 desteklemiyor).
   7. Her madde için test; dal birleştirilmez, sunucu yayını yok. Bitince Biten'e commit kimliği.
   **Anahtar gelince (26.6 onayı, ≤1.000 karakter):** aynı cümle bağlamsız / bağlam metinli / istek kimlikli, her birinin `character-cost` başlığı + hesabın sayacı önce ve sonra. Sonuç `raporlar/2026-12-01_elevenlabs_plan.md` bölüm 6'ya.

L. *Kısmen (3 Ara): 1 ve 2 bitti, 3–4 sırada; `raporlar/2026-12-02_bildirim_ve_ekranlar.md`.* **Kuyruk 28: "Son hatırlatmamız" bildirimi ve üç ekran (salt okuma; 2 Ara)** · Mehmet, 2 Ara 17:35: "Geçen bana bir bildirim geldi: kitap ismi, 5 dakika ve canın isterse gel. Bu nasıl bir davet, ne amaçlıyor?" + yolculuk, ana sayfa, kariyer ekran görüntüleri
   1. **Bildirim:** Mehmet'in hesabına giden son 14 günün bildirim kayıtları (anahtar E1…E14, saat, hikâye). "Canın isteyince" geçen iki metin E10 ("İlk hikâyen …; bundan sonra yazmayacağız") ve E14 ("Bundan sonra seni dürtmeyeceğiz …"). Hangisi gitti, hangi koşul tetikledi (son okuma tarihi, ilk hikâye bitmiş mi)? Mehmet uygulamayı kullanıyorsa koşul yanlış mı çalışıyor, kodla birlikte yaz. Ayrıca E10 ve E14 bugüne kadar kaç kişiye gitti, kaçı 7 gün içinde uygulamayı açtı.
   2. **Yolculuk (Başlangıç 1/4):** 1. durak Eiffel "sıradaki", 2. durak The Cat Knows the Time okundu işaretli. Yol 1. duraktan 2.ye dolu çiziliyor (`litSegments = doneCount`), okunmamış durağın ötesi yanmış görünüyor. Sırasız okumada yol ve ilerleme çubuğu nasıl davranıyor, koddan ve ekrandan doğrula.
   3. **Ana sayfa:** 0 günlük seri, ama bir hikâye okunmuş; seri ne zaman sayılıyor? "Başka hikâyeler"de A2 okura ilk kart 92 dakikalık B1 kitap (Around the World): sıralama kuralı ne? "Bugünün işi" alt çubuğun altında kalıyor mu?
   4. **Kariyer:** "Aydın'a yaklaşık 89 günlük okuma kaldı" ve %57 aynı ekranda; yeni bir okur için bu iki sayı nereden hesaplanıyor? Üstte dağ biçimi düz bir çizgiyle kesiliyor ve "Efsane" etiketi başlığın altına giriyor (ekran görüntüsü).
   Sonuç `raporlar/2026-12-02_bildirim_ve_ekranlar.md`; Don ve Dieter okur, Sean bildirim metnini yeniden yazar (Mehmet'e önce/sonra).

M. *Bitti (3 Ara), Biten'de.* **Kuyruk 29: Deneme iptalleri ne zaman ve iptalden sonra ne oluyor (salt okuma; 2 Ara)** · Mehmet, 2 Ara 19:14: "Deneme alanlar birer birer denemeyi kapatıyorlar. Bu bende uygulamanın onları mutlu etmediği hissi oluşturdu."
   1. Bugüne kadar açılan her deneme (iOS ve Android, yalnız `customer`): deneme başlangıcı → yenilemenin kapandığı an (App Store sunucu bildirimi `DID_CHANGE_RENEWAL_STATUS` / Play `SUBSCRIPTION_CANCELED` ya da kayıttaki değişiklik saati). **Aradaki süre** (dakika/saat/gün) tablo.
   2. Kapatmadan önce ve sonra: bitirilen hikâye, okuma günü, son açılış. Kapattıktan sonra uygulamayı kullanmaya devam ediyor mu?
   3. Deneme kayıttan kaç dakika sonra açıldı, öncesinde hikâye bitirmiş mi (23'teki tabloyla birleştir).
   4. Deneme başlarken "bitmeden hatırlatacağız" sözü ekranda görünüyor mu (`trialReminderOn` metni hangi ekranda, kodla) ve D1–D4 hatırlatması kaç kişiye gitti.
   5. App Store Connect > Abonelikler'de deneme iptal sayıları (oturum açıksa); yoksa yalnız veritabanı.
   Sonuç `raporlar/2026-12-02_deneme_iptalleri.md`. Kişisel bilgi yok, kayıt numarasıyla.

N. *Bitti (3 Ara, ekran görüntüsü hariç), Biten'de.* **Kuyruk 30: Haftalık ilerleme, bugünkü durum (salt okuma; 2 Ara)** · Mehmet, 2 Ara 19:14: "Onlara haftalık ilerleme gösterelim. İlerleme hissi edinsinler. Somutlaştıralım ilerlemeyi."
   - Kodda haftalık özet sayfası var (`/weekly-summary`, `GamificationController.GetWeeklySummary`: dakika, quiz, kelime, aktif gün, seri, yol yüzdesi). Ama yalnız 7 günlük seride bir kez çıkan bildirimle açılıyor; sunucudan `weekly_summary` bildirimi gönderen kod yok. 
   1. Son 30 günde bu sayfayı kaç kişi açtı?
   2. Sunucu bir okur için haftada şunları doğru sayabiliyor mu: okunan İngilizce kelime, bitirilen hikâye, deftere eklenen kelime, okuma günü, geçen haftayla fark? Hangileri hazır, hangileri yeni sorgu ister?
   3. Ekran görüntüsü: haftalık özet sayfası, bugünkü hâliyle.
   Tasarım ve metin ekipte (Don, Dieter, Paul); kod bu cevaplardan sonra.

O. ~~**Kuyruk 31: Kör testin ikinci turuna v4 ve diyalog~~ *Bitti (3 Ara), Biten'de.* (ücretsiz katman, kod yok; 3 Ara)** · gerekçe `raporlar/2026-12-03_seslendirme_karar_notu.md` "Ekibin cevabı"
   1. Test sayfasına dördüncü seçenek: **Eric `eleven_v4` tek parça** (Sahra ve Treasure Island paragrafları; bağlam yok, tek istek). v4 zaman damgası kayması v2/v3'teki gibi ölçülsün.
   2. Üçüncü paragraf: diyalog ağırlıklı, Mill Road ya da Boat Four bölümünden 6–8 cümle; dört seçenekle.
   3. Mehmet'e yeni bağlantı. Mehmet'in 3 Ara cevabı geçerli kalır, yeni paragraf ve seçenekler eklenir.
   4. Toplam ≤4.000 karakter, ücretsiz katman; dosyalar yalnız test için.
   Sıra: 28–30'dan önce yapılabilir (salt deneme), sunucu kodu yok.

P. **Kuyruk 32: Kayıt 37'nin yenilemesi (salt okuma; 3 Ara, yarınki sabah sayımına ekle)** · Mehmet, 3 Ara 00:34: "37 numaralı hem denemede hem yenileme açık hem de denemeden ödemeye dönmedi görünüyor."
   - Play Console (3 Ara 00:40): yenileme siparişi `GPA.3335-2515-0619-94603..0`, 2 Ara 20:46 UTC, 999,99 TL, durum **Beklemede**. Google ödemeyi henüz alamadı; Play'in 24 saatlik sessiz ödemesiz süresi içinde.
   1. 3 Ara 21:00'den sonra sipariş durumu (İşlendi / İptal) ve abonelik durumu (`subscriptionsv2.get`: ACTIVE, IN_GRACE_PERIOD, ON_HOLD, EXPIRED).
   2. Bizim sunucu bu sırada 37'yi ne sayıyor? "Deneme" olarak kalması bekleme durumunu gösteremediğimizden mi? RTDN geldi mi (`SUBSCRIPTION_RENEWED` / `SUBSCRIPTION_IN_GRACE_PERIOD` / `SUBSCRIPTION_ON_HOLD`), kaydı nasıl güncelledi?
   3. Play Console'da bu ürünün ödemesiz süre (grace) ve hesap askıya alma (account hold) ayarı ne?
   4. Önceki Android deneme dönüşü var mı? (28 doğrudan yıllıktı.) Varsa onlarda yenileme siparişi nasıl sonuçlandı?
   5. **ÖNCELİKLİ (kod, panel incelemesi bölüm 1):** panelde 37 "Deneme ödemeye dönmedi", erişim **Yok**. Play'de yenileme beklemedeyken (sessiz 24 saat, ödemesiz süre) erişim sürmeli. Android'de bitişi geçmiş ama yenilemesi açık abonelik, Google'ın son durumu gelene kadar erişimli ve "Ödeme bekleniyor" sayılsın; iOS'ta faturalama yeniden denemesi ve ödemesiz süre için aynı kural. 37'nin erişimini canlıda düzeltmek "yap" ister; önce teşhis ve Mehmet'e tek satır.

Q. **Kuyruk 33: Yönetim paneli, Abonelikler ve Kullanıcılar (kod, ayrı dal; yayın "yap" ile; 3 Ara)** · Mehmet, 3 Ara 00:39 ve 00:43 · gerekçe ve tam liste `raporlar/2026-12-03_admin_panel_inceleme.md`
   > Düzeltme: canlı Abonelikler sayfasında "Son abonelik olayları" (14 gün) zaten var; önceki "olay geçmişi yok" tespiti yanlıştı.
   1. **Bu hafta:**
      - 2.1 "Önümüzdeki 7 gün" yenilemeler kutusu.
      - 2.4 tek durum sütunu: "Ödeme bekleniyor" dahil.
      - 2.3 yanlış "Ücretli" etiketi (36).
      - 3.1 satırdaki hesap türü seçicisi ayrıntıya taşınsın, onaylı.
      - 4: adresteki `?token=` yerine oturum çerezi.
   2. **Sonra:** 2.2 gelir · 2.5 Türkçe · 2.6 süzgeç varsayılanı · 2.7–2.9 · 3.2–3.8.
   3. Önce yerelde ekran görüntüsü, sonra Mehmet'e "yap".
   **Salt okuma, bugün:** 22'nin dönemi 3 Ara 14:41'de bitiyor. 15:00'ten sonra `DID_RENEW` / `DID_FAIL_TO_RENEW` geldi mi, kayıt yeni bitişe geçti mi, Slack'e düştü mü; Mehmet'e tek satır.

R. **ŞİMDİ, plan alındı (Mehmet, 3 Ara 15:44: "ödeme yapıldı"; ElevenAPI Creator, aylık, ilk ay 11 $, yenileme 3 Oca).** **Kuyruk 34: Üretim modelinin seçimi, tam v4 ve v4 turbo (plan alınınca; ilk ücretli iş)** · gerekçe ve ölçütler `raporlar/2026-12-03_seslendirme_karar_notu.md` "İlke ve eleme" · Mehmet, 3 Ara 01:52: "Teknik olarak yapamayacak ya da kötü deneyim verecekler varsa onları sil … en iyisi olmalıyız."
   0. **Önce ölçüm:** ilk API isteğinden önce ve sonra Developers > Analytics'te harcanan tutar; 1.000 karakter v4 turbo ~0,04 $, v4 ~0,08 $ olmalı. Farklıysa dur, Mehmet'e yaz. Web arayüzünde (Studio) hiçbir şey üretme; havuz ortak ve web 2,3 kat pahalı. Otomatik bakiye yükleme (Auto Top Up) kapalı kalsın.
   1. **Teknik sınav:** beş paragraf × iki model, tek parça. Her cümle sınırı: kesim sessizlikte mi, zaman damgası kayması (sn), hizalama sonrası kelime vurgusu, cümle sonu bozuk ses, konuşma tanıma hatası. Tablo; bir sınırda bile kesilemeyen model elenir.
   2. **Kör dinleme sayfası:** teknik sınavı geçenlerle Tom Sawyer, Peter Pan, Sahra; hız eşit; Mehmet'e bağlantı.
   3. v3 ve v2 elendi; sayfaya konmaz.
   4. Harcama ≤5.000 karakter; dosyalar yalnız sınav için.
   Sonra: kazanan modelle parti 1 (20 A1 metni), toplantı kararı 5'teki kod sırasıyla.

S. *Teşhis bitti (3 Ara 15:00), Biten'de; düzeltme canlıda (PR #35, `628d2fc`); güvenlik ağı kuyruk 36.* **Kuyruk 35: ACİL, Apple bildirimleri işlenemiyor (salt okuma + teşhis; düzeltme "yap" ile; 3 Ara 11:30)** · Mehmet'in Slack'e düşen hatası, 3 Ara sabahı, üç kez:
   `AUDIT: Webhook processing failed - Platform: "Apple", Type: "SUBSCRIBED", ID: "31d85237-8d07-4171-b3ab-4007ef59f27d" | "016a2851-685a-40b3-a0e5-e7200ac90225" | "08f2e30e-9415-44cc-bef5-c730b2c087d9", Error: null`
   1. **Ne zaman ve hangi abonelik:** üç bildirimin gelme saati, ortam (Production/Sandbox), `originalTransactionId`, `appAccountToken`. Hangi kayıtla eşleşiyor ya da eşleşemiyor? Sandbox/TestFlight ise yalnız gürültü mü?
   2. **Neden "Error: null":** işleyici hata mesajı olmadan başarısız dönüyor. Hangi dalda? Kullanıcı ya da abonelik bulunamadı, imza, çift kayıt, eksik alan? Kodla ve günlükle (Railway logları) yaz.
   3. **Zarar var mı:** bu üç kişinin aboneliği veritabanında doğru mu (uygulamadan gelen makbuz doğrulamasıyla kaydedilmiş olabilir)? Erişimleri açık mı?
   4. **Başka türler de düşüyor mu:** son 7 günde Apple ve Google bildirimlerinin tür başına işlenen/başarısız sayısı. Özellikle `DID_RENEW` ve `DID_FAIL_TO_RENEW`: **22'nin bugün 14:41'deki ilk aylık yenilemesi bu yoldan kaydedilecek.** Yenileme de düşerse 22 ödediği hâlde erişimini kaybeder; 14:41'den önce bak.
   5. **Mehmet'e tek satır:** ne oldu, kimi etkiliyor, düzeltme ne (kod + test; canlıya yayın "yap" ile). Hata mesajı da düzeltilsin (`Error: null` yerine neden).
   **Sıra: kuyruğun en başı, 32'den (37) bile önce.** İkisi aynı kökten olabilir: mağaza bildirimi işlenemiyor.

T. **Kuyruk 36: Makbuzu hiç gelmeyen satın alma için güvenlik ağı (kod, ayrı dal; yayın "yap" ile; 3 Ara)** · Mehmet, 3 Ara: "güvenlik ağını kuyruğa al" · gerekçe `raporlar/2026-12-03_apple_bildirim_hatasi.md` bölüm 3 ve 5
   - **Sorun:** abonelik kaydını yalnız uygulamanın makbuz çağrısı açıyor. Uygulama satın almadan hemen sonra kapanır ya da ağ koparsa kayıt hiç açılmaz ve okur ödediği hâlde erişimsiz kalır. Apple'ın ilk satın alma bildirimi (PR #35'ten sonra) bunu yalnız not ediyor. Bugüne kadar 17/17 satın almada makbuz geldi; risk gerçekleşmedi.
   1. İlk satın alma bildirimi (`SUBSCRIBED` / `INITIAL_BUY`) geldiğinde kayıt yoksa bekleyen iş olarak sakla: `originalTransactionId`, `appAccountToken`, ürün, bitiş, ortam, geliş saati.
   2. 10 dakika sonra kayıt hâlâ yoksa:
      - **(a)** `appAccountToken` bir kullanıcıyla eşleşiyorsa kaydı bildirimdeki işlemle aç. Makbuz çağrısıyla aynı alanlar, aynı geçmiş satırı (`Purchased` ya da `TrialStarted`). `OriginalTransactionId` tekil, makbuz geç gelirse çift kayıt olmaz.
      - **(b)** eşleşmiyorsa Slack #hatalar'a gerçek uyarı (kayıt numarası yok; işlem kimliğinin son 6 hanesi ve ürün).
   3. Google için aynı soru: satın alma bildirimi (4) kayıtsız gelirse ne oluyor? Bugün "unknown subscription" deyip düşüyor. Hesap kimliği (`obfuscatedExternalAccountId`) uygulamada satın almaya gömülüyor mu, koddan bak; gömülüyorsa aynı yol.
   4. Testler: makbuz önce gelir / bildirim önce gelir / makbuz hiç gelmez / hesap kimliği eşleşmez / Sandbox bildirimi. Sandbox bildirimi Production kaydı açmaz.
   5. Sabah sayımına satır: "kaydı bildirimden açılan satın alma" (0 olmalı; 0 değilse makbuz yolu bozuk demektir).
   Sıra: PR #35 birleşti (3 Ara 15:19), sıradaki kod işi; 32.5'ten (37 erişimi) önce.
   **Durum (3 Ara 16:30, editör):** 1, 2, 4 ve 5 kodda; dal `fix/purchase-safety-net` (`origin/master` 628d2fc'den), commit edilmedi, Mehmet'in sözünü bekliyor.
   - Yeni tablo ve migration yok: bekleyen satın alma `AuditLogs`'a `FirstPurchaseAwaitingReceipt` olarak yazılıyor.
   - `PurchaseSafetyNetJob` 5 dakikada bir çalışıyor. 10 dakikası dolmuş ve kaydı olmayan satın almayı `appAccountToken` ile eşleşen hesaba açıyor; açınca `FirstPurchaseRecoveredFromNotice` yazıp #hatalar'a uyarı düşüyor. Eşleşmeyen, süresi dolmuş ya da başka hesaba ait olan için `FirstPurchaseUnresolved` yazıp yine uyarı düşüyor. Her satın alma bir kez karara bağlanıyor.
   - Ortam bildirimden yazılıyor (Sandbox kaydı Sandbox kalır). Hesap türü makbuz yolundaki gibi güncelleniyor (`OnPurchaseAsync`).
   - Testler: 10 yeni, bütün takım 1.904 geçti, 3 atlandı.
   - Sabah sayımı sorgusuna satır eklendi (0 olmalı).
   - **3 (Google):** uygulama Android'de de hesap kimliğini gömüyor (`applicationUserName` → `obfuscatedExternalAccountId`). Ama Google bildirimi yalnız satın alma anahtarını taşıyor; kimliği almak için sunucunun Play API'sine (`subscriptionsv2.get`) sorması gerekiyor. Ayrı iş, yapılmadı.

T2. **Kuyruk 40: 3 Ara akşam #hatalar (Mehmet, 23:31: "hataları kontrol edelim")** · tanı `raporlar/2026-12-03_hatalar_aksam.md`
   1. **Google "Type 4" (SUBSCRIPTION_PURCHASED), 20:42, ID 22703349830516789:** Apple'daki yarışın Google eşi. Bildirim makbuzdan 1 dk önce geldi (kayıt 46, 20:43); `WebhooksController.HandleGooglePurchaseAsync` (satır 437–444) abonelik bulunamayınca `false` döndürüyor ve Slack'e hata düşüyor. Kayıt 46'nın erişimi var, kullanıcıya zarar yok. **İş:** PR #35'in mantığını Google'a uygula (yalnız tip 4 ve abonelik yoksa: hata değil "makbuz bekleniyor" bilgi satırı; 1, 2, 7 tiplerinde bilinmeyen abonelik hata kalsın). Aynı dala ya da yeni dala, testli; yayın "yap" ile. 36'daki güvenlik ağı Google için `obfuscatedExternalAccountId` gerektiriyor (S.3'teki not).
   2. **Antiforgery "key … not found in the key ring", 22:36:** Data Protection anahtarları kalıcı değil (`Program.cs`'te `AddDataProtection` yok; konteyner yeniden başlayınca anahtarlar kayboluyor). Eski çerezle gelen bir tarayıcı web sayfası açınca loglanıyor; istek düşmüyor (`GetCookieTokenDoesNotThrow`). Uygulama kullanıcılarının oturumu etkilenmez (OpenIddict sabit sertifikayla imzalıyor). **İş (düşük öncelik):** anahtarları kalıcı yere yaz (`PersistKeysToDbContext` ya da konteynere kalıcı birim) ve uygulama adını sabitle (`SetApplicationName`). Önce 22:36'da sunucu yeniden başladı mı, logdan bak.
   3. Apple SUBSCRIBED 11:26 (kayıt 45): bilinen yarış, PR #35 bekliyor.

T3. **Kuyruk 41: Instagram edinme ölçümü (Mehmet, 3 Ara 23:39 rapor isteği; ekip kararı)** · gerekçe `raporlar/2026-12-04_instagram_edinme_raporu.md` bölüm 5 ve 7
   1. App Store bağlantısına `pt=` (sağlayıcı kodu, App Store Connect → Campaigns) ekle; `/indir` iOS'ta `pt` + `ct` taşısın. Yayın "yap" ile.
   2. `/indir` tıklamasını sunucuda say (kaynak, kampanya, platform; kişisel veri yok). Admin Analitik'te gün gün göster.
   3. İçerik türüne göre kampanya adları: `bio`, `story`, `reel-<kısa ad>`; Mehmet'e kopyalanabilir bağlantı listesi.
   4. Salt okuma: tanıtımı bitirmeyen %28 hangi adımda çıkıyor (`onboarding_step`); ses dinleyen kişi sayısı ve kullanıcı başına bitirilen metin (son 30 gün); "sıradaki metin" kartı düzeltmesi canlıda mı; ödeme ekranı ilk metin bitmeden kaç kişide açılıyor.
   5. **Onboarding ölçümünü doğrula (öncelikli, salt okuma):**
      - Aynı kişiyi izleyen huni: son 30 günde ilk kez açan cihaz ya da kurulum başına onboarding'e başladı mı, hangi son ekranda kaldı, bitirdi mi.
      - Sürüme göre ayrı.
      - Hesap açılış yolu ayrı: plan sonu, seviye ölçümü, giriş ekranı.
      - Kimliksiz ekran sayacı neden tutarsız: 1. ekran 214, 14. ekran 254; toplam da hesapların yarısı.
      - `onboarding_completed` olayı olmayan 125 hesap neyi temsil ediyor.
      - Çıktı: gerçek bitirme oranı ve en çok bırakılan ekran. Rapor `2026-12-04_instagram_edinme_raporu.md`'nin "Düzeltme" bölümüne eklenir.

T4. **Kuyruk 42: Instagram geçiş testi için uygulama ekran görüntüleri (Instagram ekibi, 4 Ara; yayın yok, salt okuma)** · ayrıntı `inanmehmett/gunluk-ingilizce-ekip` → `icerik/2026-12-07_uygulama_gecis_testi/PAKET.md`
   iOS simülatörde (ya da test hesabıyla), canlı metinler, 1290×2796 PNG:
   1. Kitaplıkta "İki Bardak Çay" (916) kartı.
   2. 916'nın okuma ekranı: ilk ekran; sayfa "He has a blue bucket." satırını gösterecek kadar kaydırılmış; "Two glasses this time." satırını gösteren ekran.
   3. "stairs" ve "bucket" kelimelerine dokununca açılan anlam kutusu (ne yazıyorsa o).
   4. "Her Sabah Aynı Tilki" (1083), "Kapıdaki Kedi", "Yağmur ve Bir Şemsiye" okuma ekranlarının ilk ekranı.
   5. Bonus: aynı akışın 20 sn'lik ekran kaydı (ses kapalı).
   Dosyaları Instagram deposuna yükle: `icerik/2026-12-07_uygulama_gecis_testi/ekran/`. Test hesabı ya da misafir hesap; kişisel veri görünmesin.

T5. **Kuyruk 43: Cümle sesi sonları (Mehmet, 4 Ara 21:39; doğrulama 4 Ara gece, `raporlar/2026-12-04_ses_dogrulama_eyfel.md`) — ÖNCELİKLİ**
   **Doğrulanan:**
   - 1037 Eyfel ElevenLabs değil, Google Algieba (17/17).
   - 3 Google klibi ses sürerken bitiyor: 8, 12, 15 (son düzey −35, −16, −16 dB).
   - "A tall antenna was useful." (10) yalnız ~10 ms kuyrukla bitiyor; sonraki geçiş ~0,36 sn.
   - ElevenLabs 1150'nin ilk 12 klibinde kesik yok. Bir sınır (8→9) ~0,35 sn.
   **Eski 43'teki "ElevenLabs kesim kuralını değiştir" adımı askıda;** veri desteklemiyor.
   1. **Google klipleri taraması (salt okuma):** canlıdaki tüm Google kliplerinde son 10 ms düzeyi ve son sessizlik. "Ses sürerken bitiyor" (son düzey −40 dB'den yüksek) olanların metin ve cümle listesi; önce başlangıç paketi ve yolculuk durakları. Tablo, sayı.
   2. **ElevenLabs 8 metin (295 klip), ölçüm:** cümle arası toplam (uygulamanın arası koddan doğrulanarak), 3 Ara standardının dışında kalan sınırlar. Kesim kuralı değiştirilmez; yalnız dışarıda kalan sınırlar `son_hal.py` ile düzeltilir. Önce/sonra dinleme sayfası Mehmet'e.
   3. **1037 (A2'nin ilk metni) için seçenek:**
      - (a) ElevenLabs'te 8 metnin yöntemiyle yeniden üretim: ~900 karakter, ~400 kredi; para harcar, **Mehmet'in "yap"ı ile**; ses ve model ekip tablosundaki A2 kararına göre;
      - (b) Google kliplerinin sonuna kuyruk eklemek, kesik 3 klibi Google'da yeniden üretmek.
      - Ekip önerisi (a): ilk metin, ilk izlenim. Yayından önce Mehmet dinler.
   Rapor: `raporlar/2026-12-05_ses_kesim_ve_aralar.md`.

T6. **Kuyruk 44: Biten denemeler ve panel tutarlılığı (haftalık toplantı, 9 Ara; salt okuma; ÖNCELİKLİ, 10 Ara)** · `raporlar/2026-12-09_haftalik_toplanti.md` karar 2, 3
   1. Kayıt 54 ve 57: "denemede yenilemeyi kapattı" olayı var (6 Ara 21:20, 8 Ara 02:05), panel "Otomatik yenileme: Açık" gösteriyor. App Store Server API'den gerçek durum; panel yanlışsa neden (olay sırası mı, durum güncellemesi mi) ve düzeltme işi.
   2. Deneme bitiş hatırlatması: son 30 günde biten her deneme için hatırlatma bildirimi gitti mi (kod yolu ve gönderim kaydı). 9–14 Ara'da biten 12 deneme (42–49, 52, 54, 55, 57) için gönderim listesi.
   3. 15 Ara sabahı: 12 denemenin sonucu (ücrete dönen, bitmiş, iptal), tablo.

T7. **Kuyruk 45: Tutunma teşhisi ölçümleri (teşhis toplantısı, 9 Ara; salt okuma, 45.6 hariç; ÖNCELİKLİ, 11 Ara)** · `raporlar/2026-12-09_tutunma_teshis_toplantisi.md`
   Dönem 9 Kas – 8 Ara, müşteri hesapları, platforma göre ayrı.
   1. **Bitirme:** ilk açılan metin başına (özellikle yolculukların 1. durakları: A1, A2 1037, B1 1032) başlayan, bitiren, oran; seviyeye göre. Bırakanın kaldığı sayfa (son `reading_active` sayfası ÷ toplam sayfa) dağılımı.
   2. **İlk gün bitirme ve dönüş:** hesabın ilk yerel gününde en az bir metin bitiren ile bitirmeyenin 1. gün ve 7. gün dönüşü. Toplantının ana sorusu.
   3. **Bildirim:**
      - `UserProfiles.OsNotificationPermission` dağılımı (izin var / yok / bilinmiyor), platforma göre;
      - 2 Ara'da bulunan paylaşılan bildirim adresi hatası (44 adres / 102 hesap; `FcmPushNotificationService.SaveTokenAsync` 59–70) düzeldi mi; açıksa etkilenen hesap sayısı.
   4. **Ödeme ekranı → okuma:** onboarding tetiğiyle ödeme ekranını görüp kapatan kişilerin kaçı aynı oturumda okuma açtı, kaçı uygulamadan çıktı.
   5. **Kelime bakma:** metin başına kişi başı kelime bakışı, bitiren ile bırakan ayrı, seviyeye göre.
   6. **Kod (ayrı dal, test, yayın "yap" ile):** `retention/trial-conversion` 22/22 = %100 diyor; abonelik kayıtlarına göre biten 10 denemenin 4'ü ücrete döndü. Uç düzeltilsin.
   7. **Tasarım notu (kod yok):** bildirim tutma grubu. Tür başına hesapların %10'una gönderim yapılmaz, 24 saatte dönüş karşılaştırılır. İş tahmini.

T8. **Kuyruk 46: Seri, quiz, haftalık rapor, ödeme noktaları (9 Ara gece; 46.1–46.2 salt okuma, 11 Ara; 46.3–46.5 kod, ayrı dal + test, yayın "yap" ile)** · `raporlar/2026-12-09_seri_bildirim_ilerleme.md`
   1. **Doğrula:** (quiz seriyi ilerletiyor, `QuizController.cs:464`; Mehmet 02:49: kalsın.) Dondurma hakkı nasıl kazanılıyor, kaç tane birikiyor, kullanıcı nerede görüyor?
   2. **Başlangıç değerleri (müşteri hesapları, 11 Kas – bugün):**
      - en uzun seri (`LongestStreak`) dağılımı;
      - 2+ gün seri yapan yeni kullanıcı payı, haftalık kohortla;
      - `/weekly-summary` görüntüleyen kişi sayısı;
      - quiz çözen kişi sayısı ve bunların ertesi gün dönüşü.
   3. **Seri görünürlüğü (rapor 4.1):**
      - bitiş ekranında `streakDays > 1` şartı kalksın; ilk okumada "1. gün" ve 7 günlük şerit görünsün (`chapter_finish_view.dart:295`);
      - ana sayfa başlığında 7 günlük şerit;
      - 3. ve 7. gün kutlama ekranı.
      - Dondurma hakkı satırı bu sürümde yok.
      - Metinler `ortak/uygulamanin_sesi.md`'ye uyar; Dieter'in yerleşim notu rapordadır.
   4. **Haftalık rapor ve ilerleme görseli (4.3; Mehmet: "görsel destek çok iyi olur"):** 7 günlük şerit, hafta hafta okunan hikâye çubukları, yolculuk durak çizgisi; Dieter'in yerleşimiyle. pazar 19:00 yerel saatte, o hafta en az 1 aktif günü olana tek bildirim. Ana sayfada pazar ve pazartesi "Haftan hazır" kartı. Umut satırı kişinin gerçek planına göre hesaplanır (ücretsizde günde en fazla 1 metin).
   5. **Ödeme (4.4):**
      - haftalık rapor altında ve 3. metin bitişinde yumuşak kart; kutlama ekranında kart yok;
      - ilk 24 saatte orta tetik 0 → 1, yalnız ilk metin bitirildikten sonra;
      - tam ekran günde 1 aynı kalır.
   6. Bildirim metinleri (4.5): son liste raporun "Bildirim metinleri, son liste" bölümünde (10 Ara). Sürüm 51'le birlikte sunucuya.
   7. **Günde tek bildirim, sıra ve birleştirme** (raporun aynı adlı bölümü, 10 Ara 00:02):
      - kazanan türün gövdesine ikinci iş tek cümleyle eklenir, en fazla 45 karakter;
      - yeni `ContinueSeries` türü VocabReview'un üstünde;
      - aynı tür (seri hariç) art arda en fazla 2 gün;
      - ana sayfada "Bugün" satırı: dizi bölümü, quiz, kelimeler;
      - TrialEnding gövdesine ek yapılmaz.
      - Testler: birleştirme, sınır, tür tekrarı.

T9. **Kuyruk 47: Quiz sayfası ve serisi premium görünüm (Mehmet, 9 Ara 02:49; kod ayrı dal, yayın "yap" ile)** · `raporlar/2026-12-09_seri_bildirim_ilerleme.md` "Ek karar"
   1. **Önce görüntü (salt okuma, 11 Ara):** simülatörde, açık ve koyu temada:
      - quiz girişi (çözülmemiş / çözülmüş);
      - soru (doğru / yanlış anı);
      - sonuç ekranı, paylaşım kartı, yanlışlar sayfası;
      - ana sayfadaki quiz kartı.
      `raporlar/` altına koy.
   2. **Tek seri:** quiz girişindeki cihaz içi seri (`daily_quiz_store.dart:134`) yerine sunucu serisi (`XPStateService` anlık görüntüsü). Quiz bitince seri artışı aynı ekranda görünsün.
   3. **Görsel yenileme:** Dieter'in listesi (raporda) görüntülerle sınanır. Harf aralıklı üst başlık + serif başlık kalıbı, ateş ikonu satırı ve "·" bilgi satırları premium bir dile çevrilir. Seri artışında kısa sayı animasyonu.
   4. **Onay:** önce/sonra görüntüleri Mehmet'e; "yap" demeden yayın yok.

T10. **Kuyruk 48: Analitik olay kaybı (9 Ara; kod ayrı dal + test, yayın "yap" ile; ÖNCELİKLİ, ölçümlerin hepsi buna bağlı)** · `raporlar/2026-12-09_analitik_firebase_karsilastirma.md`
   Bizim sistem okuma olaylarının ~%20–25'ini kaybediyor (Firebase 1.864 / biz 1.453 `reading_started`).
   1. `AnalyticsService` ve `EventService` kuyruğu diske yazılsın; açılışta kalanlar gönderilsin.
   2. `AppLifecycleState.paused` / `hidden` geldiğinde hemen gönderilsin (bugün yalnız 5 dakikalık zamanlayıcı ve `dispose`).
   3. Taşmada (150+) okuma, quiz, ödeme, satın alma, yolculuk ve `app_open` olayları atılmasın; önce `sentence_listened`, `reading_active`.
   4. 429 ve ağ hatasında paket kaybolmasın, diskteki kuyruğa dönsün; sunucu tarafında aynı olayın iki kez yazılmasını önleyen bir olay kimliği varsa kullanılsın, yoksa eklensin.
   5. Testler: arka plana alma, yeniden açılış, taşma, 429.
   6. Yayından 2 hafta sonra karşılaştırma tablosu yeniden: okuma olaylarında oran ≥ %95.

T11. **Kuyruk 49: Mağaza satış mutabakatı açıkları (Mehmet, 9 Ara 23:39; kod ayrı dal + test, yayın "yap" ile)** · `raporlar/2026-12-09_magaza_satis_mutabakati.md`
   1. `feat/subscriptions-last-activity` (22:33) testten geçsin, "yap" ile canlıya. Mehmet 3 Kasım'da başlayıp 3 Aralık'ta yenileyen aboneyi (kayıt 22) listede göremiyor: liste son 30 günde açılan kayıtla süzülüyor.
   2. Hesap silmede `Subscriptions`, `SubscriptionHistories` ve `Receipts` silinmesin. Bağ koparılsın, mağaza kimliği ve ödeme tarihleri kalsın (`AccountDeletionService.cs:157–161`). Gizlilik metniyle çelişiyorsa önce bildir.
   3. Kayıt 28 (Android, müşteri, "paid"): Play'de bu tarihte ücretli sipariş yok, 0 TL deneme. Sipariş numarasını eşle; yanlışsa düzelt.
   4. Apple'da 8–24 Kasım arasında panelde olmayan 4 yıllık deneme başlangıcı: App Store Server API ile izini sür (silinmiş hesap mı, sunucuya hiç ulaşmamış satın alma mı?).
   ✅ **49.3–49.4 (10 Ara):** sonuçlar raporun sonunda. 28 için veri düzeltme betiği hazır, "yap" bekliyor; Apple'da eksik deneme yok. 49.2: sunucu PR #59 (satırlar silinmez, hesaptan koparılır; birleştirilmedi), uygulama metni Flutter PR #14 (Mehmet 11 Ara: "a, uygulama metnini düzelt"; sürüm 51). Sunucu, uygulama metni yayına çıktıktan sonra canlıya; önce migration.

T12. **Kuyruk 50 (53 bittikten sonra; iş tanımları ve sıra: `raporlar/2026-12-10_surum51_planlama_toplantilari.md` T1–T7, takvim 10–15 Ara, kesme kuralı 13 Ara akşamı; o dosya 46, 47, 51 ve 52'deki uygulama maddelerinin önündedir): Sürüm 1.0.4+51 yayın öncesi kontrol listesi (ekip kararı, 9 Ara 23:57; Mehmet 10 Ara 00:04: "okey onaylandı". 46, 47, 48 ve bildirim kuralları dahil kapsam onaylı; kod, PR ve birleştirme serbest; mağazaya gönderim görüntülerle birlikte "yap" ile)**
   **Kapsam (Mehmet, 10 Ara 00:00: "Seri, haftalık rapor ve quiz yenilemesi bu sürümde olsun. Kullanıcı kaybedecek vakit yok."):** `main` + `fix/reader-journey-build-51` (7 işlem) + `fix/analytics-event-loss` + **kuyruk 46.3–46.6 ve 47.2–47.3**.
   **Sıra:**
   - Önce 46.2 başlangıç değerleri ve 47.1 ekran görüntüleri. Ölçüm başlangıcı yayından önce alınmazsa kaybolur.
   - Sonra kod.
   - En son, aşağıdaki cihaz denemesi.
   **Görsel onay:** quiz ve seri ekranlarının önce/sonra görüntüleri, mağazaya gönderim "yap"ıyla birlikte tek seferde Mehmet'e gider. Ayrı bir onay turu yok.
   **Dondurma hakkı:** bu sürümde yeni bir yerde gösterilmez; Mehmet'in kararı bekleniyor. 46.1 sonucu yine raporlanır.
   1. **Sunucu önce:** olay paketlerinin iki kez yazılmaması (#53, `ProcessedEventBatches`) canlıda mı? Aynı `batchId` ile iki POST at, tek kayıt olduğunu gör. Canlı değilse istemci yayına çıkmaz.
   2. İki dal PR ile `main`'e girsin; testler (yeni `event_outbox_test.dart` dahil) yeşil.
   3. **Gerçek cihazda, iOS ve Android:**
      - Seri: ilk okumada "1. gün" ve şerit; quiz çözünce de seri artıyor, quiz sayfasında ve ana sayfada **aynı sayı**; 3. gün kutlaması (cihaz saatiyle).
      - Haftalık rapor: pazar kartı ve bildirimi; umut satırı ücretsiz kullanıcıda günde 1 metinle hesaplanıyor.
      - 50'den 51'e güncelleme: oturum, "okumaya devam et", seri, defter korunuyor mu?
      - Onboarding → plan özeti → **ödeme ekranı hâlâ çıkıyor mu** (Mehmet: kalacak). Sandbox'ta deneme başlat; bildirim izni bir kez soruluyor mu, akışı kesiyor mu?
      - Olay kaybı: metin aç, 2 dakika oku, uygulamayı arka plana al ve kapat, uçak modunda yeniden aç, sonra ağı aç. Olaylar panele bir kez düşüyor mu?
      - Okuyucu düzeltmeleri: tire, balon, tek altı çizili kelime, tırnak, seri bölümü açılışı.
   4. Sürüm notu (TR), derleme numarası 51; mağazalara gönderim için Mehmet'e "hazır" yaz.
   5. **Yayından 2 gün ve 2 hafta sonra:** Firebase karşılaştırma tablosu (rapor 2026-12-09) yeniden çıkarılsın; okuma olaylarında oran ≥ %95.

T13. **Kuyruk 51: Kayıp radarı ve döngü hamleleri (Mehmet, 10 Ara 01:10; ekip kararı; uygulama kısmı sürüm 51'e, 50'nin onaylı kapsamına ek)** · `raporlar/2026-12-10_kullanici_kayip_noktalari.md`
   0. **Önce koda bak, yaz:** şunlar bugün var mı, nasıl çalışıyor?
      - onboarding ve ödeme ekranından sonra nereye gidiliyor;
      - "kaldığın yer" kartı;
      - bitiş ekranındaki hatırlatma sorusu (`StreakReminderPrompt`) kime, ne zaman çıkıyor;
      - bildirime "hayır" diyene sistem izni hiç sorulmuş mu.
   1. **Sunucu:** gece işi, her hesaba basamak yazsın (`LifecycleStage` + tarih):
      - yeni_okumadı / ilk_metin_yarıda / ilk_metin_bitti / döngüde / alışkanlık / riskte / kayıp;
      - yalnız sunucu tablolarından (okuma ilerlemesi, aktif gün, quiz sonuçları, defter);
      - panelde kohort hunisi ve basamak geçişleri.
   2. **Eksik olaylar** (uygulama):
      - `vocab_saved` (kelime, metin, kaynak);
      - `reading_abandoned` (metin, sayfa / toplam sayfa, süre, bakılan kelime): metinden çıkışta;
      - `notif_permission` sonucu (sistem izni).
   3. **Sürüm 51'e, 51.0 sonucuna göre:**
      - ~~onboarding ve ödeme ekranından sonra doğrudan ilk metin~~ (GERİ ÇEKİLDİ, 10 Ara: Mehmet'in 20 Kas kararıyla yolculuk sayfası açılıyor; ödeme ekranını kapatanların %81,7'si okumaya geçiyor);
      - ~~"Kaldığın yer" kartı~~ (zaten var: `ContinueReadingCard`);
      - ilk bitişte, bildirime "hayır" diyene bir kez "Yarın bu saatte hatırlatalım mı?", sonra sistem izni;
      - "Neden bıraktın?" tek soru (Zor geldi / Sıkıldım / Vaktim yoktu / Başka): yarıda bırakılan metin bir sonraki açılışta, bir kez.
      - Metinler ses kurallarına uyar.
   4. **Yeniden okuma:** yayından 14 gün sonra rapordaki tablolar sunucu basamaklarıyla yeniden çıkarılsın.

T14. **Kuyruk 52: Deneme iptal edenler ve bitenler (Mehmet, 10 Ara 01:21; ekip kararı; uygulama kısmı sürüm 51'e eklenebiliyorsa eklenir, yoksa 52 sürümüne)** · `raporlar/2026-12-10_deneme_iptal_edenler.md`
   1. **Ölçüm:** iptal eden ve denemesi biten müşteriler için iptal tarihi (mağaza bildirimi), iptalden sonraki aktif gün ve okuma dakikası. Başlangıç değeri.
   2. **"Neden vazgeçtin?" kartı:** yenileme kapandıktan sonraki ilk açılışta, bir kez, kapatılabilir. Seçenekler: Pahalı / Yeterince kullanamadım / Aradığım bu değildi / Sadece bakmak istedim / Başka (+ isteğe bağlı yazı). Cevap `UserFeedbacks`'e, kategori `cancel_reason`.
   3. **İptal eden ama denemesi süren:** ana sayfada "Denemen {gün}'e kadar açık; o güne kadar bütün hikâyeler senin."
   4. **Deneme biten:** bitiş sonrası ilk açılışta "Denemen bitti. Serin, defterin ve yolculuğun duruyor; her gün bir hikâye ücretsiz devam." Ayrıca aynı içerikte hizmet e-postası (#50 altyapısı).
   5. **Geri kazanım indirimi YOK** (Mehmet, 10 Ara 01:26: "direkt alanlara haksızlık, taktik olabilir"). `WinBack50` duraklatılmış kalır; mağazada win-back teklifi tanımlanmaz.
   6. **Geri bildirim:**
      - profil sayfasındaki geri bildirim girişinin yeri ve görünürlüğü (ekran görüntüsü);
      - 7 Ara "diziyi açamıyorum" bildirimi `17b0d4a0` ile çözüldü mü? Çözüldüyse sürüm 51'den sonra cevap taslağı Tony'den.
   7. **Teklif e-postası yok:** izin altyapısı ve İYS netleşene kadar. Yalnız hizmet e-postası.

T15. **Kuyruk 55: Sipariş ve motor için ölçüm (10 Ara 02:50; salt okuma; 12 Ara)** · `raporlar/2026-12-10_siparis_ve_motor_incelemesi.md` C.3
   1. Müşteri hesaplarında metin uzunluğu (kelime) ile bitirme ve 1. sayfayı geçme oranı, seviye bazında. Kaynak `ReadingProgresses`; en az 20 başlatanlı metinler. Sayfa başına kelime ortalaması da çıkarılsın.
   2. Onboarding'de seçilen ilgi alanlarının dağılımı (`onboarding_completed.interests`, müşteri).
   3. `PACKAGE_FORMAT.md` ve `İçerik Teslim Şablonu.md` teslim paketlerinde (`Downloads/Teslim Paketleri*`) var mı? Varsa `ortak/yazim_motoru/`'na kopyala.
   4. Siparişin v2'si hazır. Yazarı ayrı bir yazar sohbeti olacak (Mehmet onayı, 10 Ara 02:45).
   6. **Etiketsiz kategoriler** (`ortak/yazim_motoru/Ilgi Kategorisi Eslemesi.md` §3.1): Science 15, Romance 12, Thriller 10 ve Adventure 2 metin onboarding'de seçilemiyor. Öneri motoru bu metinleri nasıl kullanıyor, koddan yaz. Music etiketi boş rafa mı düşüyor? Değişiklik yapma; ekip karar verecek.
   5. **Yazım standardı:** canlı katalogdaki metinlerde İngiliz ya da Amerikan yazım sayımı (colour/color, realise/realize, Mr/Mr., centre/center). Sayıları rapora yaz.
   ✅ **Bitti (10 Ara):** `raporlar/2026-12-10_kuyruk55_olcum.md`. `PACKAGE_FORMAT.md` kopyalandı; `İçerik Teslim Şablonu.md` bulunamadı.

T16. **Kuyruk 56: Sessiz 21 metin, 1. parti: yazar sürümlerinin kör değerlendirmesi (Mehmet, 10 Ara 10:44: "editöre gönder, bir testten geçirsin"; salt okuma, canlıya yazma yok)** · metinler `raporlar/2026-12-10_sessiz_21_metin/yazar_v2/` (README'de tablo ve notlar)
   1. **Kör değerlendirme:** 10 A1 metnin (`1128, 1137, 1199, 1228, 1248, 1229, 1125, 1127, 1129, 1251` · dosya `<no>_v2.md`, yalnız "## Metin" bölümü) her biri iki ayrı değerlendiriciden geçsin (Sonnet ve Opus), pilotla aynı ölçüt ve aynı kör koşul: değerlendirici yazarı, önceki puanı, "Ne değişti" ve risk notlarını görmez.
   2. **Çıta (Mehmet, 10 Ara):** ikisi de "geçer"; kanca, merak, sahne, son ve doğallık ortalaması en az 4.4; kanca, merak ve son iki değerlendiricinin ortalamasında her biri en az 4.
   3. **Doğruluk kontrolü:** editör sürümlerindeki gibi (Opus). Yazar şu metinlerde kaynak açmadı, öncelik bunlarda: **1199, 1248, 1125** ve 1129'daki "1847, İngiltere, ilk çikolata barı". Bakılacak iddialar her dosyanın "Doğruluk ve risk notu" bölümünde.
   4. **Çıktı:** `raporlar/2026-12-10_sessiz_21_metin/yazar_v2/geri_bildirim.md`, pilot geri bildirimiyle aynı biçimde: metin başına Sonnet, Opus, ortalama, durum (geçti / düzelt), bırakma noktası, sorunlar ve doğruluk bulguları. Yazar "düzelt" çıkanları aynı klasöre `_v3` olarak yazar.
   5. **Karar gerekenler (ekip):** 1251 bilgi metninden kurgu sahneye döndü; 1229 çıtanın altında kalırsa yazar köprü havuzundan çıkarılmasını öneriyor; 1228'de şarap, 1125'te kebap geçiyor.
   6. Çıtayı geçen metin için Türkçe çeviri yazara geri sipariş edilir. Canlıya yazma ayrı adım, yalnız Mehmet'in "yap"ıyla.

T17. **Kuyruk 57: Yazarın düzeltmeleri, ikinci kör değerlendirme (Mehmet, 10 Ara 14:27: "düzenlemeleri yap, ardından tekrar editöre gönder, bakalım sonuç ne olacak"; salt okuma, canlıya yazma yok)**
   1. **Sessiz 21, 1. parti v3 (9 metin):** `raporlar/2026-12-10_sessiz_21_metin/yazar_v2/<no>_v3.md` · `1128, 1228, 1199, 1248, 1125, 1127, 1137, 1229, 1251` · özet `README_v3.md`. Kuyruk 56 ile aynı kör koşul, aynı iki değerlendirici (Sonnet ve Opus), aynı çıta; değerlendirici yalnız "## Metin" bölümünü ve açıklama önerisini görür. Doğruluk kontrolü yine Opus'la; yeni giren iddialar her dosyanın "Doğruluk ve risk notu"nda.
   2. **Pilot v2 (3 metin):** `icerik/siparis_2026-12-10/faz1_pilot/` altında `01_…_v2.md`, `04_…_v2.md`, `05_…_v2.md` ve `faz1_pilot_v2.csv`. 10 Aralık geri bildirimindeki maddelerin hepsi uygulandı; değişiklik listesi her dosyanın "Yazar notu"nda.
   3. **Çıktı:** `geri_bildirim_v3.md` (sessiz 21) ve `geri_bildirim_2026-12-10_v2.md` (pilot), önceki geri bildirimlerle aynı biçimde; v2 ve v3 puanı yan yana.
   4. **1229:** ekip kararı gereği bu son tur; 4.4'ün altındaysa köprü havuzundan çıkar.
   5. **1129 Türkçe çevirisi hazır:** `yazar_v2/1129_tr.md` (8 paragraf, 27 cümle, İngilizceyle birebir). Türkçe denetimi Tomris'te.
   6. **Seslendirme notu (şimdi iş değil):** 1125'te "şalgam", 1228'de "Cádiz" geçiyor; okunuşlar dosyalarda.

T18. **Kuyruk 58: Sipariş son sistemle üretilecek (Mehmet, 10 Ara 22:30: "siparişte metinler vardı. Son sistemimiz ile yazımını sağlamak için ekibe bilgi ver ve en kaliteli şekilde önce planlasın sonra üretsin. Ardından kalite testinden geçmiş olan ve bize acil gerekli olan metinlerin seslerini üreteceğiz")** · sipariş v4 "Üretim akışı"
   1. **Yazar:** ilk parti yalnız plan kartları: 8 durak (beş pilot + A1 Günlük hayat ile A1 Gizem ve efsane hücrelerini tamamlayan 3 durak), her durak için 3 farklı fikir. Geçmeyen kart düzeltilmez, en iyi geçen seçilir (Mehmet: "düzeltme ile uğraşmayalım"). Başlangıç mesajı güncellendi: `ortak/yazar_sohbeti_baslangic.md`.
   1a. **Yazar teslim etti (10 Ara 22:40):** 8 durak, 24 kart: `icerik/siparis_2026-12-10/faz1_pilot/plan_kartlari_v1.md`. Her kartta "Yazar notu (değerlendiriciye gösterilmez)" satırı ve dosya sonundaki "Ekibe notlar" kör değerlendirmeden çıkarılmalı. Kural istisnası isteyen kartlar (5C, 8A, 4A, 4B) notlarda yazılı; istisna kararı ekipte.
   1b. **Mercek deneyi, durak 1 (Mehmet, 10 Ara 23:48: "geçmedi dediği içeriklerden iki tanesini motor ve yazarlarla gözden geçirelim, tekrar editöre gönderelim"):** `icerik/siparis_2026-12-10/faz1_pilot/plan_kartlari_v2_durak1.md`, kartlar **1D** (1A'nın durumu) ve **1E** (1C'nin durumu). Aynı kör koşul ve aynı plan ölçütü; sonuç 1A ve 1C'nin puanlarıyla yan yana yazılsın. Dosyadaki "Yazar notu" bölümü (mercek adları dahil) değerlendiriciye gösterilmez. Mehmet'in ek kararı (23:49): A1'de yazar merceği yalnız planda; A1 metinleri giriş seviyesinde, düz yazılır. Üçüncü kart (1F) bu sonuçtan sonra gelecek.
   1c. **1F teslim edildi (11 Ara 00:50):** aynı dosyada, "Kart 1F · Aunt Nur Is Coming". Aynı kör koşul ve ölçüt; sonuç `kart_sonucu_mercek_durak1.md` tablosuna eklensin. **Ekibe soru (yazar):** 1E çıtaya en yakın durak 1 kartı ve iki değerlendiricinin gösterdiği eksik yalnız ekim (iki cümle). "Kart düzeltilmez" kuralı bunu da kapsıyor. Eksik yalnız ekimse tek seferlik yeniden gönderime izin verilsin mi? Karar ekipte.
   2. **Editör:** kartları kör değerlendirir (Sonnet ve Opus, `rubrik_plan.md`, kart çıtası). Tam metinde sırayla bağımsız iz taraması (yazar Fable → tarayan Opus), doğruluk kontrolü ve okur değerlendirmesi.
   3. **Mevcut katalog:** yolculuğa uygun 74 canlı metin Opus'la ikinci kez değerlendiriliyor (10 Ara gece). İki değerlendiricide okur çıtasını geçenler sipariş adedinden düşülür.
   4. **Ses:** iki çıtayı geçen ve yolculukta boş hücreyi dolduran metinler önce. Liste Mehmet'e gider; ElevenLabs harcaması ve canlıya yazma onun "yap"ıyla.
   5. **Ekip (Tomris, Paul, Nassim):** kart geri bildirimlerine itiraz turu. Türkçe ad ve açıklama denetimi Tomris'te.

T19. **Kuyruk 59: Değerlendirici gerçek okuru öngörüyor mu? (yazar sohbeti, 11 Ara 00:50; Mehmet'in sorusu: "Sorun değerlendirmede mi, metinlerde mi? Değerlendirmenin kaçırdığı noktalar var mı?"; salt okuma)**
   1. **Puan ile bitirme:** en az 20 başlatanı olan müşteri metinleri için (kuyruk 55 tablosundaki 14 metin ve varsa yenileri) Sonnet ve Opus okur puanını, kelime sayısını ve bitirme oranını yan yana yaz. Soru: aynı uzunluk bandında yüksek puanlı metin daha çok mu bitiriliyor? İlk bakışta ters örnekler var: vitrin çıtasını geçen 1085 (%73) ve 1070 (%70) bitirmede en altta; 124 (%89) ve 127 (%97) vitrin listesinde yok. Örneklem küçük ve yolculuktaki sıra etkili; bunu tabloda belirt.
   2. **Devam:** aynı metinler için bitirenin bir sonraki metni açma oranı (varsa ertesi gün dönüş). Bitirme uzunluğa bağlı; değerlendiricinin ölçtüğü "çekim" belki burada görünür.
   3. **Aynı metne iki kez:** aynı değerlendirici aynı 10 metni ikinci kez puanlasın. Fark dağılımı ne? Çıta 4.4 ve geçmeyen metinlerin çoğu 4.0–4.3'te; gürültü ±0.2 ise geç/kal kararının ne kadarı gürültü?
   4. **A1 okur gözü:** 2 Aralık'taki "kör okur (seviyeye uygun Türk yetişkin)" yöntemiyle, pilot 2 ve 3 (geçti), pilot 4 ve 5 (kaldı) ve 1251 için: okur hangisini bitirir, hangisini arkadaşına gönderir, dönüşü önceden tahmin ediyor mu? Değerlendirici dönüşü ilk ipucunda çözüyor; A1 okuru çözüyor mu, bilinmiyor.
   5. Çıktı: `raporlar/2026-12-11_degerlendirici_gecerlilik.md`. Karar ekipte: çıta ve ölçüt bu veriye göre gözden geçirilir.

T20. **Kuyruk 60: Faz 1 ilk parti karara bağlandı; ses listesi ve yükleme hazırlığı (yazar sohbeti, 11 Ara; Mehmet, 00:51: "Editör ile git gel çok sorun oluyor. Ekip bu işi burada yapıp karara bağlasın.")** · rapor `icerik/siparis_2026-12-10/faz1_ilk_parti/README.md`
   1. **Bilgi, iş değil:** 8 A1 metin yazar sohbetinde yazıldı, iz taramasından ve kör okur değerlendirmesinden geçti (Sonnet ve Opus). Sekizi de iki "geçer" aldı; 3'ü 4.4, 5'i 4.1–4.3. **Bu sekiz metin için yeniden değerlendirme istenmiyor.** Kuyruk 58 madde 1c (1F) burada kapandı: 1F 4.20, kart çıtasını geçmedi; durak 1 için 1E yazıldı.
   2. **Ses listesi:** README bölüm 5'teki 13 metin, o sırayla. Karakter sayısını ve Eylül paketinden düşecek tutarı tek tabloda Mehmet'e sun. **ElevenLabs harcaması ve canlıya yazma Mehmet'in açık "yap"ıyla;** bu madde onun sözü değildir.
   3. **Yükleme hazırlığı (canlıya yazmadan):** `faz1_ilk_parti.csv` yükleme betiğinin biçimine uyuyor mu, eksik alan var mı, bak. `ChunksJSON` sütununun karşılığı yoksa atla ve README "Açık kalanlar"a not düş. 5. metnin slug'ı pilot 4 ile aynı (`mystery-who-ate-my-biscuits`); pilot 4 rafta, çakışma olmasın.
   4. **Doğruluk düzeltmeleri uygulandı:** 1128, 1125, 1127 (v3 dosyaları) ve pilot 1 quiz 5. Bu üç bilgi metni rafta kalıyor; canlıdaki eski sürümlerinde aynı yanlışlar varsa listele, düzeltme Mehmet'in "yap"ıyla.
   5. **Kör koşulun farkı:** burada değerlendiriciler metinleri tek oturumda art arda okudu. Kuyruk 59 madde 3'ü (aynı metne iki kez) yaparken bu partiden 3 metni metin başına ayrı çağrıyla puanla ve farkı rapora yaz; karar buna bağlı değil, ölçü için.

T21. **Kuyruk 61: Tek yol planı, hazırlık (yazar sohbeti, 11 Ara 02:05; editörün canlı veri bulgusu üzerine)** · plan `raporlar/2026-12-11_yolculuk_plani.md` "v2 kararı"
   1. Ekip editörün önerisini kabul etti: dört grup şimdilik yok, her seviyede tek yol, First Ramadan in London ilk durakta kalır, raf metinleri durağa girebilir.
   2. A1 sırası plan dosyasındaki tabloda. Editörün önerisinden tek fark 2. durak: Very Short yerine Don't Go Into the Kitchen (gerekçe dosyada). İtirazın varsa dosyaya yaz.
   3. **Hazırlık (canlıya yazmadan):** A1 başlangıç ve köprü ile A2 köprü için yolculuk kayıtlarının taslağı (durak sırası, `NextJourneySlug`, ücretsiz sınırın yeni köprüde nasıl işleyeceği). new-in-town ve coffee-shop-stories dizi olarak katalogda kalır, yalnız "sonraki yolculuk" olmaktan çıkar.
   4. **Taban ölçü dosyaya yazıldı;** değişiklik günü tarihiyle kaydet, 14 gün sonra aynı tabloyu yeniden çıkar.
   5. **Ses ve canlıya yazma Mehmet'in açık "yap"ıyla;** bu madde onun sözü değildir. Ses listesi: yol için 11 metin (ilk partinin 8'i + pilot 1, 2, 3; editörün sayımı ~10.200 karakter, 11–12 bin kredi). Kuyruk 60'taki 13'lük listenin fazla ikisi pilot değil, 1129 Mexico Drank Its Chocolate ve 1251 The Ferry Simit (canlı kültür metinlerinin yazar sürümü); bu yolda yoklar, sesleri bu işe dahil değil.

T22. **Kuyruk 62: Başlangıç ilk durak siparişi teslim; kör değerlendirme (yazar sohbeti, 11 Ara; sipariş `raporlar/2026-12-11_baslangic_vitrin_secimi.md`)** · teslim `icerik/siparis_2026-12-11_baslangic/` (README, plan_kartlari.md, metinler.md)
   1. 8 metin hazır: A1 ilk durak 2, A2 ilk durak 2, B1 ilk durak 2, B1 ikinci durak 2. Yazar sesli; Türkçe ad yok. Mehmet'in talimatıyla yazımdan önce kurgu üç bağımsız denetçiden geçti (kayıt plan_kartlari.md başında).
   2. **İş:** sekizini metin başına ayrı çağrıyla kör ölç (Sonnet ve Opus, `rubrik.md`, ad ayrıca). Sonucu `raporlar/2026-12-11_baslangic_vitrin_secimi.md` "Sipariş durumu"na yaz; güçlü aday durağa, öbürü köprüye.
   3. Yazarın kendi kör okuması README'de; karar için sayılmaz. En zayıf yer A1 ilk durak: iki aday da 4.4'ün altında kalırsa yazara yeni fikir için geri yaz.
   4. Quiz, kelime ve kalıp tablosu, Türkçe çeviri ve kapak tarifi **seçilen metinler için** senin sonucundan sonra yazılacak; hangilerinin tam paketi istendiğini sonuçla birlikte bildir.
   5. Ses ve canlıya yazma Mehmet'in açık "yap"ıyla.

T16. **Kuyruk 63: Profil resmi ve hazır avatar — SÜRÜM 51'E ALINDI (Mehmet 11 Ara 23:33: "Sürüm gecikebilir, sorun değil. Hemen bu işi yapalım.")** · avatar görselleri üretimde (ekip, Leonardo) · `raporlar/2026-12-11_profil_resmi.md`
   1. **Ölç (salt okuma):**
      - müşteri hesaplarında `ProfilePictureUrl` dolu olan sayısı;
      - misafir olmayan 88 hesabın giriş türü (Apple / Google / e-posta);
      - Google girişinde bugün fotoğraf adresi alınıyor mu, nereye yazılıyor?
   2. **Sürüm 52:**
      - Google ile ilk girişte fotoğraf sunucuya kopyalanır (mevcut 512 px yolu), adres saklanmaz.
      - **Harf avatarı** (Mehmet, 16:21–16:22): hiç resmi olmayana 6 hayvanlık aileden biri atanır (Baykuş, Kedi, Tilki, Martı, Penguen, Sincap; Mehmet 16:34 "6 ya da 8", ekip 6 seçti). Seçim adın baş harfinin sırasından hesaplanır (mod 6) ve her açılışta aynıdır.
      - **HARF YOK (Mehmet 12 Ara 00:07):** avatarda harf kullanılmaz; kişiselleştirme = seçilen hayvan (6) + seçilen zemin rengi (4 ton) + sürüm 52'de kazanılan eşyalar. Otomatik atama kullanıcı kimliğinden (mod 6 / mod 4). Ayrıntı `raporlar/2026-12-11_profil_resmi.md` "KARAR". ~~Harf arkada (Mehmet 23:44; tur 2 00:05):** daire zemin + **tam arkada, ortada, soluk** büyük baş harf (Lora 700, yüksekliğin ~%92'si, renk zemin ile koyu tonun %45'i) + önde şeffaf arka planlı hayvan. Görüntü `harf_arkada_v2.png`.~~ Taslak ve ölçüler: `raporlar/2026-12-11_profil_resmi.md` "Harf arkada", `raporlar/veri_2026-12-11_avatar/harf_arkada.png`. Hayvan görselleri şeffaf PNG gelecek.
      - Otomatik atama yalnız ilk kez yapılır; kişinin seçimi asla ezilmez.
      - Avatar seçim ekranı: 6 hayvan (2×3), altında Türkçe ve İngilizce adı (Martı / Seagull), ayrıca galeriden fotoğraf. Avatara dokununca açılır.
      - ~~İkinci günün ilk açılışında ana sayfada tek seferlik kart~~ → **ZORUNLU SEÇİM (Mehmet 12 Ara 01:29: "karakter seçimi mecbur olsun")**: ilk hikâye bitince, bitiş/İlk Kitap kutlamasından ÖNCE tek ekran "Okuma arkadaşını seç". 6 hayvan (2×3), atlama düğmesi yok, tek dokunuş + "Devam et". Zemin rengi otomatik gelir, sonra profilden değişir. Onboarding'e eklenmez (Mehmet'in kuralı). Bugünkü kullanıcılar: uygulamayı ilk açışta, ana sayfadan önce aynı ekran bir kez.
      - Otomatik atama yalnız henüz hikâye bitirmemiş kullanıcıya geçici avatar içindir; seçim ekranı gelince onun yerine geçer.
      - Olaylar: `avatar_chosen` (kaynak: harf_otomatik / hazır / galeri / google; harfini değiştirdi mi).
   3. **Avatar görselleri seçildi (12 Ara 00:20):** dosya adresleri ve işleme `raporlar/2026-12-11_profil_resmi.md` "Altı avatar seçildi". Editör indirir, arka planı temiz şeffaf yapar (son hâlde kalıntı olmamalı), 512 px PNG olarak `assets/avatars/`a koyar; önizleme `raporlar/veri_2026-12-11_avatar/alti_avatar.png`.
   5. **Kazanılan eşyalar — Mehmet 12 Ara 01:21: "tamam, haydi devam edelim, yapalım o zaman".** (Kod işi. Canlıya yazma, merge ve mağaza adımları yine Mehmet'in "yap"ını bekler.) Ayrıntı ve gerekçe: `raporlar/2026-12-11_profil_resmi.md` "Eşyalar, tur 2" ve "Eşyalar ne zaman takılır? → Tur 2".
      - **Görseller (üst üste aşamalar, her hayvan için ayrı çizim; kodla bindirme YOK):** aşama 0 = yalın hayvan (3. madde), aşama 1 = gözlük, aşama 2 = gözlük + atkı. Önizleme `raporlar/veri_2026-12-12_esya/esya_sheet_1-2.png`. Asıllar Leonardo'da (1536 px). "Your Generations"ta "friendly <hayvan>" ara; istemde "reading glasses" olup "scarf" olmayan sıra gözlük, "scarf" olan sıra atkı. Seçilen kare (sıradaki 1–4): gözlük baykuş 1, kedi 2, tilki 4, martı 4, penguen 3, sincap 4; atkı baykuş 3, kedi 2, tilki 4, martı 3, penguen ("chunky" sırası) 2, sincap 4. İndir, arka planı 3. maddedeki gibi temizle, `assets/avatars/{hayvan}_{0,1,2}.png` olarak kaydet (512 px).
      - **Aşama 3 = çay:** avatarın üstüne çizilmez (3 deneme olmadı). Avatarın sağ alt köşesinde, dairenin dışına taşan küçük ayrı figür olur (avatar çapının ~%38'i). Görsel: ince belli bardak, `raporlar/veri_2026-12-12_esya/cay.png` (şeffaf, 360 px; asıl 1536 px Leonardo.da, istem "traditional Turkish tea glass, handleless, slim waist", ilk kare; biçim koddan çizilen taslakla, `cay_vektor.png`, Image to Image MID). Önizleme `esya_asama3.png`. 56 pt'de gizlenir, yalnız 72 pt ve üstünde gösterilir.
      - **Tetikler (yolculuk):** başlangıç yolculuğu bitince aşama 1; köprü yolculuğu bitince aşama 2; sonraki yolculuk bitince aşama 3. Yolculuk "bitti" mevcut tamamlanma kaydından okunur (koda bak; yoksa önce söyle). Sunucuda kullanıcıya `AvatarStage` (0–3) yazılır, en yüksek değer tutulur: **geri alınmaz**. Mevcut kullanıcılara geriye dönük verilir (bitirdiği yolculuk sayısına göre), kutlamasız.
      - **Görünüm:** yolculuk sayfasında son durağın yanında silik eşya simgesi ve "4. durakta gözlük" gibi kısa satır. Kazanınca yolculuk bitiş ekranında avatar bir kez yeni hâliyle belirir (600 ms yumuşak geçiş). "Gözlük kazandın" diye yazı yok, görsel söyler. Sonra profil ve seçim ekranında kalıcı.
      - **Gizleme:** seçim ekranında "Eşyalarım görünsün" anahtarı (varsayılan açık).
      - **Olaylar:** `avatar_item_earned` (aşama, yolculuk), `avatar_items_hidden`.
      - **Ölçü (taban, yolculuk planı v2):** duraklar arası geçiş %75 / %60 / %49; başlangıcı bitirme 18/83; köprünün ilk metnini açma 0/18. 52'den sonra 4 hafta izlenir.
      - **Sürüm:** 52. Avatar ve seçim ekranı 51'de kalır; `AvatarStage` alanı ve aşama görselleri 51'e sığarsa birlikte girer, eşya gösterimi kapalı bayrakla.
   4. **(ekip, 11 Ara 23:35; salt okuma)** Google ile giriş yapan 28 hesabın 14'ünde resim yok. Sebep: Google hesabında gerçekten fotoğraf mı yok, yoksa misafirden Google'a geçiş yolu (`AuthorizationController.cs` ~1590) resmi mi yazmıyor? Geçiş yolunda yazılmıyorsa düzeltme #64 ile aynı PR'a (yalnız boşsa yaz kuralıyla).

T23. **Kuyruk 65: 37 metin revizyonu, P1 ve P2 teslim; kör ölçüm (yazar sohbeti, 13 Ara; sipariş `icerik/siparis_2026-12-13_revizyon/YAZAR_PROMPTU.md`)** · teslim `icerik/siparis_2026-12-13_revizyon/TESLIM.md`, `P1/`, `P2/`
   1. **P1 (yayın paketi):** 5 tam paket + canlıdaki iki metin için ad notu. Metni değişenler yalnız Tiger (persimmon görünür oldu, 223 kelime) ve 1129 (tek tarih); ikisi yeniden kör ölçülmeli. B1b, Very Short ve 1251 metinleri aynı, yeniden ölçüm gerekmez.
   2. **P2 (ilk durak adayları):** A1a, A2b, A2a, B1d, B1c yeni sürüm; metin başına ayrı çağrıyla kör ölç. Çıtayı geçenlerin tam paketini (çeviri, quiz, tablolar) sonuçtan sonra yazarım; hangileri olduğunu bildir.
   3. **Ad kararları:** B1b için A ya da B; B1a için "Elalemin Oğlu" ya da "Arkadaşının Oğlu"; 1251 için istenirse "Vapurda Simit".
   4. **1129 ve 1251:** slug ve kapak yolu alanlarını canlı kayıttan doldur. 1129'un sesi: paket yazar v2 metnine kurulu; canlıda ses varsa eski metne aittir.
   5. Yazar bu turda kendi kör okumasını yapmadı (sipariş kuralı). P3 sıradaki: 1256, 1128, 1137.
   6. Ses ve canlıya yazma Mehmet'in açık "yap"ıyla.

U. **Kuyruk 37: ElevenLabs planını düşürme hatırlatması (31 Ara)** · Creator 3 Ocak'ta 22 $'dan yenilenir. Eylül paketi bittiyse 31 Aralık'ta Mehmet'e "Starter'a düşürelim mi?" diye yaz: kalan karakter, yeni metinlerin aylık ihtiyacı. Düşürme ve iptal yalnız Mehmet'in elinde.

V. **Kuyruk 38: 8 metinlik canlı deneme, v4 ve v4 turbo (ElevenLabs Creator alındı; 34'ün yerini alır)** · Mehmet, 3 Ara 15:51 · plan, tablo ve ölçütler `raporlar/2026-12-03_seslendirme_karar_notu.md` "Canlı deneme"
   0. **Ses seçimi önce (Mehmet, 3 Ara 15:54: "Premium, en iyi sesleri istiyorum. Bunlar en iyiler mi?"):**
      - Voice Library'den (yalnız Professional Voice Clone) 10–12 aday. Koleksiyon: Narration ve Educational.
      - **Şartlar:**
        - kredi çarpanı serbest, ama her adayın çarpanı ve Eylül paketine maliyeti tabloda (Mehmet, 3 Ara 15:57: "Bizi iki üst seviyeye çıkaracaksa para da verilir. Görmek, duymak isterim."). En az 4 aday çarpansız (1x), en az 4 aday çarpanlı olsun;
        - bildirim süresi (notice period) en az 1 yıl ya da ElevenLabs'in varsayılan sesi;
        - ticari kullanıma açık;
        - 1 Aralık aksan ilkesi (genel Amerikan; İngiltere metinleri için İngiliz);
        - yöresel ağız B2 altında yok;
        - ünlü ses taklidi diye tanıtılan ses yok.
      - **Telif ve hak riski taşıyan hiçbir ses yok** (Mehmet, 15:57: "Telif sorunu yaşama riski varsa onlara hiç girmeyelim"): Iconic Marketplace yok; ünlü bir sesin taklidi, benzeri ya da adını anan ses yok; lisansı belirsiz ya da sahibi doğrulanmamış (sarı tiksiz) ses yok.
      - Mevcut 5 varsayılan ses (Matilda, Eric, Sarah, Chris, Alice) de listede kalır.
      - Her aday aynı ~400 karakterlik A1 paragrafını v4 ile okur (toplam ≤5.000 karakter, ~0,40 $).
      - Kör dinleme sayfası: isimsiz, sıra karışık, ses düzeyi eşit. Mehmet önce fiyatı görmeden dinler, her sese 1–5 puan verir ve "en iyi 4"ü seçer. Sonra sayfa her sesin çarpanını ve Eylül paketine maliyetini (v4 ve v4 turbo) açar. Mehmet son seçimi fiyatı görerek yapar.
      - Tablodaki ses sütunu bu seçimle güncellenir: çift başına bir ses.
      - **1. tur sonucu (Mehmet, 3 Ara 16:58, kod ADAY-1):**
        - En iyi 4: 3 Eric, 4 Jessa, 8 Christopher, 13 Angela (x3).
        - 16 sesin 11'i 5 puan; puanlar tavana dayandı, ayırt etmiyor.
        - Ölçülen: v4 1.000 karakter 438 kredi, v4 turbo 219. Creator 121 bin kredi ≈ 277 bin v4 karakteri; 275 bin hesabı doğrulandı.
      - **2. tur (ekip kararı, yalnız 5 puanlılar arasında, ikili karşılaştırma):**
        - Metin: ~600 karakter. Diyalog (iki konuşan), bir soru, bir sayı ve bir yer adı içersin; A1 hızı (%15 yavaş).
        - Adaylar: 3, 4, 8, 13, 9, 11, 6, 7, 12.
        - Sayfa iki sesi yan yana çalar ("hangisi daha iyi?"); her ses en az 3 eşleşmeye girer. Sonuç Elo ya da galibiyet sayısıyla sıralanır.
        - Ardından yalnız kazanan 4 ses uzun parça okur (~1.500 karakter). **Tekdüzelik sınavı (Mehmet, 3 Ara 17:02: "arka arkaya metinlerde tonlamanın tekdüze olmaması gerek"):** uzun parça tek metin değil, üç farklı havadaki metinden arka arkaya ~500'er karakter: komik (P01 Domatessiz Ketçap), ciddi (P15 Rosa Parks), bilgi veren (P10 Her Kış Donan Kurbağa). Aynı ses, aynı ayarlar, arada 2 sn sessizlik.
        - Üretim gerçek yöntemle: cümle cümle, bağlamlı (previous/next text), A1 hızı. Böylece cümleler arası ek yeri de duyulur.
        - **Değerlendirme formu sayfada** (rubrik `raporlar/2026-12-03_ses_rubrigi.md`): her ikili seçimde "neden?" etiketi (birden çok seçilebilir); uzun parçada her ses için kırmızı bayrak kutuları ve 1–3 tutturmalı puan.
        - Maliyet (düzeltildi): ikili tur ~5.400 + uzun parça 4 × 1.500 = ~11.400 karakter; çarpanlarla ~7 bin kredi, Creator'ın ~%6'sı. Önceki "≤6.000 karakter" ve "%2'den az" hesabı uzun parçayı saymıyordu.
        - Çarpanlı ses (7, 12, 13) ancak en iyi çarpansız sesi ikili karşılaştırmada açıkça (≥%70) yenerse son seçime girer.
      - **2. tur, 1. kısım hazır (3 Ara 17:30, editör):** sayfa "Ses Adayları · İkili Tur". 9 ses, 14 eşleşme, her ses en az 3 kez (13 Angela 4 kez); eşleşme sırası ve A/B yeri rastgele. Etiketler ve bayraklar rubrikten.
        - Metin, editörün yazdığı 502 karakterlik A1 öyküsü (Tom, büyükanne, Brighton treni). Diyalog, iki soru, sayılar (two, twenty, nineteen) ve yer adı içeriyor. Parti 1'de dördünü birden içeren parça yoktu.
        - v4, tek istek, %15 yavaşlatma (atempo; v4'te hız ayarı yok).
        - **Nesnel ön kontrol (sayfada gösterilmiyor):** 9 sesin 8'i metni hatasız okudu. 8 Christopher'da konuşma tanıma "Tom asked" yerine "masked", "cows" yerine "cow" duydu. Kelime sonu yutma olabilir (ölçüt 1, eleyici); Mehmet'in kulağıyla teyit edilecek.
        - Harcama 2.825 kredi (çarpanlarla; sayaç 2.642 → 5.467 / 121.480).
        - **2. kısım (uzun parça) Mehmet'in ikili sonucundan sonra:** kazanan 4 ses, P01, P15 ve P10'dan ~500'er karakter.
      - **İkili tur sonucu (Mehmet, 3 Ara, kod IKILI):**

        | Ses | Galibiyet |
        |---|---|
        | Jessa | 3/3 |
        | Christopher | 3/3 |
        | Matthew x3 | 2/3 |
        | Jessica Anne Bogart | 2/3 |
        | Amsdell x2 | 2/3 |
        | Eric | 1/3 |
        | Jane | 1/3 |
        | Jon | 0/3 |
        | Angela x3 | 0/4 |

        - Bayrak işaretlenmedi.
        - Mehmet ayrımı çoğunlukla "One, two, three" sayımındaki tonlamadan yaptı: sayma bitti gibi mi, sürüyor gibi mi.
        - Ölçüm ("three"nin perde hareketi, yarım ton): yükselenler Christopher +3,7, Matthew +3,6, Amsdell +6,4; düşenler Eric −12,4, Angela −14,8, Jessa −11,4, Jessica Anne Bogart −5,7, Jon −4,6, Jane −8,4.
        - Jane "three"den sonra yalnız 40 ms duruyor (öbürleri 660–760 ms), yani saymayı sürdürüyor.
        - **Kurala göre elenenler:**
          - Jon ve Angela (galibiyetsiz).
          - Matthew ve Amsdell (kural 4: çarpanlı ses en iyi çarpansız sesi yenmeli; Matthew Christopher'a, Amsdell Jessa'ya kaybetti).
        - **Uzun parçaya:** Jessa, Christopher, Jessica Anne Bogart ve dördüncü olarak Eric ya da Jane (ikisi de 1/3).
          - Editörün önerisi Eric: Christopher İngiliz olduğu için Amerikan metinlerde tek erkek ses o.
          - Jane yedek.
      - **Uzun parça hazır (3 Ara akşam, editör; Mehmet: "ses sayısını artırabiliriz … tekdüze düşüp sıkıcılaşan ses istemiyoruz"):** sayfa "Uzun Parça · Tekdüzelik Sınavı". Mehmet'in isteğiyle isimli; her sesin adı, türü, artı ve eksileri yazıyor.
        - 7 ses: Jessa, Christopher, Jessica Anne Bogart, Eric, Jane ve karşılaştırma için elenen Matthew ve Amsdell.
        - Üç parça arka arkaya, ~500'er karakter: P01 komik, P15 ciddi, P10 bilgi. Üretim 38.2 yöntemiyle: tek istek, cümlelere bölme, 0,3 sn ara, %15 yavaş. Ses başına ~2,5 dk.
        - **Ölçüm:**

          | Ses | Cümle sonu sert iniş | Sonların çeşitliliği |
          |---|---|---|
          | Amsdell | %31 | 12,6 |
          | Jessa | %25 | 10,1 |
          | Matthew | %57 | 10,6 |
          | Jane | %49 | 6,7 |
          | Christopher | %42 | 6,0 |
          | Eric | %75 | 6,4 |
          | Jessica Anne Bogart | %62 | 5,6 |

          - Hiçbir ses bölümler arasında perdesini 1 yarım tondan fazla değiştirmiyor; havaya uyumu kulak ayıracak.
          - Kelime hatası yok.
          - Jessa'da bir cümle sınırında duraklama yok (kesim sözün içine düştü).
        - Harcama 4.746 kredi; ay toplamı 11.380/121.480.
        - **Yöntem notu:** 38.0 "cümle cümle, bağlamlı (previous/next)" diyor; 38.2 ve toplantı kararı 5 "tek parça paragraf, sessizlikten bölme". 2 Aralık ölçümünde `next_text` cümle sonunda bozuk ses yaptı. Editör uzun parçayı 38.2'deki gerçek üretim yöntemiyle üretecek: paragraf tek istek, sessizlikten cümlelere bölme, uygulamadaki gibi 0,3 sn arayla birleştirme. Ek yerleri böylece duyulur. Ekip cümle cümle isterse söylesin.
   1. **Ölçüm:** 34.0 (ilk istekten önce/sonra harcanan tutar).
   2. **Üretim:** tablodaki 8 metin, tablodaki ses ve modelle; tek parça paragraf, A1 hızı (%15 yavaş), sessizlikten bölme, hizalama betiği. Gövde parti 1 düzeltilmiş hâli (canlıdaki kapalı kayıt).
   3. **Teknik sınav, metin başına:** her cümle sınırı (kesim sessizlikte mi, kayma sn, kelime vurgusu, bozuk ses). Tablo. Tutmayan metin yeniden üretilir; bir model 4'ün 2'sinde tutmazsa elenir.
   4. **Önizleme:** her metni kapalıyken uygulamada dinleme yolu (yönetici önizlemesi ya da yerel); Mehmet'e bağlantı.
   5. **Yayın takvimi:** günde bir metin, tablodaki sırayla, okurun en çok okuduğu saatte; E6 bildirimi; o gün başka pazarlama bildirimi yok.
      - **İlk yayından önce Mehmet'e tek "yap" satırı:** takvim, saat, geri alma (`IsActive` kapat + Google sesine dönüş).
      - Sonraki günler aynı onayla, her gün tek satırlık rapor.
   6. **Ölçüm:** yayından 7 gün sonra metin başına açan, dinleyen oranı, dinleyen başına cümle, bitiren, bildirim açılma; test hesapları hariç.
   7. Kod sırası toplantı kararı 5: bekleyen zaman damgalı üretim işi önce dala, paragraf üretimi ayrı dalda testli; sunucuya ffmpeg.
   - **İlk metin üretildi (3 Ara gece, editör; Mehmet: "uygun, önce ilkini üret"):** P11 Basamaktaki Ekmek (canlı kimlik 1150), Jessa, `eleven_v4`, 656 kredi.
     - **Ses dağılımı (Mehmet onayladı):** A Jessa, B Christopher, C Amsdell (deneme çifti), D Jessa; her çiftte bir v4, bir v4 turbo.
     - **Yöntem:**
       - cümleler sunucunun kendi `SentenceUtils.SplitIntoSentences` koduyla bölündü (48 cümle);
       - her paragraf tek istek (22 istek), önceki paragraf `previous_text` olarak gönderildi;
       - `atempo` 0,85 ve ses düzeyi eşitleme;
       - cümle sınırı hizalama betiğiyle bulunup en sessiz noktadan kesildi;
       - 8 ms yumuşak giriş/çıkış ve 60 ms sessizlik eklendi;
       - kelime zamanları canlıdaki `align-word-timings.py`'nin kendisiyle çıkarıldı.
     - **Teknik sınav:**
       - paragraf içi 26 sınırın 26'sı sessizlikte (en kısa boşluk 40 ms);
       - 48 sesin 48'inde kelime zamanı var;
       - konuşma tanıma farkları yalnız yazım ("Nina" → "mina");
       - cümle sonunda bozuk ses yok.
     - Önizleme sayfası Mehmet'e verildi. Dosyalar: `scratchpad/uretim/p11/final/`.
     - **Duraklama standardı (Mehmet, 3 Ara gece: "Google'ı baz alma … yüzde 20 kadar daha uzun olmalı … şimdi güzel oldu, okeyledim"):**
       - paragraf içi cümle arası = sesin kendi doğal duraklaması × 1,2 (en az 0,54 sn), ortanca ~0,92 sn;
       - paragraf ve replik geçişi ~1,02 sn;
       - uygulamanın cümle arasına eklediği 0,3 sn toplamın içinde sayılır.
       - Kırpma ve ekleme `son_hal.py` ile; Google klipleri ölçü değil (sonları ~55 ms).
     - **P11 Mehmet'in onayından geçti** (önizleme sayfasında dinledi). Kalan 7 metin aynı ayarlarla üretiliyor.
     - **8 metnin sesi canlıda, metinler kapalı (3 Ara gece; Mehmet: "onayladım hepsini … hemen canlıya alalım"):**
       - 295 cümle sesi ses deposuna yüklendi (`~/.claude/bin/de-prod-audio-put`; anahtarlar Railway'den okunuyor, basılmıyor) ve 295 `SentenceAudioClips` satırı yazıldı. Betik `EylulElevenLabs8_2026_12_03.sql`, geri alma `_REVERT.sql`, yedek `_Backup_EylulElevenLabs8_2026_12_03`.
       - 8 metne ses atandı: 1150, 1151, 1153, 1154 Jessa; 1124, 1126 Christopher; 1215, 1149 Amsdell.
       - Teknik sınav 8/8 temiz. Sessizlikte kesilmeyen sınırlar paragrafı bölerek yeniden üretildi.
       - Maliyet bu tur ~6.900 kredi; ay toplamı 18.311/121.480.
       - Dosyaların kalıcı kopyası `~/DailyEnglish-kapak/ses/eylul8/`.
       - **Uygulamada görmek için metnin açık olması gerekiyor** (kapalı metin yöneticiye de 404). Açmadan önce 8 metnin yeni başlığı yazılmalı: canlıda hâlâ "Yürüyemeyen Koşucu", "Kiralık Ananas", "Her Kış Donan Kurbağa", "Rosa Parks Yorgun Değildi" görünüyor.
       - **YAYINDA (3 Ara gece; Mehmet: "hepsini şimdi gönder"):**
         - 4 başlık canlıya yazıldı: Yürüyemez Dediler, Sofrada Yenmeyen Meyve, Donup Uyanan Kurbağa, Otobüsteki Koltuk. Betik `EylulTitles8_2026_12_03.sql`, geri alma `_REVERT`.
         - 8 metin açıldı. Betik `EylulOpen8_2026_12_03.sql`, geri alma `_REVERT`. Açık metin 287 → 295.
         - Sekizi de A1, ücretli: başlangıç paketi ve günün ücretsiz metni değil. Ücretsiz okur bunları günlük ücretsiz hakkıyla açabilir.
         - Yeni metin bildirimi (E6) bu metinler için gitmeyecek: kayıt tarihi 30 Kas (kuyruk 41).
       - **Not:** yükleme aracının ilk denemesi hata mesajında depo erişim anahtarının kimliğini (gizli anahtarı değil) ekrana bastı. Araç düzeltildi; anahtarı yenilemek isteğe bağlı.

W. **Başlangıç metinlerinde vitrin ve ad seçimi (Mehmet, 3 Ara akşam)** · sayfa "Başlangıç Metinleri": 68 A1/A2 tekil metin; şimdiki ad, editörün genel geçer ad önerisi, açıklama, vitrin/reklam seçimi.
   - **Mehmet'in seçtikleri, adları olduğu gibi kalıyor:** Hindistan'a Buz Satmak (P05), Kar Maymunları (P20), Basamaktaki Ekmek (P11).
   - **Mehmet: "Yürüyemeyen Koşucu" adı kötü** (P14 Wilma Rudolph). Editörün önerisi "Yürüyemez Dediler"; Canlıda "Yürüyemez Dediler" (3 Ara).
   - **Kural (Mehmet):** Eylül adları ondan geçmedi. Vitrin ve reklam adları genel geçer, herkese çağrışım yapan adlar olsun. Ad değişikliği yalnız Mehmet'in seçtiği metinlerde, seçtiği adla.
   - Kalan seçimler sayfadan okunacak; seçilenlerden kalite okumasına girmemiş olan (parti 1 dışı) yayından önce okumadan geçer.
   - **Marka kararı (Mehmet, 3 Ara):** başlıklar sürekli "Neden / Nasıl / Nereden" olmasın; keşif duygusu. 68 metnin tamamı için tek son başlık listesi; her birinde başlık, harf sayısı ve vitrin uygunluğu.
     - **Liste hazır (editör):** `raporlar/2026-12-03_baslik_listesi.md`, veri `veri_2026-12-03_basliklar/basliklar.tsv`.
     - 2 soru, 40 keşif, 13 gizem, 13 hikâye. En çok 28 harf; canlıyla çakışma 0.
     - 42'si 4 Ara gece, kalan 12 öneri 4 Ara akşam canlıya yazıldı.

X. **Kuyruk 39: Zayıf 15 kapağın yeniden üretimi (ekibin işi; Mehmet, 3 Ara akşam)** · Mehmet: "bunları tekrar üretmesi için ekibe not yaz. ekip üretir görselleri. ama bunlar düzelene kadar da devam edelim. böyle yayın sorun olmaz. yenileri üretilince de değiştirilir."
   - **Karar:** zayıf kapaklar yayını engellemez. Metinler bugünkü kapaklarıyla yayına alınabilir; yeni kapak gelince değiştirilir. Başlık listesindeki "kapak düzeltilmeli" durumu bu yüzden engel değil, not.
   - **Kim:** ekip (Dieter seçer ve kontrol eder). Üretim Leonardo'da, tarayıcı oturumuyla (`claude --chrome`); editörün VS Code oturumunda Chrome aracı yok.
   - **Liste ve sorunlar:** `raporlar/2026-12-01_kapak_uretimi.md` "Kabul edildi ama zayıf"; görüntüler "Sorunlu Kapaklar" sayfasında ve `veri_2026-12-01_kapaklar/zayif_ve_canli_yan_yana.png`.
   - **Öncelik:**
     1. **Yazı ya da rakam izi (4):**
        - pink-flamingos-are-not-pink (damga izi; vitrin adayı);
        - one-tree-a-whole-forest (silik imza; vitrin adayı);
        - boat-four-s1e3-ottos-own-rate (duvarda rakamlar);
        - where-that-feeling-binets-warning-about-iq (sahte başlık).
     2. **Görünüm (1):** why-do-they-make-skulls-out-of-sugar (gerçek kafatası gibi; şeker kafatası, renkli süslerle).
     3. **Tarife uymuyor (10):** the-blue-tongue, the-crow-and-the-mask, learned-helplessness, originals-hoppers-impossible-compiler, originals-tambora-took-the-summer, the-oldest-temple, komorebi, wild-facts-cold-water-feels-warmer, boat-four-s1e7-lina-in-seat-two, the-closed-country.
   - **Maliyet:** kapak başına 32 jeton, 15'i ~480 jeton (kalan 18.171). 1 ve 2 önce (5 kapak, ~160 jeton).
   - **Ölçüt (1 Ara yöntemi):** tek nesne, üst üçte bir boş, yazı ve yüz yok, tek vurgu rengi, tarifin kontrol satırı. Her üretimin 4 varyantı kontak tablosunda görülür, biri seçilir.
   - **Teslim:** `~/DailyEnglish-kapak/eylul/secilen/<slug>.jpg` aynı adla (1248×1704); eski dosya `eski/` altına taşınır, silinmez.
   - **Değiştirme (editör, Mehmet'in "yap"ıyla):** sunucu kapak klasörüne yükleme (832 px JPEG + WebP, kuyruk 25 yolu). Adres aynı kalırsa uygulama ve CDN önbelleği eskiyi gösterebilir; dosya adına sürüm eki (`<slug>-v2`) ve `ImageUrl` güncellemesi, yedek ve geri alma ile.

Y. **Kuyruk 40: İçerik kalite kontrolü, parti 2 (49 başlangıç metni; Mehmet, 3 Ara akşam: "şimdi kalite kontrol işlerini hallet")**
   - **Kapsam:** başlık listesindeki 68 A1/A2 metninin parti 1 dışındaki 49'u. 16'sı 27 Kas pilotunda okunmuştu ama düzeltilmemişti; tutarlılık için onlar da yeniden okunuyor.
   - **Yöntem (parti 1 ile aynı):**
     1. betik (cümle uzunluğu, kısa cümle oranı, bağlaç, edilgen, perfect);
     2. kör okur (seviyeye uygun Türk yetişkin);
     3. uzman düzeltme (Charles, Paul, Tomris; okunabilirlik kuralları 1–7, olgu kontrolü);
     4. düzeltmelere bağımsız göz.
   - Metin başına üç ayrı `claude -p` (sonnet) okuması, 4 işçi; hat `~/DailyEnglish-kapak/kalite/parti2/` (`isci.sh`, `kos.sh`, çıktı `kor/ uzman/ bagimsiz/ betik/`). Başladı 3 Ara 21:29.
   - **Sonra:** editör birleşik raporu yazar (metin başına karar, düzeltme tablosu, olgu şüpheleri). Mehmet onaylar. Ardından kapalı metinlere yazma betiği.
   - **Etkisi:** değişen cümlelerin balonları (tur06) ve quiz soruları yeniden kontrol edilir; değişen cümlenin anahtarı değiştiği için o cümlelerin tur06 balonu düşer.
   - **Bitti (4 Ara 00:30):**
     - 49/49 metin rafında kalıyor;
     - 304 öneriden 282'si uygulandı, 18'i reddedildi, 5'i ekibe bırakıldı;
     - 43 metinde olgu doğrulaması gerekiyor.
     - Rapor `raporlar/2026-12-04_metin_partisi_2.md`, veri `veri_2026-12-04_parti2/`. Canlıya yazma Mehmet'in onayıyla.
   - **Olgu kontrolü bitti (4 Ara):**
     - 132 iddia: 79 doğru, 43 yaklaşık, 6 yanlış, 4 kaynaksız; 55 cümle düzeltildi.
     - Quizde 72 açıklama, 6 soru ve 9 cevap yeni metne uyduruldu.
     - Betik `MigrationScripts/EylulParti2Metin_2026_12_04.sql` (+ `_REVERT`, yedek tablolar).
     - Ardından değişen cümleler için gloss partisi (tur07) gerekiyor; metinler açılmadan önce.
   - **Parti 2 canlıda (4 Ara gece, Mehmet'in genel onayıyla).**
   - **Parti 3 (B1–C1 tekil 56 metin) canlıda (4 Ara ~16:00):** 36 metin değişti, 16 olgu cümlesi düzeltildi, 10 quiz açıklaması ve 1 soru, 62 balon taşındı. Betik `EylulParti3Metin_2026_12_04.sql` (+ `_REVERT`). Rapor `raporlar/2026-12-04_kalite_parti3.md`.
   - **Parti 4 (4 dizi, 26 bölüm) canlıda (4 Ara ~17:30):** 25 metin değişti (117 öneriden 104'ü uygulandı); 14 quiz açıklaması, 3 soru, 3 cevap; 22 balon taşındı, 15'i düştü. Editör iki birleştirme hatasını düzeltti: ch5'te bağımsız gözün sıra değişikliği iki cümleyi tekrar ettirmişti (özgün sıra geri geldi); ch2'deki yard → pen geri alındı ("pen" A1 okura "kalem", ch3 ve ch5 hâlâ "yard" diyor). Ördek kuluçkası üç hafta → dört hafta. Betik `EylulParti4Metin_2026_12_04.sql` (+ `_REVERT`); yerel özgün metinler yazmadan önce canlıyla md5 eşleşti.
   - **tur07 balonları canlıda (4 Ara gece):** parti 2–4'te değişen 529 cümle, 274 öneri; kör kontrolde 195 kabul, 76 aynı, 3 ret. Editör örnekledi: ondalık yılların "s"si için 7 satır çıkarıldı (üç farklı karşılık vardı, balon gereksiz); "would be done" -irdi → -ecekti. **188 satır**, kaynak `eylul-tur07b-1204` (`eylul-tur07-1204` parti 2'den taşınan 120 satırı tutuyor). Betik `EylulTur07ContextGlosses_2026_12_04.sql` (+ `_REVERT`); yalnız kapalı metinler, canlıyla çakışma 0. Kalite hattının metin tarafı bitti.

Z. **Kuyruk 41: Yeni metin bildirimi (E6) açılış gününe baksın (kod; PR #38; yayın "yap" ile; 3 Ara gece)** · Mehmet: "yeni metin gelince bildirim işi vardı, onu yapalım"
   - **Bulgu:**
     - E6, kaydı okurun bugününde oluşturulmuş metne bakıyordu. Kapalı yüklenip sonra açılan Eylül metinleri hiç "yeni" sayılmıyordu; 3 Ara'da açılan 8 metin için de gitmedi.
     - Geri dönüş bildiriminin "Bu hafta N hikâye eklendi" sayımı (E13) da aynıydı.
   - **Düzeltme (PR #38):**
     - `ReadingTexts.PublishedAt` sütunu (boş olabilir; boşsa kayıt tarihi geçer, mevcut metinler etkilenmez);
     - yönetim panelinden açılınca otomatik doluyor;
     - E6 ve E13 bu tarihe bakıyor.
     - 4 yeni test, takım 1.898 geçti.
   - **Mehmet'in kararı gerekiyor:**
     - **Karar (Mehmet, 4 Ara): 2 gün, kime aynı kalıyor.** PR #46 birleşti (`b6cf891`).
     1. **Bekleme süresi:** bugün aynı kişiye 7 günde bir E6. Günde bir yeni metinle okur haftada birini duyar. Editörün önerisi 2 gün.
     2. **Kime:** E6 yalnız metni bugün açabilen (Premium ya da ücretsiz havuz/yolculuk metni) ve ilgi alanı metnin kategorisiyle eşleşen okura gidiyor. Ücretli metinler yalnız Premium ve deneme okurlarına (~15 kişi) duyurulur. Okuma yolculuğu ve ücretsiz metin stratejisiyle birlikte düşünülmeli.
   - **Birleşince:** editör betiklerle açılan metinlerde `PublishedAt = now()` yazar; 3 Ara'da açılan 8 metin için tek satırlık veri düzeltmesi.
   - **Canlıda (4 Ara 00:12; Mehmet: "onaylandı devam et"):** PR #36 (`e9829ff`), #37 (`4b85e98`) ve #38 (`455538c`) birleşti. Migration `AddReadingTextPublishedAt` uygulandı, sağlık 200.
   - 8 metnin `PublishedAt` betiği (`EylulPublishedAt8_2026_12_04.sql`) 4 Ara gece canlıya yazıldı.

### BU HAFTA (30 Kas – 6 Ara) · Mehmet, 30 Kas 00:32: "Bu işlerin hepsi bir haftaya hallolmalı. Hemen sıraya koy ve işlemlere başla."
> Bu söz 14–19'daki **kod işleri** için onaydır (envanterin "onayınla başlar" dediği kayıt aracı ve ElevenLabs düzeltmeleri dahil). Değişmeyen sınır: **canlıya yazma, sunucu yayını, para harcatan çağrı ve silme** öncesinde editör yine durur, Mehmet'e kısa bir "yap?" sorar (ne, kaç satır, maliyet, geri alma). Kod işleri ayrı dallarda, testli; aynı anda en çok bir ağır iş. Bu grup "Önce"den de öndedir; sıra 14 → 15 → 16 → 17 → 18 → 19.

14. **Sabah sayımı (salt okuma; her gün ilk iş, 10 dakika)** · çıktı: `raporlar/2026-11-30_sabah_sayimi.md` (sonraki günler aynı adla, tarihli)
   Ödeyen müşteri ve süren denemeler (yalnız yayın sonrası gerçek satış; promosyon, testçi hariç) · kayıt 31'in denemesi (28 Kas 01:13) ücrete döndü mü, kayıt 34 (1 Ara) · dünkü yeni müşteri iOS/Android · Android'de derleme 50'deki müşteri sayısı (yayına ulaştı mı) · dünkü #abonelikler olayları. Rakamlar tablo.

15. ~~Santorini A2 ilk metni~~ · *Değişti ve bitti (30 Kas, Biten'de).* Mehmet (29–30 Kas): "Santorini değil … güzel metin olsun, ilgi çekici." A2 ilk metni **1037 Eiffel** (A2 için sadeleştirildi, Mehmet dinleyip onayladı). Santorini'nin bayrağına dokunulmadı.

16. **Kayıt aracı Eylül paketine (kod; hedef Çar 2 Ara deneme, Per 3 Ara tam yerel)** · envanter 8.3 · çıktı: `raporlar/2026-12-02_kayit_araci.md`
   1. Altı ayrıştırma düzeltmesi: `Level` alanı · `# HİKÂYE n ·` ile çok kayıtlı dosya · D/Y cevabı `✓` · boşluk doldurma şıkları `✓` · soru sonundaki `*(...)*` etiketi · üç sütunlu kelime tablosu (seviye boş kalır, A1 yazılmaz; boş bırakılır ve raporda sayılır). "Cities" kategorisi: yeni kategori açma, en yakın mevcut kategoriye eşleme listesini rapora yaz (ekip seçer).
   2. Testler: her düzeltme için en az bir; özellikle D/Y cevap anahtarı (185 soru ters girmesin).
   3. Alan raporu: 159 metin × alan, "okundu / boş"; seviye dağılımı 42+8/47/33/11/18 tutmalı.
   4. Yerel deneme: üç dosya (biri çok kayıtlı, biri bölümlü, biri D/Y ağırlıklı); uygulamada bir metin açılıp quiz çözülür.
   **Ekip düzeltmeleri (30 Kas):** parti 1'in 20 A1 metni `raporlar/veri_2026-11-30_parti1/metinler_duzeltilmis.md`'deki gövdeyle yüklenir, paket dosyasındakiyle değil (Mehmet onayından sonra; onaya kadar paket gövdesiyle yerel deneme serbest). Sonraki partiler aynı düzende `veri_<tarih>_partiN/` altında gelecek. Çift kayıt: "It Wasn't Always Like This" için `Teslim 16 Eyl 2026/Merak Serisi…` dosyaları esas; `TESLIM - It Wasnt Always Like This (16 Eyl 2026)/` klasörü yüklenmez.
   5. Tam yerel yükleme (159, `IsActive` = hayır). İki ad çakışması ("The Wrong Key" 830, "The Second Page" 958): yeni metinlere geçici ad, ekip kesin adı verir.
   **Durum (30 Kas 05:15):** 1–3 bitti (`raporlar/2026-12-02_kayit_araci.md`, alan raporu `veri_2026-11-30_kayit_araci/`). 159/159 okunuyor, seviye dağılımı tutuyor, 135 D/Y artık doğru, 16 test. Kod `feat/importer-september-format` dalında, commit yok. Ekibe iki soru: "Cities" → Culture mı Travel mı; çoktan seçmelilerin %67'sinde doğru şık B. Sırada 4 (yerel deneme).
   **Durum (30 Kas 09:00):** 6 (canlıya kapalı yükleme) **bekletildi.** Mehmet: önce eksikler, sonra dil ekibi, sonra diğer işler. Betik hazır ve yerelde provalı (`ImportEylul2026_2026_11_30.sql`, PR #32). Başlangıç işareti paketten alınmıyor (Mehmet). 159 Türkçe ad ve açıklama taslağı dil ekibinde (`raporlar/2026-11-30_eylul_adlar_gozden_gecirme.md`). Dil ekibi "tamam" deyince adlar ve açıklamalar yükleme betiğine eklenir, sonra Mehmet'e "yap?".
   **Durum (30 Kas 08:00):** 5 bitti: yerel veritabanında 157 metin kapalı (155 + 2 kitap), 915 soru tek doğru cevaplı, boşluk doldurmalar çoktan seçmeli (Mehmet'in sözü). Owens ve Zatopek kitaplarının özeti 500 karakteri aşıyor, ekip kısaltmalı. Ekibe sorular: 19 metinde başlangıç paketi işareti (Onions Are Not Sad A1 ilk metni olur), dizi bağlantısı, parti 1 gövdeleri Mehmet onayında. Sırada 6 (canlıya kapalı yükleme, "yap" gerekir).
   **Durum (30 Kas 07:00):** 1–4 bitti, kod PR #32'de (birleştirilmedi). Yerel sunucuda misafir hesapla metin açıldı, quiz çözüldü: D/Y anahtarları doğru, kitabın 14 bölüm quizi ayrı. `.env` yerele çevrildi (Mehmet'in sözü). Ekibe yeni soru: 52 boşluk doldurma sunucuda hiç sorulmuyor; çoktan seçmeli olarak mı yüklensin? Sırada 5 (tam yerel yükleme).
   6. **Canlıya kapalı yükleme (Cum 4 Ara hedef):** yalnız Mehmet'in "yap"ıyla. Yayın (etkinleştirme) bu işte yok; metin metin, kalite kapısından geçenler ekibin listesiyle.

17. **ElevenLabs yolunu düzelt (kod, ayrı dal; canlıya yalnız "yap"la; hedef Per 3 Ara)** · envanter 8.3 "ElevenLabs yolu"
   Önbellek araması metinle ve sesle doğrulansın (Google yolundaki gibi; başka sesin klibi dönmesin) · ses bazında yalnız toplu üretim · komşu cümle bağlamı (`previous_text`/`next_text`) · güncel model seçimi (ayar) · **maliyet kaydı Google TTS ve ElevenLabs için** (`ExternalApiCost`; Google ayda 1 milyon karakter ücretsiz, sonrası milyon başına 30 $). Testler.
   Ardından deneme: **para harcatır, önce Mehmet'e sor** (plan, tahmini tutar). 20 cümle, 3–4 ses adayı, canlıdaki donmuş üç metinden aynı paragraf (Santorini, 1032, 916). Tek cümle yenileme testi. Dinleme dosyaları Mehmet'e; seçim onun.

18. **Kapaklar: yol ve deneme (hedef Cum 4 Ara ilk 20)** · çıktı: `raporlar/2026-12-03_kapaklar.md`
   1. Salt okuma: `tools/cover-generator/` bugün ne üretiyor, hangi servis, birim maliyet, ticari lisans (resmî sayfa linkiyle); paketteki 151 kapak tarifi kullanılabilir mi.
   2. Kapakları R2'ye taşıma betiği (envanter: uygulama güncellemesi gerektirmiyor), yedekli `ImageUrl` güncellemesi; önce yerelde.
   3. *Aşıldı (2 Ara, editör):* 146 Eylül kapağı Leonardo'da üretildi ve canlıda (kuyruk 25). Jeton 18.171, o günden beri harcama yok. Kalan Leonardo işi iki karara bağlı: zayıf 15 kapaktan hangileri yeniden (Dieter ve Don, `veri_2026-12-01_kapaklar/`) ve Big Questions + One Sitting'in 15 kapağı (480 jeton). İkisi de tarayıcı oturumu ister (`claude --chrome`); VS Code oturumunda Chrome aracı yok.
   ~~3. **10 kapaklık deneme: para harcatır, önce Mehmet'e sor.** Rafta mevcut kapaklarla yan yana görüntü (Dieter ve Don bakar).
   4. Onaylanırsa ekibin ilk parti listesindeki 20 metin.

19. **Yeni yıl ve kampanya soruları (salt okuma; sabah toplantısı için, bugün)** · çıktı: `raporlar/2026-11-30_yeni_yil_kod_cevaplari.md`
   1. 31 metinlik "Ocak" yolculuğu mevcut `Journeys`/`JourneyStops` ile kurulabilir mi; günlük kilit, seri, "Gün 7/31" bildirimi için ne eksik (kod mu veri mi).
   2. App Store tanıtım teklifi / teklif kodu ve Play promosyonu: uygulama bugün hangisini gösterebiliyor; yıllık planda süreli teklif ekranda nasıl görünür.
   3. Kampanya bağlantıları: `ct=bio|hikaye|devam|ocak` ve Play UTM; bio yönlendirmesi parametreyi mağazaya taşıyor mu; kaydı nerede görürüz.
   4. Uygulama içi yorum penceresi: kod koşulları, bugüne kadar kaç kez istendi; olumlu an (metin bitişi, quiz tam puan) için ne gerekir.

> **Sıra kuralı (28 Kas, ekip):** "kuyruğu çalıştır" denince editör numara sırasına değil bu gruplara bakar. "Önce" bitmeden "Sonra"ya geçmez; "Bekliyor" altındakileri koşulu yazılmadan yapmaz. Her işin numarası değişmez (raporlar numarayla gönderme yapıyor). Oturum sınırına yaklaşınca yarım işi bırakmaz; bitirdiğini Biten'e yazar, kalanı not eder.
> Bekleme nedenleri: 5 köprü reelinin metinleri belli değil · 6 ekip hikâyesiz metinleri vermedi · 7 panel oturumu Mehmet'te.

20. **Analitik incelemesinden (30 Kas 20:30; salt okuma + bir kod işi)** · gerekçe `raporlar/2026-11-30_analitik_incelemesi.md` · çıktı: aynı raporun sonuna "Editör cevapları" bölümü
   1. **Tanıtım kaybı:** müşteri hesaplarında (testçi hariç, 11 Kas'tan beri) `onboarding_started` → `onboarding_completed` arasında hangi adımda kaç kişi bırakıyor (`onboarding_step` adım parametresiyle), iOS/Android ayrı. GA'da %21 kayıp görünüyor.
   2. **`next_reading_skipped_no_catalog`:** müşterilerde kaç kez, hangi `surface`'te (finish_ceremony / reading_quiz_result / vocab_quiz_result / assessment_report / level_measure); kaçı kullanıcının **ilk** bitirdiği metin.
   3. **Başarısız satın alma:** `purchase_failed` 3 olay, 1 kullanıcı: hata kodu (STORE_NOT_READY / mağaza hatası / RECEIPT_MISSING), platform, müşteri mi, sonra satın aldı mı.
   4. **Ödeme ekranı nerede görülüyor:** `paywall_shown` müşterilerde yüzeye göre (tanıtım sonu, limit, kilitli metin, kampanya…) ve her yüzeyde `purchase_started` oranı.
   5. **Android açılmayan yüklemeler:** Play'de 28 günde 173 edinme / 99 ilk açılış. Mağaza girişleri kaynak bazında (Instagram `bio`, `hikaye`, arama, diğer) edinme ve ilk açılış; fark hangi kaynakta. Play Console'dan okunur (Chrome'da `/u/1/`).
   6. **Kod (onaylı, 30 Kas 00:32 sözü; ayrı dal, testli, sonraki derlemeye):** "sıradaki metin" kartı katalog bellekte değilse çizilmiyor (`next_reading_card.dart:68-73`, `book_list_view_model.dart` `hasCatalog`). İstenen: kart açılırken katalog yoksa yüklemeyi başlat; yüklenene kadar kartın yerinde küçük bekleme göstergesi (yer zıplamasın); gelince öneri; yükleme başarısız ya da öneri yoksa bugünkü gibi atla ve `next_reading_skipped_no_catalog` say (yeni parametre `reason`: `load_failed` / `empty`). Yeni olay: `next_reading_catalog_loaded` (bekleme süresi ms). Kilitli kitap önerilmez kuralı aynen kalsın. Ölçü: atlanma oranı bugün %24 (61 / 258), hedef %5'in altı.

21. **Açıklamaların metinle tutarlılığı: editörün bağımsız kontrolü + canlı döküm (salt okuma)** · eklendi 30 Kas 22:10 · Mehmet (22:01): "Editörün açıklamaları da incelemesini iste. Açıklamalar içerikle tutarlı olmalı." · çıktı: `raporlar/2026-12-01_aciklama_tutarliligi_editor.md`
   1. **Eylül paketi, 159 Türkçe açıklama** (`veri_2026-11-30_eylul_adlar/adlar_aciklamalar.tsv`, dil ekibinin son hâli): her açıklamayı metnin **tamamına** karşı oku (bölümlü kitaplar dahil). Metinde olmayan ya da çelişen sayı, tarih, ad, yer; sonu ya da sürprizi ele veren cümle; anlamı bozuk cümle. Bulunanları tabloya yaz (no, sorun, metinden kanıt, önerilen hâl); TSV'yi **değiştirme**, dil ekibi son kararı verir. Dil ekibinin 4 turdan geçirdiği bir metne ikinci bağımsız göz; "sorun yok" da sonuçtur, sayıyla yaz.
   2. **İngilizce açıklamalar (`DescriptionEN`):** uygulamada nerede ve kime görünüyor (koddan; 21 Kas notu: uygulama İngilizce kullanılırken, boşsa Türkçesi). Eylül'deki 81 İngilizce açıklama da özetten mi yazılmış; görünüyorsa aynı kontrol.
   3. **Canlıdaki 287 metnin dökümü:** kimlik, seviye, İngilizce ad, Türkçe ad, TR ve EN açıklama, merak cümlesi ve **metnin tamamı** (dizi bölümleri ve kitap bölümleri dahil), `veri_2026-11-21/A2_metinleri.md` biçiminde, seviye başına bir dosya: `raporlar/veri_2026-12-01_canli_metinler/`. Ekip A1, A2 ve 14 B1 metni 21–27 Kas dökümlerinden şimdi denetliyor; **B1'in kalanı, B2, C1, C2 eksik.** 28–30 Kas'ta değişen metinler (Santorini, 127, 140, 1032 vb.) güncel hâliyle.

22. **Canlıdaki 31 açıklamanın düzeltilmesi (canlıya yazma; Mehmet'in "tamam"ından sonra, yine bir kez sor)** · gerekçe `raporlar/2026-11-30_canli_aciklama_denetimi.md` · veri `raporlar/veri_2026-11-30_canli_aciklama/once_sonra.tsv`
   `DescriptionTR`, `DescriptionEN` (sonra sütunu doluysa) ve 3 satırda `SubtitleTR`. Önce yedek ve geri alma betiği; "önce" sütunu canlıdakiyle aynı değilse o satırı yazma, rapora yaz (21 Kas'tan beri değişmiş olabilir). Doğrula: 31/31.

### Önce (bu sırayla; 1. hafta yol haritası)
10. *Bitti (28 Kas), Biten'de.*
11. *Bitti (28 Kas), Biten'de.*

12. *Bitti (28 Kas), Biten'de.*

13. **Santorini (1036): metin değişikliği ve aynı sesle güncelleme** · eklendi 28 Kas 12:55 · Mehmet (12:50): "değişiklikleri yaptıktan sonra ses dosyaları da güncellenmeli. Aynı ses dosyaları ile güncellenebilir. Şu an Santorini sesi fena değil." · metin: `raporlar/2026-11-28_a2_baslangic_adaylari.md`, "Son hâl" · çıktı: `raporlar/2026-11-28_santorini_degisiklik.md`
   **Durum (28 Kas 13:45):** 1–5 bitti, canlıda (Biten'de). 6: Mehmet uygulamada dinledi, "metin olmuş, sesler tamam" (28 Kas). Kalan yalnız 7 (başlangıç metni, ayrı adım, Mehmet'in kararı). Mehmet (28 Kas): Santorini B1 ve üstünün ilk metni olmasın; B1 için daha uygun bir parça seçilsin. 1032 B1 başlangıç metni oldu (29 Kas, Biten'de); Santorini kararı artık yalnız A2'yi etkiler.
   1. Hazırlık (12.1 ve 12.2 ile birlikte, yalnız okuma): metnin bugünkü sesi hangi sağlayıcı ve hangi ses (ses kimliği, hız); kaç cümle değişiyor, kaç klip yeniden üretilecek, kaç klip olduğu gibi kalacak; karakter sayısı ve tahmini maliyet. Dosya adı (özet) şemasının aynı kaldığını bir cümlede doğrula, yoksa değişmeyen cümleler de boşuna yeniden üretilir.
   2. **Ses kuralı:** yeni cümleler bugünkü sesle (aynı sağlayıcı, aynı ses, aynı hız) üretilir. Başka ses ya da ElevenLabs yok. Değişmeyen cümlelerin klipleri korunur.
   3. Ses kullanıcı metni açınca anlık değil, **önceden** üretilir; ardından hizalama betiğiyle kelime zamanlaması çıkarılır. Metin, bütün cümlelerin sesi ve zamanlaması hazır olmadan okura bu hâliyle açılmaz.
   4. Kelime anlamları ve quiz: değişen cümlelerde balon anlamı ve quiz soruları yeni metne uyuyor mu; uymayanlar listelenir ve düzeltilir (eski "ring", "mouth", "crater", "eruptions" geçen soru ya da anlam kalmasın).
   5. Önce yedek (eski metin, eski klip kayıtları), sonra canlıya yazma. **Canlıya yazmadan ve klipleri canlıya taşımadan önce dur, Mehmet'e "yap" diye sor.**
   6. Doğrulama: uygulamada metin baştan sona dinlenir; değişen cümlelerde ses ile vurgu uyumlu mu, cümle geçişlerinde ses farkı duyuluyor mu. Görüntü ya da kısa kayıt.
   7. Başlangıç metni değişikliği (A2 okurun ilk metni Santorini) **ayrı adım**: 12.2'nin cevabıyla, yine Mehmet'in "yap"ıyla. Ses ve metin hazır olmadan başlangıç değişmez.

### Sonra (sıra serbest, yer kalırsa)
1. **27 Kasım akşamı: `copy_v4` ikinci bakış** · sabah kontrolü yapıldı (Biten'de). Asıl hacim 20:00–21:00'de: seri bildirimleri (E1, E2) ve "son hatırlatmamız"tan sonra susma kuralının kayıtta görülmesi.
   **10 Aralık: ölçüm** · `raporlar/2026-11-26_editor_canli_sayimlar.md` bölüm 6'daki tablo `copy_v4` için metin anahtarına göre; `copy_v2` tabanıyla yan yana. `copy_v3` yalnız 26 Kasım akşamı gitti (59 gönderim); karşılaştırmaya girmez.
2. **Tutunmanın sürüme göre ayrımı** · Android 7. gün dönüşündeki sıçrama (16 Kasım haftası, 8/53) 1.0.4 (47) ile mi geldi.
   **Cevap (4 Ara, editör; `UserEvents`, ilk olayın sürümüne göre, Android müşteri):** Hayır. 16 Kasım haftasının 8 dönüşünün 8'i de 1.0.2 (45) ile gelenlerden (8/57). 1.0.4 (47) ile gelenlerde 0/12, ertesi hafta 1/11. Sıçrama sürümden değil; o haftanın kitlesi ya da içeriğiyle ilgili. Veri noktası küçük (12 ve 11 kişi): ders değil, hipotez.
3. **"Hiç olay göndermemiş" 35 müşteri** (11–25 Kasım) · onboarding'i bitirmiş görünüp olay göndermeyen hesaplar: platform, sürüm, hesap açılış yolu; ölçüm kaybı mı, gerçek terk mi.
   **Cevap (4 Ara, editör; canlı veritabanı):**
   - Bugün 29 hesap; 6'sı sonradan olay gönderdi. 15 iOS, 14 Android; hepsi `implicit_anonymous`, yani uygulamanın sessizce açtığı hesap.
   - 18'i onboarding'i bitirmiş, 8'i okumuş, 19'unun ödeme ekranı olayı var. Ödeme ekranı olayları kişi başı ortalama ~24 saate yayılıyor; uygulama birden çok oturum çalışmış.
   - Bu 29 hesaptan sunucuya hiç olay paketi (`ProcessedEventBatches`) gelmemiş, ama ödeme ekranı olayları (ayrı uç) gelmiş.
   - **Sonuç:** en az 19 hesapta ölçüm kaybı var, terk değil. Olay paketi hiç gönderilememiş. Kalan 10'unda hiç iz yok; gerçek terk ya da açılışta çökme olabilir.
   - Sürüm bilgisi ödeme olaylarında da boş; hangi derleme olduğu bilinmiyor.
   - **Sonraki adım (kod, istemci):** olay paketinin ilk gönderimi neden düşüyor? Örneğin oturum açılmadan gönderim, ya da 401 sonrası kuyruğun atılması. Etkisi: 11–25 Kasım tutunma ve onboarding oranlarında bu hesaplar "hiç gelmedi" sayılıyor. Veri noktası 19.
4. **Denemeden kalanlar (koddan)** · deneme yenilenmeden bitince kullanıcının gördüğü ekran; "Aylık planla başla" teklifinin bu durumda çıkıp çıkmadığı; kayıt 34'ün hangi ekrandan satın aldığı.
   **Cevap (4 Ara, editör):**
   - Deneme bitince özel bir ekran yok. Hesap ücretsize döner; bitişten önce yalnız ≤48 saat kala tek seferlik hatırlatma var (`home_page.dart` `_checkTrialEnding`).
   - "Aylık planla başla" yalnız yıllık satın alma vazgeçilince ya da düşünce aynı ödeme ekranında çıkıyor (`premium_paywall_page.dart` `_offerMonthlyAfterYearlyAttempt`). Deneme sonunda çıkmıyor.
   - 34 "yolculukta sonraki durak" kilidinden almış (`journeyNext`): 24 Kas 16:39, ilk ödeme ekranından 8 dakika sonra.
   - Biten 5 denemenin (23, 28, 34, 36, 37) hiçbiri bitişten sonra uygulamaya dönmemiş (olay 0). Deneme sonrası ekran bugün kimseye ulaşmazdı; geri kazanım bildirimle olmalı (veri noktası 5).
9. **Kartta görünmeyen beş Türkçe ad: kalan tek adım görüntü** · adlar canlıda (27 Kas 15:01, Biten'de). Kalan: uygulamada beş kartın Türkçe adının göründüğünün görüntüyle doğrulanması.
8. **Kartta görünmeyen adlar ve adsız dizi kartı (önce doğrula ve taslak; kod sonraki derleme)** · eklendi 26 Kas 21:30 · `raporlar/2026-11-26_kartta_gorunmeyen_adlar.md`.
   a) Doğrula: mağazadaki 1.0.4 (50)'de `BookTitleLines.maxTrChars = 28` kuralı ana sayfa raflarında, keşifte ve kütüphanede aynı mı; başka hangi ekran Türkçe adı uzunluğa göre gizliyor ya da kesiyor (yolculuk sayfası, bitiş kartı, kapak, bildirim)? Her yer için sınır ve davranış tablosu.
   b) Game Day dizi kartı: kapak resminde ad var mı, resim yükleniyor mu? Kapağında ad olmayan başka dizi var mı (hepsinin listesi)?
   c) Taslak görüntü (kod değil, ayrı dal): Türkçe ad iki satıra kadar sarılır ve hiç gizlenmez; dizi kartında kapağın altında dizi adı. SE 3 ve büyük yazıda, en uzun gerçek adlarla (34 karakter). Dieter ve Don bakacak.
   **a cevabı (4 Ara, editör; derleme 50 kodu, `9e7d7688`):**
   | Yer | Türkçe ad | Uzun ad (>28) |
   |---|---|---|
   | Ana sayfa rafları, kütüphane (`UnifiedBookCard` → `BookTitleLines`) | tek satır | **hiç çizilmiyor** |
   | Metin ön izleme sayfası | sınırsız, sarılıyor | tam görünüyor |
   | Paylaşım kartı (ön izleme ve bitiş) | 2 satır | "…" ile kesiliyor |
   | Yolculuk bitiş paneli | yalnız `DescriptionTR` boşsa yedek kanca | küçük ekranda, "yarın" durumunda kesilebilir |
   | Ana sayfa vitrini (hero) | gösterilmiyor | — |
   | Okuma sayfası | yalnız paylaşım kartında | yukarıdaki gibi |
   Uzunluğa göre gizleyen tek yer raf kartı. Derleme 51'de (PR #6) iki satıra sarılıyor, gizlenmiyor.
   **b cevabı (4 Ara, editör; canlı `Series`, 12 açık dizi, kapaklar indirildi):**
   - Game Day kapağında dizi adı üstte küçük harfle var, resim yükleniyor; ama büyük yazı "Second Half", yani bölüm adı. Kapak dizinin değil bir bölümün kapağı.
   - Aynı durum 8 dizide: Game Day, Signal, Wild, Passport, Why?, The Lighthouse Letters, The Lending Library, Room 214. Dizi adı yalnız üstteki küçük satırda; büyük yazı bölüm adı.
   - **Spotlight** kapağında hiç yazı yok (sahne resmi). Kartta adı görünmüyor; 8'in asıl örneği bu.
   - Dizi kapağı gibi olanlar 3: Coffee Shop Stories, New in Town, Second Chances ("Season 1").
   - Öneri (kod, derleme 52): dizi kartı kapağın altına dizinin adını (`TitleTR` varsa o da) yazsın; kapaktaki yazıya güvenmesin. Ya da 9 kapak dizi kapağı olarak yeniden üretilsin (kapak hattı `raporlar/2026-12-01_kapak_uretimi.md`). **Karar (Mehmet, 4 Ara): kart.** Flutter PR #8 birleşti (`0aae6c4`), tam test takımı geçti; derleme 52 ile gelir.
   d) Canlıda Türkçe adı 28 karakteri aşan metinlerin güncel listesi (kimlik, ad, uzunluk, erişim).
   **d cevabı (4 Ara, editör):** 22 metin; 21'i ücretli, 1'i ücretsiz (1037 Yıkılmak İstenen Eyfel Kulesi, 29). En uzunları 34 harf: 1033 Shakespeare: Kelime İcat Eden Adam, 1009 Yıldızları Sayan Hükümdar Uluğ Bey. Kartta iki satıra sarma (Flutter PR #6) 4 Ara'da güncel main üzerinde testleri geçti ve birleşti (`cff74aa`), derleme 51 ile gelir; o derlemede bu 22 ad gizlenmez.

### Bekliyor (koşulu gelmeden yapma, atla)
5. **Köprü denemesi için doğrulama** · reelde kullanılacak metinler belli olunca: uygulamada gerçekten ücretsiz okunabiliyor mu.
6. **Bildirim metinleri, hikâyesiz hâller** · ekip E7, E9–E14 ve E11 için hikâyesiz metin verirse (ya da "gitmesin" derse) uygulanır; D1–D4'te dokununca Profil için derleme 51 ihtiyaç tanımı.
7. *Bitti (4 Ara gece): panel mantığı veritabanında çalıştırıldı; müşteri kapsamında ücretli 7, deneme 10, ödeme bekleyen 0, erişimi süren 17, editör sayımıyla aynı. "Tümü" kapsamı 23 (3 test, 2 promosyon, 1 iade). Hata yok.*

### 65. E-posta ile hesaba geçişte doğrulama kodu ekranı açılmıyor (11 Ara, gerçek kullanıcı)
**Olay:** Misafir kullanıcı (6eecef5c…, Android 1.0.4+50) 19:09'da e-posta ile hesaba geçti. Kod maili gitti; uygulama yalnız "Hesabın oluşturuldu · Doğrulama kodu e-postana gönderildi" toast'ı gösterip ekranı kapattı (`registration_page.dart` ~344–360, `_upgradeVia == 'email'`). Kod girilecek ekran açılmadı; kullanıcı kodu yanıt olarak support@'a yolladı (reply_to = support, `EmailSettings.cs:37`). Sunucuda `emailConfirmed: false`; olay kaydında `/verify-email` hiç açılmamış.
**İstenen:**
1. E-posta yoluyla geçişten sonra toast yerine doğrudan `VerifyEmailPage` açılsın (kod alanı odakta). "Sonra" ile kapatılabilsin; ana sayfa şeridi yedek olarak kalsın.
2. Kod alanında `autofillHints: [AutofillHints.oneTimeCode]` var mı bak; yoksa ekle (iOS mail kodunu klavyede önerir).
3. Doğrulama mail şablonuna (`EmailTemplates.cs`): "Bu e-postayı yanıtlamanıza gerek yok; kodu uygulamadaki E-posta Doğrulama ekranına girin. Ekranı kapattıysanız ana sayfadaki 'E-postanı doğrula' şeridine dokunun." satırı.
4. Ölçü: e-posta ile geçişlerde 24 saat içinde `emailConfirmed` oranı (önce/sonra).
**Yan bulgu:** aynı kullanıcının ilk okumasında (1037) 3 kez `audio_playback_issue: download_failed` (cümle 5, 8, 11). Tekil mi, yaygın mı: son 7 gün `download_failed` sayısı ve etkilenen kullanıcı.
**Sürüm:** 1 ve 3 küçük; 51'e sığarsa gir, sığmazsa 52. 3 sunucu tarafı, sürüm beklemez.

### 66. **[12 Ara akşam: SUNUCU HAZIR — #58 ve #65 master'la güncel, testler geçti, migration yok. Yayın 1.0.5+52 mağazada yayına girdiği gün (51 atlandı): #65 → #58 dalı, #58 → master, dağıtım. #58 tek başına master'a girmez (eski tutma grubu migration'ı kalır). Eski uygulamalarda bozulma yok; dizi bildirimi 50 ve öncesinde ana sayfaya düşer.]** [YERİNE GEÇTİ → `raporlar/2026-12-11_bildirim_sesi_yeniden.md` **§8 BİRLEŞİK SON LİSTE** (metinler; §6, §7 ve 10 Ara listesinin yerine geçer; kuyruk 46'nın bildirim metinleriyle tek iş) + §5 (iş tanımı, mizah maddesi hariç): TÜM bildirimlerin yeni sesi. Mehmet 22:04: "nasıl olması gerekiyorsa öyle yap". Canlıya yayın adımında Mehmet'e sor. Aşağısı geçmiş kaydı] E4 "Günün quizi" bildirim metni (Mehmet 11 Ara 21:14, kendi telefonuna geldi; sunucu işi, sürüm beklemez)
**Şimdiki:** başlık "Günün quizi", gövde "{n} kısa soru geldi. Canın isterse bir dene." (`PushText.cs:73-77`). "Canın isterse" çekingen: Bildirim kuralı 7'ye aykırı; 2 Ara taramasında da işaretlenmişti, değişmemiş (bağımsız değerlendirme İ10).
**2 Ara önerisi elendi:** "Okuduklarını pekiştirir" doğru değil: günün seti herkese ortak, okunan metinden gelmiyor (kural 8, söz tutulur).
**Yeni metin (tur 3; Mehmet 21:51: "bu ses fazla pazarlamacı mı oldu?").** Tur 2'nin üç gövdesi elendi: "tam puan senin olabilir" (gaz), "kaç yeni kelime kazanacaksın?" (reklam sorusu), "daha iyisi geliyor" (tutamayacağımız söz). His başlıktaki kişisel bilgiden doğar, gövde sade bir davet:
| Durum | Başlık (≤22) | Gövde |
|---|---|---|
| Quiz serisi ≥3 gün (öncelikli) | "Quizde {n}. gün" | "{n} gündür bırakmadın. Bugünkü 10 soru hazır." |
| Dün 6–10 doğru | "Dün 10'da {s}" | "Bugünkü 10 soru hazır." |
| Dün 0–5 doğru, dün çözmedi ya da ilk kez | "Günün quizi #{no}" | "10 soru, 2 dakika. Bugünkü set hazır." |
**Tur 4 (Mehmet 21:55: "bu mesajlar yeterli mi, olması gereken ton bu mu?").** Başlıklar kalır. Gövde tek cümle olunca her gün aynı ve kuru; gövde 3 cümle arasında döner (aynı kişiye üst üste aynısı gitmez):
1. "Bugünkü 10 soru hazır."
2. "Çay demlenene kadar biter: 10 soru." (2 dakika iddiası kartla aynı)
3. "Bugünün kelimelerinden biri: {kelime}. Gerisi quizde." ({kelime} günün setinden, A1–A2 olanlardan; Türkçesi verilmez)
Seri satırında gövde: "{n} gündür bırakmadın." + yukarıdakilerden biri.
**Ölçü:** E4 dokunma oranı, gövde başına; 2 hafta. Taban: şimdiki "Canın isterse" metninin son 14 günü (editör çeker). En düşük gövde düşer.
**Nassim:** dünkü skor kullanıcı bazında sunucuda var mı (günlük quiz sonucu tablosu)? Yoksa yalnız ikinci gövde kullanılır. "2 dakika" ana sayfa kartındaki "Yaklaşık 2 dakika" ile aynı iddia; kart değişirse bu da değişir.
**Test:** iki gövde, ek uyumu (0–10), başlık uzunluğu. Yayın Mehmet'in "yap"ıyla.

### 67. **[12 Ara akşam: 66 ile aynı PR çifti, yukarıdaki yayın sırası.]** Bildirim sistemi: dönüşüm, tutma grubu, ulaşma ölçümü, geri kazanım ve hatırlatma kuralları, yeni türler (11 Ara; 66 ile TEK YAYIN; sunucu)
Kaynak ve gerekçe: `raporlar/2026-12-11_bildirim_sistemi_denetimi.md` §5. Metinler `raporlar/2026-12-11_bildirim_sesi_yeniden.md` §8. Yayından önce 14 günlük taban kaydı; yayın Mehmet'in "yap"ıyla. **Tutma grubu İPTAL (Mehmet 22:14: "hatırlatma gönderilsin, test için kullanıcı kaybı riski almayalım"); §5 madde 2 yapılmaz, yerine raporun §6'sı.**

### 68. **[12 Ara akşam: SÜRÜM 52 KISMI main'de — Flutter #21 birleşti (açılış kontrolcüsü düzeltmesiyle).]** Günün Quizi "bitti" ekranı düzeltmeleri (Mehmet 11 Ara 22:20, cihaz görüntüsü)
**[YAP VERİLDİ: Mehmet 11 Ara 22:32, "68. maddeye onayımı yaz"]** UI değerlendirmesi (raporun "Ek" bölümü) sürüm 52 kısmına eklendi: turuncu yalnız desen ve şerit işaretinde; "Sonucu paylaş" çerçeveli kapsül; gri satırlar ikiye; şerit daireleri 32 pt; 8 pt ritim (24/32/48); yanlış parçanın altında "{n}. soru" işareti, desene dokununca kelime açılır.
Kaynak: `raporlar/2026-12-11_gunun_quizi_bitti_ekrani.md`. **Sürüm 51 (kod Mehmet'in "yap"ıyla):** etiket "Quiz serisi · {n} gün"; gri metinler `textSecondaryStrong`; "1sa 56dk" yerine "Yeni quiz gece yarısı" / "Yeni quiz {n} saat sonra"; başlık altına "#{no} · tarih"; Alıştırma şeridin altına. **Sürüm 52:** quiz serisi sunucuya (bildirim E4 "Quizde {n}. gün" buna bağlı); kaçırılan kelime satırı kelimeyi göstersin; desenin parça parça dolması ve sayının sayması (≤800 ms, dokununca atlanır, hareketi azaltta yok).

### 69. Küçük Prens: kendi çevirimizle kütüphaneye, YALNIZ TÜRKİYE (Mehmet 24 Ara 18:41: "tr özelinde sorun yoksa yayınlayalım")
Kaynak: Instagram oturumu, hikâye afişi denemesi (`gunluk-ingilizce-ekip/icerik/2026-12-24_hikaye-afisi/`). Mehmet "The Happy Prince"ı Küçük Prens sandı; Küçük Prens'in neden olmadığını sordu, "kendimiz orijinalden çevirsek" dedi.
**Hukuki çerçeve (ekip okuması, avukat görüşü değil):**
- Türkiye: FSEK m.27, mali haklar ölümden itibaren 70 yıl; süre ölümü izleyen yılın 1 Ocak'ından işler. Saint-Exupéry 1944'te öldü → Türkiye'de 1 Ocak 2015'ten beri kamu malı (ekip okuması). Manevi haklar süresiz: yazar adı gösterilir, metin "uyarlama" diye belirtilir.
- Fransa: "mort pour la France" ek koruması sürüyor. ABD: ilk yayın Nisan 1943, New York (Reynal & Hitchcock); durum belirsiz. Bu iki ülkede ve emin olunmayan her yerde GÖSTERİLMEZ.
- Var olan İngilizce çevirilerin (Woods, Cuffe, Testot-Ferry, Howard vb.) her biri ayrı telifli: HİÇBİRİ kaynak alınmaz, açılmaz. Kaynak yalnız Fransızca 1943 metni; çeviri bizim.
- Saint-Exupéry'nin çizimleri kullanılmaz; kapak kendi tasarımımız. "Le Petit Prince / Küçük Prens" adı ve karakter görselleri marka olarak tescilli olabilir: TÜRKPATENT'te sorgula, sonucu yaz.
**Adım 1 (salt okuma, rapora):** `raporlar/2026-12-24_kucuk_prens_on_kontrol.md`
  1. Uygulamada/sunucuda metni ülkeye göre gösterme ya da gizleme imkânı var mı (mağaza ülkesi, cihaz bölgesi, IP)? Yoksa en küçük iş tanımı ve tahmini süre. Ülke kısıtı kurulamıyorsa iş burada durur, Mehmet'e yazılır.
  2. TÜRKPATENT marka sorgusu sonucu.
  3. Katalogda 1111 "Küçük Prens'i Yazan Pilot" ile bağlantı (sonraki metin önerisi) mümkün mü.
**Adım 2 (Adım 1 temizse):** içerik siparişi Paul'e: Fransızca orijinalden B1 İngilizce uyarlama, bölümlere ayrılmış; Türkçe başlık ve açıklama Tomris denetiminde; seslendirme ElevenLabs kuralına göre (üretmeden Mehmet'e maliyet ve kota sorulur).
**Canlıya yazma, yayın, mağaza: yalnız Mehmet'in açık "yap"ıyla.** Instagram afişinde "Küçük Prens" adı ancak marka sonucu temizse kullanılır.
- **Editör 24 Ara gece, Adım 1:** ülkeye göre gösterme bugün YOK; en küçük iş sunucuda 1–1,5 gün, uygulamada yarım gün ve bir sürüm (mağaza ülkesi + IP yedeği). TÜRKPATENT otomatik sorgulanamadı; Mehmet'in araması gerekiyor, liste raporda. İş Adım 1'de DURUYOR. Rapor: `raporlar/2026-12-24_kucuk_prens_on_kontrol.md`.

### 70. Instagram hikâye denemesi için iki veri (salt okuma; Mehmet 24 Ara 18:49: "hepsini bir deneyip performanslarına bakalım")
Kaynak: `gunluk-ingilizce-ekip/raporlar/2026-12-24_hikaye-satis-egitimi.md` (Blinkist ve Duolingo kalıpları). Rapor: `raporlar/2026-12-24_ig_hikaye_verisi.md`. Canlıya yazma yok.
1. **Ücretsiz okuma kuralı bugün ne?** (`okuma_yolu_sinirlari.md`'deki "günde bir ücretsiz durak + her yolculuğun ilk 2 durağı" hâlâ geçerli mi, 16 Ara "1. durak ücretsiz" değişikliğiyle ne oldu.) Hesapsız, yeni indiren biri 28 Ara–3 Oca haftasında hangi 7 hikâyeyi kesin ücretsiz okuyabilir? Her biri için: kimlik, İngilizce ve Türkçe ad, seviye, sesli mi. Instagram'da "ücretsiz" diye yalnız bu liste yazılacak; kesin değilse "kesin değil" yaz. **Son tarih: 31 Ara akşamı** (liste Cum 1 Oca'da yayında).
   - **Editör 24 Ara gece (1):** koşulsuz kesin ücretsiz olan yalnız 5 metin (1275, 1276, 916, 1070, 960); 6. ve 7. (1278, 1277) günlük hakla açılır, koşullu. 31 Ara akşamı aynı sorgularla yeniden kontrol edilmeli. Rapor: `raporlar/2026-12-24_ig_hikaye_verisi.md`.
2. **Yılbaşı gecesi verisi** (31 Ara 20:00 – 1 Oca 03:00, Türkiye saati): okunan hikâye sayısı, okuyan kişi sayısı, en çok okunan 3 hikâye, bir önceki iki cumartesi gecesinin aynı saatleriyle karşılaştırma. Sayı küçükse küçük yaz; yuvarlama ve süsleme yok. **Son tarih: 1 Oca 14:00.**

## Biten
| İş | Tarih | Sonuç |
|---|---|---|
| Okuma hataları turu (Premium okurun "dizi açılmıyor" şikâyeti ve sonrası) | 9 Ara | **Sunucu canlıda (PR #49):** elle düzeltilmiş kalıp tek parça ("come from"), cümle çevirisinde tırnak temizliği, #hatalar gürültüsü (istemci kopukluğu 499/400, olay başına tek kayıt), misafir sosyal girişte yeni hesaba dönüşür. **Uygulama, derleme 51 (Flutter #9, açık):** dizi bölümü durakları açılıyor (6 okur, biri 45 kez denemiş), son okunanlar hesaba bağlı, kartta tırnak, seslendirme varken tek alt çizgi, balon boşluğu, tire vurgusu, deneme başlarken bildirim izni. Ayrıntı PR açıklamalarında. |
| Misafir ilerlemesi geri verildi | 9 Ara | **Canlıda, 9 kişi** (Mehmet: "çalıştır"): telefon kimliğiyle 4, istek kaydı IP geçişiyle 5 (isimler tutan). XP toplandı, onboarding cevapları misafirden, yolculuk onboarding seviyesine göre. Betikler `GuestMergeAfterSocialSignIn_2026_12_09.sql`, `GuestMergeRound2_2026_12_09.sql` (+ `_REVERT`, yedek tablolar). İsimleri tutmayan 2 aday ve telefonu paylaşan iki kişi bilerek dışarıda. |
| 44.2 Deneme bitiş hatırlatması (kısmen) | 9 Ara | iOS'ta biten her müşteri denemesine 2 gün kala bildirim gitti (15 gönderim). İzni olmayan okura hiçbir şey gitmiyordu (Android 119/219 izinsiz; bir Android deneme uyarısız bitti). **Canlıda (PR #50):** bildirim gidemezse doğrulanmış adrese e-posta, deneme başına bir kez (`TrialReminderEmails`). **Derleme 51:** deneme başlarken izin isteği; uygulama içi son 48 saat hatırlatması deneme başına bir kez. 9–14 Ara listesi ve 44.1, 44.3 açık. |
| 45.3 Bildirim izni dağılımı (ilk yarı) | 9 Ara | Son 30 günde görülen müşteriler: iOS 386 (izin 153, yok 6, bilinmiyor 227), Android 219 (izin 28, yok 119, bilinmiyor 72). Gönderim izni "yok" olanı atlıyor. |
| ElevenLabs hattı depoda + okuma kontrolü | 9 Ara | Hat silinmiş geçici klasördeydi; **backend `scripts/elevenlabs/` (PR #52)**. 124 önbellekten birebir yeniden üretildi. Konuşma tanıma kontrolü 461 yayın klibinde 91 → 3 işaret (üçü gerçek: 1019'da tarih sırası, 120 #2 "the"→"a" dinlenecek). Çevrimdışı paket artık atanmış sesi taşıyor (PR #51 canlıda). Sıradaki 9 metin önerisi: `~/DailyEnglish-kapak/ses/ElevenLabs_onerilen_9_metin_2026_12_09.md`, Mehmet okuyor. |
| 116 kart yazısı tırnakta | 9 Ara | **Canlıda** (Mehmet: "tırnağı ekle"); klip, cümle çevirisi ve elle düzeltmeler cümleyle taşındı, mevcut ses çalıyor (canlıda denendi). `Breakfast116CaptionQuotes_2026_12_09.sql`. |
| Ücretli sayacı hatası + Kullanıcılar/Abonelikler sayfası tutarlılığı | 6 Ara | **Canlıda** (PR #47, `99a7273`; Mehmet: "yes"). Denemede yenilemeyi kapatanın durumu Trial → Cancelled oluyor; ücretli kuralı yalnız "Trial değil" diye baktığı için kayıt 46 (ödeme yok) "Ücretli 8"in içindeydi, Kullanıcılar sayfasında "Premium" görünüyordu. Kural artık denemeyle başlayan abonelikte ödeme kanıtı (Renewed/Active) istiyor; kart, MRR/ARPU, Slack akışı ve beta hediye kontrolü düzeldi (gerçek ücretli 7). İki sayfa aynı durum adını ve rengini kullanıyor (`admin-subscription-states.js`), "Ücretsiz" → "Ücretsiz erişim", erişimsiz kişi "Premium yok". Abonelik tablosunda "Ödemeler" sütunu: ödeme sayısı, yenileme sayısı, tarihler (makbuzun yeniden doğrulanması sayılmaz). 2.015 test geçti, CI geçti, yayın başarılı. |
| The Bench (1085) artık bitiyor | 5 Ara | **Canlıda** (Mehmet: "b olsun"). A1 başlangıç yolculuğunun son durağı penaltı noktasında, açık sonla bitiyordu. 8 cümlelik bitiş eklendi: Tom direğe atıyor, rakibin son oyuncusu atıyor, final bitiyor, baba elini kaldırıyor, Tom da (hikâyenin başındaki el sallama). Mehmet'in seçtiği "The other team wins" yerine, 4-4'ten sonra rakibin bir atışı kaldığı için "Their last player scores. The final is over." 251 → 290 kelime. Ses Amsdell, v4; 8 yeni klip + 36. klip yeniden kesildi (artık ardından paragraf arası var), ses tanıma farkı 0. Quizin son sorusu: doğru cevap "Tom misses, but his father lifts his hand"; "The Eagles lose the final on penalties" artık doğru olacağı için "Tom does not take a penalty" oldu. 7 balon (`bench-ending-1205`). Betik `BenchEnding_2026_12_05.sql` (+ `_REVERT`). **Tuzak:** yüklemeden önce adresleri curl'le sorgulamak Cloudflare'e 404'ü 4 saatliğine önbelleğe aldırdı; dosyalar yeni adla (`-e.mp3`) yeniden yüklendi (`BenchEndingKeys_2026_12_05.sql`). Başlangıç metinlerinin 378 klibi 200. Not: başlangıç ses betiğinin REVERT'i çalışırsa önce bunun REVERT'i (eski seslerde yalnız 37 cümle var) |
| Başlangıç yolculukları (starter-a1/a2/b1) ElevenLabs sesi | 5 Ara | **Canlıda.** 12 metin, 370 klip, `eleven_v4`. Sesler: Jessa 916, 1083, 1037, 1045, 1032, 1059 · Amsdell 1085, 1070, 1023, 120, 1019 · Christopher 124 (Londra'da geçiyor). Hız A1 %15, A2 %10, B1 %5 yavaş. Kontrol: cümle sayıları canlıyla 12/12 aynı; sessizlikte kesilmeyen 4 sınır (1037, 1032) paragraf bölünerek yeniden üretildi; konuşma tanımada 3 okuma hatası (1070 at→up, 1019 open→opened, 1085) yeni seed'le yeniden üretildi, ilk ikisi düzeldi; 1085'in 22. cümlesi ("Minute sixty") üç seed'de de "minutes" duyuluyor, büyük olasılıkla t-s bağlanması, **Mehmet dinlesin**. Kalan farklar yazım, sayı, özel ad; eski Google klipleri de aynı tanıyıcıda benzer farklar veriyor. Kayan ünsüz 0, hizalama hatası 0; 370/370 adres 200. Eski klipler kendi ses kimliğiyle duruyor. Betik `StarterJourneysElevenLabs_2026_12_04.sql` (+ `_REVERT`: ses atamasını geri yükler, yeni satırları siler; yedek `_Backup_StarterJourneysElevenLabs_2026_12_04`). Kredi ~13.700 (ay 33.145/121.480). Dosyalar `~/DailyEnglish-kapak/ses/baslangic12/` |
| Y Kalite hattı parti 2–4 + tur07 balonları | 4 Ara | **Canlıda, metinler kapalı.** Parti 2 (49 metin), parti 3 (56 metinden 36'sı değişti), parti 4 (26 bölümden 25'i); quiz açıklama/soru/cevapları yeni metne uyduruldu; değişen cümlelere tur07 ile 188 balon. Canlı metinlerde 6 olgu düzeltmesi (metin, klip, anahtar tek işlemde). Kör ölçüm: girişler 2/10 → 8/10, genel puan aynı. `raporlar/2026-12-04_kalite_parti3.md`, `raporlar/2026-12-04_kor_olcum_once_sonra.md` |
| Mehmet'in "yap hepsini"i (3 Ara akşam) | 3 Ara | **PR'lar açıldı, birleştirilmedi:** sunucu #36 güvenlik ağı (kuyruk 36), sunucu #37 bildirim anahtarı tek hesapta (28.1 bulgusu), Flutter #7 yolculuk yolu (28.2 bulgusu). Ses dalı `feat/elevenlabs-path` `e9c9eb5` gönderildi (zaman damgalı üretim, sonraki cümle bağlamı kapalı). Testler: sunucu 1.904 / 1.889 (+8 yük kaynaklı, tek başına geçti), Flutter 1.331. |
| 14 Sabah sayımı (3 Ara) | 3 Ara | Ödeyen **7** (değişmedi); 22'nin ilk aylık yenilemesi 06:42'de işlendi (3 Oca'ya); 37 Android ücrete dönmedi (Google 09:20 iptal + süresi doldu); bugün 3 yeni deneme (43–45); süren deneme 8, yenilemesi açık 6; dün 10 yeni müşteri. `raporlar/2026-12-03_sabah_sayimi.md` |
| 35 Apple SUBSCRIBED hataları (acil) | 3 Ara | **Zarar yok.** Üç hata bugünkü denemeler 43/44/45: Apple bildirimi uygulamanın makbuzundan 3–4 sn önce geliyor, sunucu kaydı bulamayıp nedensiz `false` dönüyor. Yayından beri 17/17 ilk satın almada aynı. Kayıt 22'nin yenilemesi 06:42'de işlendi (bitiş 3 Oca). 37: Google 09:20'de iptal + süresi doldu, kayıt Cancelled. Düzeltme **canlıda**: PR #35 birleşti (`628d2fc`, Mehmet'in sözü), Railway yayını 3 Ara 15:19 başarılı, sağlık 200. `raporlar/2026-12-03_apple_bildirim_hatasi.md` |
| 30 Haftalık ilerleme, bugünkü durum | 3 Ara | Sayfa olay göndermiyor, açılış ölçülmüyor; tek giriş 7. gün seri bildirimi, sunucudan haftalık bildirim yok. **Sayfadaki "kelime" yanlış kaynaktan:** geçen hafta deftere 381 kelime eklendi, uç nokta 25 sayıyor. Okunan kelime (WordCount toplamı, 38.821), bitirilen hikâye (150), defter, okuma günü sayılabiliyor; hepsi yeni sorgu. Ekran görüntüsü alınamadı. `raporlar/2026-12-03_haftalik_ilerleme.md` |
| 29 Deneme iptalleri | 3 Ara | 13 müşteri denemesi, 7'sinde yenileme kapandı (ortanca 21 saat sonra). Denemeyi hikâye bitirmeden başlatan 8 kişinin 6'sı kapattı; bitirip başlatan 5 kişiden 3'ü ödüyor (hipotez). Kapatan 34 ve 41 okumaya devam etti. Deneme hatırlatması 8 kişiye gitti, **Android 37'ye gitmedi** (sebep sunucu günlüğünde, okunamadı). `WebhookEventLogs` boş. `raporlar/2026-12-02_deneme_iptalleri.md` |
| 31 Kör test: v4 ve diyalog | 3 Ara | Mehmet'in sözüyle (3 Ara) tanımdan farklı yapıldı: diyalog paragrafları Tom Sawyer ve Peter Pan (Mill Road ya da Boat Four değil), seçenekler Google / v3 / v4 / v4 turbo, hızlar eşitlenmiş. v4'te hız ayarı yok (belgeyle doğrulandı); v3 diyalogda 2/21 sınırda bölünemedi; v4 ve v4 turbo 0/21. Mehmet: Tom → v4 turbo, Peter → v3; beş paragrafta ElevenLabs 4, Google 1. Ses vitrini: beş ses (v4 turbo), beşi "Beğendim". Ücretsiz katman 9.520/10.000. `raporlar/2026-12-03_seslendirme_karar_notu.md` |
| Çeviri taraması tur06: kabul ve betik | 3 Ara | **Canlıda** (Mehmet: "tur06'yı canlıya yaz"): 5.370 satır, ContextGlosses 24.376 → 29.746; geri alma `EylulTur06ContextGlosses_2026_12_03_REVERT.sql`. 4.119 düzeltme + 1.258 boş balon, 158 metin; canlıyla çakışma 0. Kör kontrolde 6 parça kimlik yerine sıra numarası yazmıştı; sırayla eşlenip doğrulandı (ret 56 → 413). `raporlar/2026-12-03_tur06_ceviri.md` |
| 26.6 ElevenLabs bağlam ücret ölçümü | 2 Ara | **Bağlam ücretsiz.** Mehmet yeni `sk_` anahtarını girdi. Aynı 74 karakterlik cümle düz / `previous_text`+`next_text` / `previous_request_ids` ile: üçünde de `character-cost` 74, sayaç 0 → 222. Hesap Free; plan alınana kadar üretim yok. `raporlar/2026-12-01_elevenlabs_plan.md` bölüm 6 |
| 14 Sabah sayımı (2 Ara) | 2 Ara | Ödeyen **7** (kayıt 35 yıllık ücrete döndü, 1 Ara 12:26); 34 ve 36 yenilemesiz bitti; süren deneme 6, yenilemesi açık 4; bugün yeni deneme 42; dün 14 yeni müşteri (9 iOS, 5 Android); Android derleme 50'de 34 müşteri. `raporlar/2026-12-02_sabah_sayimi.md` |
| 27 ElevenLabs yolunun son kod işleri | 2 Ara | Dal `feat/elevenlabs-path` `769c9f0` (birleştirilmedi, yayın yok). Maliyet `character-cost` başlığından (yoksa cümle uzunluğu + uyarı) · metin başına sabit seed · `ElevenLabs:ContextChars` (0 = tam cümle) · `ElevenLabs:StitchRequests` (açıkken son 3 istek kimliği, metnin cümleleri sırayla üretilir; 2 saatten eski kimlik gönderilmez) · `ElevenLabs:Speed` ve `SpeedByLevel:<seviye>` (1,0 istekte yazılmaz) · model ayarda. 1.907 test geçti. Anahtar gelince 26.6 ölçümü |
| 25 Eylül kapakları | 2 Ara | **Canlıda, metinler kapalı** (Mehmet: "PR #33 yap"). Sunucu PR #33 (`3048c47`) yayında; 148 adresin 148'i 200, WebP isteyene WebP. `EylulCovers_2026_12_01.sql`: 154 metin (144 + mini kitapların 10 bölümü) ve 4 dizi kapak aldı, yedek `_Backup_EylulCovers_2026_12_01`, geri alma `_REVERT.sql`. Açık metin sayısı 287 (değişmedi). Yan yana görüntü `raporlar/veri_2026-12-01_kapaklar/`; zayıf listesi kararı Dieter ve Don'da |
| Başlangıç yolculuklarının 1. durağı (19'un ek bulgusu) | 30 Kas | **Canlıda** (Mehmet'in sözü). `starter-a2` 1. durak 127 → **1037 Eiffel**, `starter-b1` 1. durak 1024 → **1032 Egypt**. Derleme 50'de onboarding'in ilk metni yolculuğun 1. durağı; artık eski ve yeni derlemede ilk metin aynı. Canlı API'de doğrulandı (`/api/Journey/starter`). Ölçüm başlangıcı 30 Kas 03:50 TR. Betik `JourneyStarterStops_2026_11_30*.sql` (sunucu deposunda, henüz commit edilmedi) |
| 19 Yeni yıl ve kampanya soruları (koddan) | 30 Kas | `raporlar/2026-11-30_yeni_yil_kod_cevaplari.md`. Ocak yolculuğu veriyle kurulur; katılma, takvim kilidi ve "Gün N/31" bildirimi kod (~2–3 gün, derleme). Uygulama mağaza tekliflerini uygulayamıyor; kodsuz yol geçici fiyat düşüşü + kampanya kaydı ya da teklif kodu bağlantısı. Android kaynak ölçülüyor (bio 66, hikâye 43); iOS'ta `/indir` `pt` göndermediği için App Store saymıyor (ayar, Mehmet'in `pt`'si). Yorum penceresi canlıda. **Ek bulgu:** derleme 50'de ilk metin başlangıç yolculuğunun 1. durağı (A2 127, B1 1024); Eiffel/Egypt kararı orada geçerli değil, Mehmet'e soruldu |
| 14 Sabah sayımı (30 Kas) | 30 Kas | Ödeyen müşteri **6** (hepsi iOS; dün kayıt 32 ücrete döndü), süren deneme 5 (3'ünün yenilemesi açık), dün 10 yeni müşteri (7 iOS, 3 Android), Android derleme 50'de 15 müşteri (yayın 27 Kas'tan beri ulaşıyor). Dünkü tek abonelik olayı (11:12) Slack düzeltmesinden önceydi, kanala düşmedi. `raporlar/2026-11-30_sabah_sayimi.md` |
| 15 A2 ilk metni: 1037 "The Eiffel Tower They Wanted to Destroy" | 30 Kas | **Canlıda** (Mehmet'in sözü, dinleyip onayladı). Metin A2'ye sadeleştirildi (174 → 162 kelime; edilgenler, "tear down", "permanent", "grows/leans", soyut kapanış çıktı; ziyaretçi 7 → ~6 milyon). Aynı ses (chirp3-hd-algieba): 6 klip korundu, 11 yeni, 17/17 zamanlı. Quizde 3 açıklama ve 1 cevap güncellendi; 26 bağlam karşılığı (take down = sökmek, were over = bitti…). `IsStarterPack` = evet; 1023 Rabbit Island başlangıç paketinde kaldı (yarıda kalan okurlar için ücretsiz), ama artık A2 ilk metni değil (162 < 287). Not: 127 Ali's First Snow (121 kelime) günlük hakla açıldığı gün A2 yeni okurun ilk metni o olur (kural en kısa *açık* metin). Ölçüm başlangıcı 30 Kas 01:00 TR: ilk 100 A2 müşteri, bitirme / ikinci metin / ertesi gün; taban Rabbit Island %74. Betikler `EiffelRewrite_2026_11_30*.sql`, `StarterA2_2026_11_30*.sql` |
| 25 Kasım görevi, koddan cevaplananlar (A6, A8, A9, A10'un bir kısmı) | 26 Kas | `raporlar/2026-11-26_editor_cevap.md` |
| B1 şıkların karıştırılması; B2 dört yeni B2 sorusu ve iki şık düzeltmesi | 26 Kas | Sunucu PR #21, **canlıda** (26 Kas 17:22) |
| B4 | 26 Kas | 3 gün arası PR #15 ile düzelmiş; "adlı başlık" maddesi Mehmet'in 26 Kasım yönüyle geçersiz |
| Onaylı ad değişiklikleri: doğrulama, eski adların geçtiği yerler, betik ve geri alma | 26 Kas | Sunucu PR #22; `raporlar/2026-11-26_editor_ad_degisiklikleri.md`. Canlıda çalıştırma 4. işte |
| Denemede yenilemeyi kapatanlar: c (koddan) | 26 Kas | Editör cevabı, "Kuyruk 2" |
| Abonelikler sayfası: a, b (koddan) | 26 Kas | Editör cevabı, "Kuyruk 3"; ödeme türü sütunu önerisi Dieter'de |
| Bildirimler: döküm (d), dokununca ne açıldığı (e), üç hazırlık sorusu; taslak 3'ün uygulanması | 26 Kas | Sunucu PR #23, **canlıda** (26 Kas 17:30); editör cevabı, "Bildirim dökümü" |
| Uygulama deposu: mağazadaki sürüm `main`'e | 26 Kas | Uygulama PR #5, birleşti (26 Kas) |
| Canlı sayımlar: A1, A2, A3, A4, A5, A7, A11; deneme ve yenileme dökümü (2a, 2b, 2d); abonelik kayıtları (3d, 3e) | 26 Kas | `raporlar/2026-11-26_editor_canli_sayimlar.md` |
| PR #21 canlıda doğrulama (B3) | 26 Kas | Havuz istenen hâlde; karışık şık sırası ilk gerçek denemede görülecek |
| Ad betiğinin canlıda çalıştırılması | 26 Kas | 15 satır, yedekli; `raporlar/2026-11-26_editor_ad_degisiklikleri.md` |
| Bildirim metinleri, onaylı son hâl (`copy_v4`): doğrulama tablosu, kod, testler | 26 Kas | Sunucu PR #24, **canlıda** (26 Kas 23:20); `raporlar/2026-11-26_editor_bildirim_metinleri.md` |
| `copy_v4` ilk gönderimlerin doğrulanması (27 Kas, 14:56) | 27 Kas | 26 gönderim, hepsi anahtarlı; 1 dokunma; 2 "Unregistered" hata; günlük temiz. `raporlar/2026-11-26_editor_bildirim_metinleri.md` son bölüm |
| Kartta görünmeyen beş Türkçe adın kısaltılması: betik, yayın, canlıya yazma | 27 Kas | Sunucu PR #25 canlıda (14:57), betik çalıştırıldı (15:01), beş satır doğrulandı. `raporlar/2026-11-26_editor_ad_degisiklikleri.md` (ek) |
| 11. Metin zorluğu verisi (altı madde, yalnız okuma) | 27 Kas | `raporlar/veri_2026-11-27_metin_zorlugu/` (README'de özet). Mağaza yorumları okunamadı; beş şey tutulmuyor |
| 12.1 Santorini: erişim, ses, anlamlar, son hâlin etkisi · 12.2 başlangıç metni kod mu veri mi | 28 Kas | Premium, 17/17 sesli ve zamanlamalı, bağlı anlam yok. Başlangıç: kural kodda (seviyedeki en kısa açık metin), değiştirmek veri (`IsStarterPack`). `raporlar/veri_2026-11-27_metin_zorlugu/08_baslangic_ikinci_adim.md` |
| 13.1–13.5 Santorini: hazırlık, yedek, aynı sesle 9 klip, hizalama, quiz ve balonlar | 28 Kas | **Canlıda** (Mehmet'in "yap"ı; 13:38 yazıldı, 13:40 açıldı). 19/19 sesli ve zamanlamalı, 10 eski klip korundu; quizde 3 soru, 6 balon. Dosya denetimi temiz; Mehmet uygulamada dinleyip onayladı. `raporlar/2026-11-28_santorini_degisiklik.md` |
| 10. Üç cephe, aşama 0: envanter ve mevcut durum (8.1–8.4 ve ek sorular) | 28 Kas | `raporlar/2026-11-27_uc_cephe_envanter.md`, tablo `veri_2026-11-27/paket_envanteri_editor.csv`. Kayıt aracı Eylül paketini sessizce bozar (44 metin okunmaz, seviye A1, 185 D/Y cevabı ters); canlıda ses 287/287 tam; ElevenLabs yolu geçişe hazır değil (önbellek araması); ses maliyeti kaydedilmiyor; paketin kapak dosyası yok |
| 11. Başlangıç metinlerinde balon ne gösteriyor; anlam nereden; ilk metin kuralı | 28 Kas | `raporlar/veri_2026-11-27_metin_zorlugu/07_balon_anlamlari.md`. Anlam cümleye göre (222/222 geçiş). 80 kelimede 1 yanlış ("one whole second" → ikinci), 1 yarı yanlış, 7 zayıf (flat, above, gone…). B1 ve üstünün ilk metni bugün Rabbit Island; Santorini başlangıca alınırsa onların da ilk metni olur |
| 11.1 bağlam karşılıklarının canlıya yazılması (Mehmet: "1 kabul") | 28 Kas | **Canlıda**, 12 kayıt (`starter-1128`): 8 yeni, "trade"in 4 eski kaydı güncellendi (yedekli). 13/13 geçiş doğrulandı. Betik `MigrationScripts/StarterGlosses_2026_11_28.sql` (+ geri alma). `07_balon_anlamlari.md` |
| 12.3–12.6 B1 ilk metin verisi, B1 dökümü, 1089 etiketi, tırnaksız konuşmalar; B1 ilk metin önerisi | 28 Kas | `raporlar/veri_2026-11-27_metin_zorlugu/08_baslangic_ikinci_adim.md`, `B1_metinleri.md`. B1 okur Rabbit Island'la daha iyi devam ediyor (ikinciye geçen %56 / %24; hipotez). **B1 ilk metin önerisi: 1032 Egypt: Say No to the Tea** (Mehmet'in kararı bekliyor). 1089: 21 Kas 23:57 etiket betiği, Mehmet'in o geceki kararı. Tırnak sorunu yalnız 127 ve 140 (5 klip) |
| B1 ilk metni: 1032 Egypt: Say No to the Tea başlangıç paketinde (Mehmet: "1 evet") | 29 Kas | **Canlıda.** Önce 174 kelimelik balon kontrolü, 22 balon düzeltildi (smells → koku, as children → bir, would → rica…). B1 ve üstünün ilk metni 1032; A1, A2 aynı. Betik `StarterB1_2026_11_29.sql` (+ geri alma). `08_baslangic_ikinci_adim.md` son bölüm |
| 127 ve 140: konuşmalara tırnak (Mehmet: "tırnakları ekle") | 29 Kas | **Canlıda**, yedekli. 5 klip aynı sesle yeniden üretildi ve hizalandı, 12/12 + 12/12. 140'ta Chirp tırnakta durak veriyor (10. cümle 4,8 → 7,1 sn); Mehmet dinledi, yeni ses kalıyor. Betik `QuoteFix_2026_11_29.sql` (+ geri alma) |
