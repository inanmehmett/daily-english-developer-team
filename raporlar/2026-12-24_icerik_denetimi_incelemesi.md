# İçerik denetimi (ChatGPT) incelemesi (24 Ara 2026 gece)

**İncelenen:** `ANA_RAPOR_v68.md`, `icerik_kaydi_v52.csv` (450 satır, 301 aktif), `ses_yonetmenligi_kaydi_v05.csv` (301 satır). **Sürümler aynı değil:** rapor v68 (276/301 ilk okuma), tablo v52 (204/301). Asıl düzeltme önerileri ayrı dosyalarda (`A2_denetim_*`, `B1_denetim_*`, `B2_denetim_*`); bize gelmedi.
**Karşılaştırma:** canlı metin dökümü (1 Ara), katalog ve okur sayıları (17 Kas), doğruluk taraması (11 Ara), sunucu `origin/master`, uygulama 1.0.6.

## Doğrulananlar
1. **1072 "The Year They Bought Nothing" (B2, aktif) British Council'ın "The Buy Nothing movement" metninden türemiş görünüyor.** Aynı olgular: £1.000 ve %4, £670 ve üçte iki, 300.000 ton, satılamayan bağış, 1990'lar Kanada, influencer'lar, iki Kanadalı arkadaş, aynı aşama sırası, 55.000 dolar. Cümleler yeniden yazılmış. Hukuki hüküm değildir. Kaynak: https://learnenglish.britishcouncil.org/free-resources/reading/b2/buy-nothing-movement
   - Slug `daily-life-buy-nothing-v2`; 7 Ağustos "arşiv yeniden yazımları" partisinden. Eski hâli `buy-nothing-trend`. **Aynı partide 27 metin var**, bazıları başlangıç durağı (1083, 1070, 1077, 1085). Eskilerinin kaynağı bilinmiyor. İlk bakılacak: 1074 Dylan, 1086 elektrikli araç, 1087 British Museum, 1066 Diwali.
2. **Somut metin hataları canlı dökümde var:** 1030 Tom Sawyer "still??"; 1090 Define Adası "He named Pew before I did not."; 951 "more long".
3. Bilgi hataları: 11 Ara taramamızla aynı yönde (71 metinde 186 işaret). Yeni iş değil, aynı iş.

## Geçerli olmayan ya da çözülmüş
- **"P0: Türkçe çeviri uyumsuz/boş" (120, 148, 153, 154, 156, 161…):** ana `Translation` alanı 1.0.6'nın hiçbir ekranında kullanılmıyor; okur cümle çevirisini ayrı tablodan (`SentenceTranslations`) görüyor. P0 değil. Eski sürümler ve web okuyucusu bakılmadı.
- **"Gerçek ses bilinmiyor":** koddan belli: metnin sesi, yoksa serinin sesi, o da yoksa `chirp3-hd-charon`. Klibi üretilmemiş metinde oynatıcı görünmez.

## Zayıf yanı
- Puanlar ayırt etmiyor: 166 puanın ortalaması 85,7, standart sapması 6,2. Doğrulanmış puan 0. Vitrin kararı bu puanla verilmez.
- **Okura göre sıralanmamış.** 17 Kasım'da müşteri başlangıçlarının %77'si dört metindeydi (916, 120, 1023, 1024). 287 aktif metnin 255'ini hiç müşteri açmamıştı; uzun klasiklerin 23'ünün 23'ü sıfırdı. Rakam 5 haftalık, yenilenecek.
- En çok okunan seviye A1'in 38 metni hâlâ "yeniden doğrulanacak".

## Ekip kararı
1. C1/C2 ve uzun klasiklerde denetim durur, raporlar saklanır. Okur sayısı öncelik ölçüsüdür, kalite ölçüsü değil (24 Ara düzeltmesi). Güncel sıra: `ortak/icerik_veri_paketi.md`.
2. Sıradaki denetim yalnız ilk yolculuk ve en çok açılanlar: 1275, 1276, 1278, 1277, 916, 1083, 124, 1085, 1070, 1077, 1045, 1023, 960, 962, 961, 148, 120, 1024, 1037.
3. 1072 kapatılsın (Mehmet'in "yap"ı gerekir). Arşiv partisinin kalan 26 metni için köken kontrolü.
4. Bildirim işi birinci iş olarak kalır; bu iş araya girmez.

## İtirazlar
- Nassim: "Okunmayan metin düzeltilmesin" kendini doğrulayan bir döngü olabilir; belki kötü oldukları için açılmıyorlar. Kısmen kabul: keşif sorunu ayrı ölçülür, ama 11 bin kelimelik bir kitabı düzeltmek ilk hikâyeyi bitirtmez.
