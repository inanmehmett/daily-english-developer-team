# İçerik veri paketi, iş tanımı (24 Ara 2026)

**Amaç:** ChatGPT ile süren editoryal çalışma tek bir canlı görüntüye ve gerçek okur davranışına dayansın. **Salt okuma; canlıda hiçbir şey değişmez.** Bildirim taban raporuyla aynı turda çekilir, bildirim kodunu bekletmez.

**İş bölümü:** Ekip ve editör veriyi, kodu, canlı sürümü sağlar. Mehmet ve ChatGPT editoryal, pedagojik ve anlatım değerlendirmesini yapar. Canlıya geçiş yine Mehmet'in "yap"ıyla.

## Teslim: `raporlar/veri_2026-12-24_icerik_paketi/`
- `README.md`: çekim anı (UTC ve TR), sunucu commit'i, tanımlar, toplanamayanlar. Paketin adı **içerik sürümü 2026-12-24**; bundan sonraki bütün raporlar bu adı yazar.
- `icerik_tablosu.csv`: bütün aktif metinler, satır başına bir metin.
- `metinler_A1.md`, `metinler_A2.md`, `metinler_oncelikli_B1.md`: tam İngilizce metin, başlıklar, açıklamalar.

## Sütunlar
| Grup | Alan | Not |
|---|---|---|
| Kimlik | id, slug, EN/TR başlık, EN alt başlık, EN/TR açıklama, seviye, kategori, dizi, bölüm sayısı | |
| Boyut | kelime, cümle, bölüm | "Sayfa" telefona ve yazı boyutuna göre değişir; yazılmaz |
| Okur | tekil başlatan, bitiren, bitirme oranı | 7 gün / 30 gün / tümü ayrı |
| Süre | ortanca okuma süresi | Ortalama yanıltır; ikisi de yazılabilir |
| Bırakma | bitirmeyenlerin son ilerleme yüzdesi: %0–25, 25–50, 50–75, 75–100 | Sürüm 53'ten önceki ilerleme hesabı hatalıydı (kısa metinde %100 görünüyordu); 53 öncesi ve sonrası ayrılır |
| Etkileşim | okur başına kelime ve cümle dokunuşu, ses dinleyen oranı | Kaydın başladığı tarih README'ye |
| Yer | ücretsiz/Premium, yolculuk ve durak sırası, onboarding sonrası önerilme, ilk okunan metin olma sayısı | |
| Ses | gerçekte çözülen ses kimliği, sağlayıcı, klip kapsamı, hız ayarı | metin > dizi > varsayılan Charon |
| Görsel | kapak adresi | |
| Köken | üretim betiği, varsa kaynak, önceki slug | bilinmiyorsa "bilinmiyor" |

## Kurallar
- Yalnız müşteri hesapları (test, geliştirici, promo hariç). Yalnız toplam sayılar; kullanıcı kimliği, ad, e-posta pakete girmez.
- Ölçülmeyen alan `YOK`, sıfır olan `0`. İkisi karıştırılmaz. 20'den az başlatanı olan metnin bitirme oranının yanına `az veri` yazılır.

## Öncelikli 19 metin ve gerekçesi
Okur sütunu 17 Kasım sayımıdır (başlatan/bitiren); "–" o tarihte metin yoktu. Liste kapalı değildir: güncel veri ve henüz keşfedilmemiş güçlü A1/A2 metinleriyle genişler.
| ID | Türkçe başlık | Seviye | Kelime | 17 Kas okur | Gerekçe |
|---|---|---|---|---|---|
| 1275 | Akşam Ne Yedin? | A1 | 176 | – | A1 başlangıç yolculuğu (yeni A1 okurun ilk 4 durağı) |
| 1276 | Bir Masal Daha | A1 | 175 | – | A1 başlangıç yolculuğu (yeni A1 okurun ilk 4 durağı) |
| 1278 | Bisküvileri Kim Yedi? | A1 | 190 | – | A1 başlangıç yolculuğu (yeni A1 okurun ilk 4 durağı) |
| 1277 | Işıklar Söndü | A1 | 192 | – | A1 başlangıç yolculuğu (yeni A1 okurun ilk 4 durağı) |
| 916 | İki Bardak Çay | A1 | 217 | 96/66 | Eski A1 başlangıcı; kasıma kadar gelenlerin okuduğu, hâlâ çok açılan |
| 1083 | Her Sabah Aynı Tilki | A1 | 254 | 18/14 | Eski A1 başlangıcı; kasıma kadar gelenlerin okuduğu, hâlâ çok açılan |
| 124 | Londra’da İlk Ramazan | A1 | 137 | 10/9 | Eski A1 başlangıcı; kasıma kadar gelenlerin okuduğu, hâlâ çok açılan |
| 1085 | Finalde Yedek | A1 | 290 | 4/2 | Eski A1 başlangıcı; kasıma kadar gelenlerin okuduğu, hâlâ çok açılan |
| 1070 | Saati Bilen Kedi | A2 | 291 | 3/2 | A2 başlangıç yolculuğu |
| 1077 | Dokuz Yıl Sonra | A2 | 242 | 0/0 | A2 başlangıç yolculuğu |
| 1045 | Baba Yaga’nın Kulübesi | A2 | 446 | 3/3 | A2 başlangıç yolculuğu |
| 1023 | Tavşan Adası | A2 | 278 | 47/33 | A2 başlangıç yolculuğu |
| 960 | Misafir Tabakları | B1 | 364 | 0/0 | B1 başlangıç yolculuğu |
| 962 | Çöp mü, Kutu mu? | B1 | 366 | 0/0 | B1 başlangıç yolculuğu |
| 961 | Kırk Yıllık Çerçeve | B1 | 390 | 0/0 | B1 başlangıç yolculuğu |
| 148 | İtalyanların Konuşma Aşkı | B1 | 388 | 1/1 | B1 başlangıç yolculuğu |
| 120 | Penguen Neden Uçamaz? | B1 | 307 | 84/48 | Çok açılan metin (17 Kas ve 11 Ara sayımları) |
| 1024 | Islıkla Konuşan Köy | B1 | 278 | 36/23 | Çok açılan metin (17 Kas ve 11 Ara sayımları) |
| 1037 | Eyfel Yıkılacaktı | A2 | 156 | 0/0 | Çok açılan metin (17 Kas ve 11 Ara sayımları) |

## Editoryal öncelik sırası (kabul edildi)
- **P0:** 1072 ve aynı partideki 26 metnin kökeni; ciddi dil, bilgi ve kaynak hataları (seviye ve okur sayısından bağımsız).
- **P1:** ilk okuma deneyimi: onboarding sonrası önerilen ve en çok açılan metinler.
- **P2:** A1 ve A2'nin tamamı: seviye uygunluğu, hikâye, uzunluk, merak, kelime, ses uygunluğu, başlık.
- **P3:** B1–C2 ve uzun klasikler; mevcut raporlar saklanır, sonra sürer.
Okur sayısı öncelik ölçüsüdür, kalite ölçüsü değildir. Editoryal puan ile okur davranışı yan yana okunur.

## Sonraya bırakılan fikir (Mehmet, 24 Ara 11:28: "aklımızda bulunduralım, şimdilik aksiyon yok")
**Balonda kelime yerine kalıp göstermek (özellikle B2–C1).** Örnek: "on that account = bu nedenle", "out of place = yersiz", "come alongside = yanaşmak".
- Altyapı var: yan yana kelimelere aynı elle anlam yazılınca balon bütün kalıbı gösteriyor ("next door = yan ev"). Uygulama güncellemesi gerekmez.
- Sınır: araya kelime giren kalıp birleşmez ("puts the phone down"). Uzun, cümleye özel ifadeler ("go the way such things go") balona değil cümle çevirisine uygun.
- Ele alınınca: önce okuru olan metinler, metin başına en çok 5–8 kalıp. A1–A2 cümle çevirileri bitmeden başlanmaz.
