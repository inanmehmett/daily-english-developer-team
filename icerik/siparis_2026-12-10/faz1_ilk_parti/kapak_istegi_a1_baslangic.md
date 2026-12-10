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
