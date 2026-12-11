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
