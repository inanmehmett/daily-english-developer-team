# Yönetim paneli: Abonelikler ve Kullanıcılar incelemesi (3 Ara 2026, 00:45)

**İsteyen:** Mehmet, 3 Ara 00:43: "Admin panelde abonelik ve kullanıcı sayfasını incele. Eksik ya da geliştirilmeli dediğin şeyler var mı? UI ve UX açısından da değerlendir." · **Bakan:** ekip (Don akış, Dieter yerleşim, Nate veri, Kent güvenlik). Canlı panel, Mehmet'in tarayıcısı, salt okuma; hiçbir düğmeye basılmadı.

## Önce bir düzeltme
3 Ara 00:40'ta Mehmet'e "panelde olay geçmişi yok" dedik. **Yanlıştı.** Abonelikler sayfasında "Son abonelik olayları" (son 14 gün) var. Biz kodun yereldeki eski kopyasına bakmıştık, canlı sayfaya değil. Kuyruk 33 buna göre düzeltildi.

## 1. Acil: kayıt 37 panelde yanlış görünüyor, erişimi de kesilmiş olabilir
- **Panel:** 37 "Deneme ödemeye dönmedi", erişim **Yok**, yenileme **Açık**.
- **Play Console (00:40):** yenileme siparişi **Beklemede**. Google ödemeyi 24 saatlik sessiz süre içinde deniyor; bu sürede abonelik **ACTIVE** sayılır ve kullanıcının erişimi sürmeli.
- **Sorunlar:**
  - Sunucu deneme bitince erişimi bitiş tarihine göre kesmiş görünüyor.
  - Ödeyecek kullanıcı şu an Premium'suz.
  - Panel de onu "dönmedi" diye sayıyor; "Deneme ödemeye dönmedi: 4" sayısı yanlış.
- **İstenen (kuyruk 32'ye eklendi, öncelikli):** Android'de bitiş tarihi geçmiş ama yenilemesi açık abonelik, Google'dan son durum gelene kadar erişimli sayılsın; panelde "Ödeme bekleniyor" diye görünsün. iOS'ta karşılığı faturalama yeniden denemesi ve ödemesiz süre (billing retry, grace period); aynı kural.

## 2. Abonelikler sayfası
**İyi olanlar:**
- Üstteki dört sayı.
- Olay akışı: Türkçe etiketler, tekrarlar ayıklanmış.
- Deneme sonuçlarının dökümü.
- "Profil önbelleği Premium diyor ama erişimi süren aboneliği yok: Seda" uyarısı.

**Eksik ya da yanlış:**
| # | Gözlem | Öneri |
|---|---|---|
| 2.1 | Yaklaşan yenilemeler yok. 22'nin bugün 14:41'deki yenilemesi ancak Premium listesinde bitiş tarihinden anlaşılıyor | En üstte **"Önümüzdeki 7 gün"** kutusu: kim, ne zaman, yenileme açık mı, tutar |
| 2.2 | Gelir yok: olaylarda tutar yok, ay toplamı yok | Olaylarda tutar (TL); üstte "Bu ay alınan" ve "Yıllıklar dahil yaklaşık aylık gelir" |
| 2.3 | "Platform" sütununda iOS'un yanında "Ücretli" ya da "Deneme" yazıyor. 36 hiç ödemediği hâlde "iOS Ücretli" görünüyor. Muhtemelen ortam ya da ödeme türü etiketi | Sütunu ayır ya da kaldır; "Ücretli" yalnız gerçekten ödeyende |
| 2.4 | Durum, Deneme ve Erişim sütunları birbirini tekrar ediyor, bazen çelişiyor (37) | Tek "Durum" sütunu, mağazanın son durumuyla: Denemede · Denemede, kapatacak · Ücretli · Ödeme bekleniyor · Bitti |
| 2.5 | Dil karışık: Yearly/Monthly, All/Active/Expired/Trial, "Auto Renew: Yes" | Hepsi Türkçe |
| 2.6 | Bitiş tarihi süzgeci dünü (02.12) varsayılan alıyor; bugünkü kayıtlar dışarıda kalabiliyor | Varsayılan "bugün dahil, son 30 gün" |
| 2.7 | Seda uyarısı var ama ne yapılacağı yok | Uyarının yanında "Profili yenile" ve "aboneliğe bak" bağlantısı |
| 2.8 | Premium listesinde kayıt no yok; olaylarda kullanıcı adı yok; ikisi arasında geçiş yok | Her satırda kayıt no + kullanıcı; tıklayınca aynı ayrıntı |
| 2.9 | Deneme dönüşümü sayı olarak var ama oran yok | "Biten denemelerin %X'i ödemeye döndü (n)" |

## 3. Kullanıcılar sayfası
**İyi olanlar:**
- Üstteki sayılar.
- "Aynı kişi: 2 hesap" ve "misafir · yeni/dönüyor" etiketleri.
- Arama.
- Misafir ve Premium süzgeçleri.

**Eksik ya da yanlış:**
| # | Gözlem | Öneri |
|---|---|---|
| 3.1 | Her satırda **hesap türü seçici** (Müşteri, Promosyon, Tester, Geliştirici, Otomatik) açık duruyor. Kalabalık, ve yanlış tıklama bir müşteriyi sayımdan düşürebilir | Seçici satırdan kalksın, ayrıntıya taşınsın; değişiklik onay istesin |
| 3.2 | "Bugün aktif: 2" (00:44). Gün gece yarısı başladığı için sabaha kadar yanıltıcı | "Son 24 saat aktif" |
| 3.3 | Satırda okuma süresi ve "olay" sayısı var. Olay sayısı anlam taşımıyor | Bitirilen hikâye, deftere eklenen kelime, seviye |
| 3.4 | Abonelikle bağ yok: Durum "Deneme" ama hangi kayıt, ne zaman bitiyor görünmüyor | Durumun yanında kayıt no ve bitiş; tıklayınca abonelik ayrıntısı |
| 3.5 | Süzgeç yok: platform, seviye, kanal (Instagram profil/hikâye, organik), durum (deneme/ödeyen) | Bu dört süzgeç; sıralamaya "bitirilen hikâye" |
| 3.6 | E-postası görünen kullanıcıda da "Play · misafir" yazıyor (ör. ilk satır) | Giriş türü doğru gösterilsin: misafir / Google / Apple / e-posta |
| 3.7 | 514 hesabın 448'i misafir; bu oran sayfada yorumsuz | Üstte "misafirden hesaba geçen" sayısı ve oranı |
| 3.8 | Kullanıcı ayrıntısı listeden okunamıyor (11 sayfa, 50'şer) | Satıra tıklayınca yan panel: ilk gün akışı (kayıt → seviye → ilk hikâye → ödeme ekranı → deneme), son 14 gün |

## 4. Güvenlik (Kent)
- Panel giriş anahtarı adres satırında (`?token=…`). Tarayıcı geçmişine, sunucu ve aracı kayıtlarına düşer; ekran görüntüsünde ya da paylaşılan bağlantıda sızar.
- **Öneri:** oturum çerezi. Anahtar bir kez girilsin, adreste kalmasın.
- Bu inceleme raporunda anahtar yazılı değil.

## Öncelik
1. **Hemen:** 1 (37'nin erişimi ve "ödeme bekleniyor" durumu). Para ve kullanıcı kaybı.
2. **Bu hafta:**
   - 2.1 yaklaşan yenilemeler;
   - 2.4 tek durum sütunu;
   - 2.3 yanlış "Ücretli" etiketi;
   - 3.1 satırdaki hesap türü seçicisi;
   - 4 adresteki anahtar.
3. **Sonra:**
   - 2.2 gelir;
   - 2.9 dönüşüm oranı;
   - 3.4–3.8 kullanıcı ayrıntısı ve süzgeçler;
   - geri kalan küçükler.
