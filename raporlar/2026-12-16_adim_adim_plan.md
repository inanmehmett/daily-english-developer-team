# Adım adım plan (16 Ara 2026, 01:10)

**Mehmet (01:03):** "Keşfet sayfasında okumaya devam et yok sanki. Eşya kazanımı animasyonla olacak, badge'lerde olduğu gibi. Streak başlayınca badge gösterimi içinde alev animasyonu görünmüyor. Yaptığımız işleri adım adım ve doğru yapalım. Hepsini vasat yapacağımıza birini sağlam yapalım."

**Bu plan şunların yerine geçer:** toplantı raporundaki "Kapsam" tablosu ve kuyruk T00000000000'ın sırası. Toplantının içerik kararları (metinler, kart koşulları, eşik, zil tasarımı) geçerli; yalnız sıraları ve paketleri bu plana göre.

## Çalışma kuralı (Steve, ekip kabul etti)
1. **Aynı anda tek adım.** Bir adım bitmeden sonrakinin kodu yazılmaz. Veri okuma (salt okuma) paralel yürüyebilir.
2. **Her adımın dört kapısı var:**
   - **Neden:** koddan ya da veriden kanıt.
   - **Düzeltme:** tek PR.
   - **Doğrulama:** simülatörde ve gerçek cihazda, ekran görüntüsüyle; Dieter ve Don bakar.
   - **Bitti tanımı:** yazılı ölçütler sağlandı ve ölçü başladı.
   Dört kapı kapanmadan adım "bitti" sayılmaz.
3. **Bir derleme, bir konu.** İstisna: zaten yayında olup **bozuk çalışan** bir şeyin düzeltmesi. Bu, konudan bağımsız en yakın derlemeye girer. Yeni özellik kendi konusunu bekler.
4. **"Var" demeden önce koşulu da okunur.** Kod satırını bulmak yetmez; ne zaman çizildiğine ve hangi veriyle çizildiğine bakılır. 10 Aralık'taki "kart zaten var" hatası ile bu gece Keşfet rafı için "var" dememiz aynı hataydı.

## Bu gece bulunan üç neden

### N1. Keşfet'te "Kaldığın yerden devam et" neden görünmüyor (kod + hesap)
- Raf kodda var (`book_list_page.dart:462`). Ama yalnız ilerlemesi %100'ün altındaki kitap için çiziliyor.
- İlerleme şöyle hesaplanıyor: `(sayfa + 1) × 2000 karakter / metnin uzunluğu` (`book_list_page.dart:136`). Bu, sayfa başına 2000 karakter varsayıyor. Varsayım uzun kitaplar için yazılmış; bizim okuma metinlerimiz çok daha kısa:
  - Two Cups 217 kelime, yaklaşık 1.200 karakter. 1. sayfadayken bile hesap %100 çıkıyor, raf hiç görünmüyor.
  - Baba Yaga 446 kelime, yaklaşık 2.500 karakter. 1. sayfada %80; 2. sayfaya geçince %100, raf kayboluyor.
  - Okuma metinlerinin neredeyse hepsi 1–2 sayfa okununca "bitmiş" sayılıyor ve raftan düşüyor.
- Aynı 2000 karakter varsayımı dört yerde var: Keşfet rafı, ana sayfa, devam kartı (`continue_reading_card.dart:254`), kitap önizlemesi (`book_preview_page.dart:373`). Önizlemedeki ilerleme çubuğu ve devam kartındaki "kalan dakika" da yanlış.
- **Durum:** Hesapla doğrulandı (kelime sayıları 10 Ara raporundan). Gerçek karakter uzunlukları veritabanında; editör cihazda doğrular.

### N2. Seri başlayınca alev neden görünmüyor (bilinmiyor; teşhis için kanıt gerekiyor)
- Alevli ekran 52'de var (PR #18, `streak_milestone_page.dart`). Zemini rozet ekranıyla aynı, ortasında kodla çizilen alev var.
- İki olasılık var, ikisinin çözümü farklı:
  - **(a) Alevli ekran açılıyor ama alev çizilmiyor.** Bir çizim ya da konum hatası. Ekranın açıldığını `streak_celebration_shown` olayı gösterir.
  - **(b) Alevli ekran hiç açılmıyor; Mehmet'in gördüğü rozet penceresi.** Kutlama koşulu tutmuyor:
    - seri tam 1 artmalı,
    - artış o gün o cihazdaki bir etkinlikten gelmeli,
    - günde bir kez,
    - telafi gelen gün yok.
- Kodu okuyarak hangisi olduğu ayrılamıyor (çizim kodu doğru görünüyor). **Tahminle düzeltme yapılmaz.**
- Kanıt: Mehmet'in hesabında `streak_celebration_shown` olayı ve aynı anda düşen rozet olayları. Ayrıca simülatörde yeni hesapla ilk hikâyeyi bitirip ekranın kaydını almak.

### N3. Eşya kazanımı
- Mehmet'in kararı: rozet kutlaması gibi bir animasyonla olacak. Ekibin kutu kararıyla (54, karar 10') aynı yönde.
- Kutlama ekranı, alevli seri ekranı ve rozet ekranı aynı kâğıt zemin ve halka dilini kullanıyor (`CelebrationPalette`). Eşya ekranı da bu ailenin üyesi olur.
- **N2 çözülmeden eşya ekranı yapılmaz:** aynı ailedeki bir ekranda alev görünmüyorsa, yeni ekranın sağlam olacağına güvenemeyiz.

## Sıra

| Adım | Konu | Neden bu sırada | Derleme |
|---|---|---|---|
| **1** | **Yolculuğun 1. durağı ücretsiz** (H1). Ayrıca H3'ün canlıda olduğu doğrulanır | Her yeni okuru ilk dakikada etkiliyor. Ödeme isteği, ilk hikâyeden önce geliyor. Sürüm beklemez | sunucu |
| **2** | **Kaldığın yerden devam** (N1 + toplantı karar 1') | Kaybın en büyük basamağı yarıda bırakma. Okur yarım metne dönemiyor. Mehmet'in 1. gözlemi | 53 |
| **3** | **Kutlama anları:** alev (N2), eşya kazanma ekranı, gözlük 2. durakta (karar 4', 10') | Ödül, okuru ertesi güne taşır. Alev yayında bozuk | 54 (N2 hataysa 53) |
| **4** | **Satış anı:** deneme sonu ekranı ve izin (T00000000), zil ve saat değiştirme (karar 3') | Doğrudan gelir. 2 ve 3 okuru satış anına daha çok getirdikten sonra etkisi büyür | 55 |
| sonra | Yıldız, ekran 10 dk, arka planda dinleme | — | 56+ |

**Neden satış anı 2. değil (Nassim sordu):** Deneme sonu ekranını yalnız denemesi biten okur görür. Bu sayı küçük: 4 Aralık'ta 6 deneme vardı, bugünkü sayıyı editör çekecek. Yarım bırakma ise her yeni okuru etkiliyor. **Sean şerh düştü:** Deneme bitişleri yılbaşı haftasına denk gelirse 4. adım öne alınmalı. Bu yüzden editör deneme bitiş tarihlerini çeker; 55'in tarihi buna göre gözden geçirilir.

**Sıradan bağımsız hatalar:** Bunlar bozuk çalışan şeyler, ilk derlemeye girer, her biri ayrı doğrulanır.
- Hatırlatmanın unutulması (Mehmet'in 2. gözlemi).
- Baba Yaga vurgu kayması.
- N2, eğer çizim hatası çıkarsa.
- Okurun seçtiği saatte push (sunucu; Mehmet'in 00:51 kararı).

## Adım 1: ayrıntı (şimdi)
1. **Neden (kodda doğrulandı):** `JourneyService.cs:621–640`. Ücretsiz okurda sıradaki durak, günlük hak kullanıldıysa `Tomorrow` dönüyor; 1. durak için ayrı bir kural yok. Yerel depoda H1'in dalı ya da commit'i yok.
2. **Düzeltme:** Tek sunucu PR'ı, T000000000.1'deki tanımla: 1. durak her zaman `Open` döner ve günlük haktan düşmez. Okurun seçtiği saatte push da aynı PR'a girebilir: ikisi de sunucuda ve ikisi de sürüm beklemiyor.
3. **Doğrulama:**
   - T000000000.4'teki üç test.
   - Canlıda misafir hesapla: hakkı kullanılmış okur yeni yolculuğun 1. durağını "Oku" görüyor ve açabiliyor.
   - 50 ve 52'de düğme "Oku".
4. **Bitti tanımı:**
   - Canlıda iki platformda ekran görüntüsü.
   - 7 gün boyunca, yeni okurda 1. durakta Premium ekranına giden kimse yok (`paywall_shown` {kaynak: journey}, durak 1).
   - Ölçü: 1. durağı bitirme oranı, önce ve sonra 14 gün.
5. Mehmet'e: "yap" (dağıtım).

## Adım 2: ayrıntı (Adım 1 bitince)
1. **Tek doğru ilerleme kaynağı:**
   - Okuyucu, son okunan yer kaydına toplam sayfa sayısını da yazar.
   - İlerleme = (sayfa + 1) / toplam sayfa.
   - "Bitti" bilgisi ilerlemeden değil, sunucunun bitirilenler listesinden gelir.
   - 2000 karakter varsayımı dört yerden de kalkar ve tek yardımcı fonksiyona bağlanır.
   - Eski kayıtlarda toplam sayfa yoksa metin uzunluğundan tahmin edilmez: ilerleme çubuğu gizlenir, raf yine çıkar.
2. **Keşfet rafı:**
   - Bitirilmemiş, son açılan metin.
   - Erişimi açıksa okuyucuyu kaldığı yerden açar. Kapalıysa raf o metni göstermez (H3 canlıda doğrulanana kadar).
3. **Ana sayfa:** Toplantı karar 1'deki "Kaldığın yer" kartı, K1a şartıyla. "Neden bıraktın" kartı kaldırılır. Yolculuk durağı yarıdaysa kart düğmesi "Devam et".
4. **Doğrulama:**
   - Simülatörde üç metinle: 1 sayfalık A1, 3 sayfalık A2, uzun B1. Her birinde 1. sayfada çık; Keşfet ve ana sayfa görüntüsü al.
   - Her yazı boyutunda tekrarla: sayfa sayısı değişir, ilerleme doğru kalmalı.
   - Bitirilen metin rafta görünmemeli.
5. **Bitti tanımı:**
   - Görüntüler Dieter ve Don'dan geçti.
   - Mehmet'in telefonunda Keşfet'te yarım metin görünüyor.
   - Ölçü: yarıda kalan metnin 7 gün içinde bitirilme oranı (52 tabanıyla), `continue_card_shown/tapped`.

## Adım 3 ve 4
Adım 2 bitince aynı biçimde ayrıntılanır. Şimdi yazılmaz: önceki adımın verisi sonrakini değiştirebilir.

## Paralel salt okuma (editör, hemen)
- N2 kanıtı: Mehmet'in hesabında `streak_celebration_shown` ve rozet olayları, saatleriyle. Simülatörde yeni hesapla ilk hikâye bitişinin ekran kaydı.
- Adım 2 için gerçek karakter uzunlukları: bütün etkin metinlerin `contentLength` dağılımı. Hesap, gerçek uzunlukla N1 sonucunu doğruluyor mu?
- Denemesi 20 Ara – 10 Oca arasında bitecek okur sayısı (Sean'ın şerhi).
- Toplantı raporundaki B listesi (K1a, K1b, K5, K7, K8).

## Güncelleme (01:45, Mehmet)
- **N2 netleşti:** Test menüsünde kutlama çalışıyor, gerçekte hiç çıkmamış. Yani çizim sağlam, sorun tetiklemede.
  - En güçlü aday: quiz ve kelime çalışması `lastActivityAt`'i yazmıyor.
  - Bozuk çalışan bir şey olduğu için 53'e girdi.
  - Halkaları %15 küçültme de aynı ekranın işi, aynı PR'a girdi.
- **Haftalık özet:** İçerik planı 13 Aralık'ta hazırlandı. Mehmet'in asıl itirazı olan görsel tasarım hiç yapılmadı; "yaptık" denemez. Adım 3'e (54, "kutlama ve motivasyon") girdi: önce veri, sonra iki görsel yön, sonra Mehmet seçer.
- **Profil anında güncellenmiyor** (`profile_page.dart:546–552`) ve uygulama geneli tarama: 53.
