# Kapak isteği: A1 başlangıç yolculuğunun 4 yeni metni (11 Aralık 2026)

**Mehmet, 11 Ara:** "Kapaklar için ekibe mesaj at, onlar halletsin ve yüklesin."
**Durum:** metinler canlı veritabanında **kapalı** (IsActive=false); ses üretiliyor. Kapak gelmeden açılmayacaklar. Bu yüzden kapak A1 başlangıcının yeni hâlinin tek engeli.

| Durak | Id | Slug | EN / TR ad | Kapak tarifi |
|---|---|---|---|---|
| 1 | 1275 | family-show-me-your-dinner | Show Me Your Dinner / Akşam Ne Yedin? | `faz1_pilot/02_family-show-me-your-dinner.md` §12 |
| 2 | 1276 | family-one-more-story | One More Story / Bir Masal Daha | `faz1_pilot/03_family-one-more-story.md` §12 |
| 3 | 1278 | mystery-who-ate-my-biscuits | Who Ate My Biscuits? / Bisküvileri Kim Yedi? | `faz1_ilk_parti/05_mystery-who-ate-my-biscuits.md` §12 |
| 4 | 1277 | daily-life-lights-out | Lights Out / Işıklar Söndü | `faz1_ilk_parti/02_daily-life-lights-out.md` §12 |

## Karar ekipte (Dieter + Nassim)
Dört tarifte de insan ve yüz var (uyuyan baba ve kız, masa altındaki kadın, anne yüzü). Eylül kapak kuralı "tek nesne, yazı ve yüz yok" idi (`raporlar/2026-12-01_kapak_uretimi.md`). Başlangıç durakları "bağ kurma" yeri (Mehmet: "ilk metinlerde maksimum bağ kurmalıyız"); insanlı sahne mi, kuralı koruyan tek nesne mi (ör. telefonda tabak, yarım kalmış masal kitabı ve kumanda, boş bisküvi kutusu, karanlık ekran), ekip seçsin ve gerekçesini yazsın. İnsan çizilecekse yapay yüz bozulmasına (el, göz) karşı varyantlar dikkatle elensin.

## Üretim (önceki hatla aynı)
- Leonardo, Mehmet'in Chrome oturumu; şifre girilmez. Phoenix 1.0 · Illustration · Quality · 2:3 · 4 varyant · istem güçlendirme kapalı. Metin başına 32 jeton, dördü ~128 (kalan bakiyeyi rapora yaz).
- Tarif Türkçe düz metin; Leonardo'ya İngilizce istem + negatif istem (yazı, harf, imza, filigran) olarak çevrilsin.
- Seçilen varyant alttan %9 kırpılır, JPEG kalite 0.92, 1248×1704.
- Dosya adı: `cover-<slug>-1112.jpg`. Klasör: `~/DailyEnglish-kapak/a1_baslangic/secilen/`. Kontak sayfası aynı klasöre.
- Dört kapak rafta yan yana ve canlı A1 kapaklarıyla (One Hundred, Rabbit Island) bir arada bakılsın: aynı aileden mi duruyor?

## Yükleme
Kapaklar sunucu deposunun `wwwroot/images/readingtexts/` klasöründen yayına gider (sunucu yayını). Ekip dosyaları klasöre koyunca editör sunucu PR'ını ve `ImageUrl/IconUrl` betiğini hazırlar; PR birleştirme ve canlıya yazma Mehmet'in "yap"ıyla. Ekip bitirince bu dosyanın sonuna "Bitti" satırı ve seçilen varyantların kısa gerekçesini yazsın.

## Bitti (11 Ara, ekip: Dieter + Nassim)
**Karar: insan yüzü yok; Eylül paketinin "Sessiz Sahne" ailesi, "bir kişinin az önce bulunduğu yerde tek nesne".**
- **Gerekçe:** Bağ, yüzden değil, okurun kendi hayatından tanıdığı andan geliyor: dik duran telefon ve tabak, yüzüstü bırakılmış masal kitabı ve kumanda, boş bisküvi kutusu, mum ışığında iki kupa. Kişi sahnede yok ama izi var.
- Yapay zekâ yüzlerindeki bozulma riski (el, göz) sıfır.
- Eylül'deki 146 kapakla aynı dil.
- **Nassim:** canlı A1 kapaklarından One Hundred'da insan figürü var, yani kural canlıda zaten esnemiş. Rafta karışık durmuyor (kontak sayfası); kabul.

| Durak | Slug | Seçilen | Neden |
|---|---|---|---|
| 1 | family-show-me-your-dinner | 5. üretimin 4. varyantı | İlk üretimdeki ketçap şişeleri bilinen bir markanın etiketine benziyordu (motor: gerçek marka yok). Etiketsiz cam kavanozla yeniden üretildi. Seçilende dik duran telefon görüntülü konuşmayı hissettiriyor; tavuk, pilav, ekmek, lamba var. |
| 2 | family-one-more-story | 2. varyant | Yıldızlı battaniye, yüzüstü masal kitabı, kumanda, sarı gece lambası, aralık kapıdan mavi ışık. Üst üçte bir sakin. |
| 3 | mystery-who-ate-my-biscuits | 2. varyant | Açık mavi kutu, içinde birkaç bisküvi, masada kırıntı, boş sandalye. Gizem var, yüz yok. |
| 4 | daily-life-lights-out | 1. varyant | Mum ışığında iki kupa, kanepe, kapalı karanlık televizyon. En sade ve en sıcak varyant. |

**Teknik:**
- Phoenix 1.0 · Illustration · Medium · Quality · 2:3 · 4 varyant · istem güçlendirme kapalı.
- Alttan %9 kırpıldı, JPEG kalite 0.92, 1248×1704.
- **Jeton:** 18.171 → 18.011 (5 üretim × 32 = 160).

**Dosyalar:**
- Kapaklar: `~/DailyEnglish-kapak/a1_baslangic/secilen/cover-<slug>-1112.jpg`.
- Kontak sayfası: aynı klasörde ve depoda `faz1_ilk_parti/kapaklar/kontak_raf.jpg`.

**Sıradaki (editör):** sunucu PR'ı ve `ImageUrl/IconUrl` betiği. Birleştirme ve canlıya yazma Mehmet'in "yap"ıyla.
