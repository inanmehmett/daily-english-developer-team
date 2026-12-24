# İçerik sürümü 2026-12-24: dört A1 başlangıç hikâyesi, okur verisi

**Ne zaman ve neyle çekildi:** 24 Ara 02:33 TR (23 Ara 23:33 UTC), salt okuma. Sunucu `master` 5749defd.
**Kimler sayıldı:** müşteri hesapları; test hesapları hariç. Tablolarda yalnız toplam sayı var, kişi yok.
**Kapsam:** dört yeni A1 başlangıç hikâyesi ve karşılaştırma için eski dörtlü. Paketin geri kalanı (bütün metinler tablosu, tam metinler) sırada.

`starter-a1` yolculuğu şu sırayla gidiyor: 1275 > 1276 > 1278 > 1277. İlk 4 durak ücretsiz.
- Eski dörtlü 916, 1083, 124 ve 1085 idi. 11 Ara'da yerini yeni dörtlü aldı; bu yüzden eski dörtlünün son 7 gün sütunu boşa yakın.
- Bu yolculuk 202 müşteriye atanmış, 26'sı son 7 günde.

## 1. Başlatan, bitiren, süre
| ID | Başlık | Başlatan | Bitiren | Oran | 30 gün (başlatan/bitiren) | 7 gün (başlatan/bitiren) | Bitirenin ortanca süresi | İlk okunan metin olduğu okur |
|---|---|---|---|---|---|---|---|---|
| 1275 | Akşam Ne Yedin? | 68 | 52 | %76 | 68/52 | 22/16 | 4 dk 15 sn | 36 |
| 1276 | Bir Masal Daha | 46 | 37 | %80 | 46/37 | 19/13 | 4 dk 24 sn | 0 |
| 1278 | Bisküvileri Kim Yedi? | 18 | 16 | %89 (az veri) | 18/16 | 9/7 | 4 dk 58 sn | 3 |
| 1277 | Işıklar Söndü | 14 | 12 | %86 (az veri) | 14/12 | 6/4 | 5 dk 11 sn | 1 |
| 916 | İki Bardak Çay | 213 | 171 | %80 | 71/57 | 3/2 | 4 dk 53 sn | 112 |
| 1083 | Her Sabah Aynı Tilki | 123 | 88 | %72 | 65/48 | 1/0 | 6 dk 7 sn | 17 |
| 124 | Londra'da İlk Ramazan | 121 | 109 | %90 | 89/78 | 0/0 | 4 dk 33 sn | 74 |
| 1085 | Finalde Yedek | 26 | 19 | %73 | 17/11 | 0/0 | 6 dk 53 sn | 3 |

- **Süre:** bitirenin o metindeki bütün okuma oturumlarının toplamı. Yeniden okuma da bu toplama giriyor.
- **İlk okunan metin olduğu okur:** okurun en eski ilerleme kaydının bu metin olduğu okur sayısı.

## 2. Duraklar arası geçiş (yeni dörtlü)
| Durak | Bitiren | Sonraki durağı başlatan | Oran |
|---|---|---|---|
| 1. 1275 → 1276 | 52 | 34 | %65 |
| 2. 1276 → 1278 | 37 | 14 | **%38** |
| 3. 1278 → 1277 | 16 | 11 | %69 |
| 4. 1277 → (yolculuk biter) | 12 | – | – |

**En büyük kayıp 2. duraktan sonra.** 1276'yı bitiren her üç okurdan ikisi 1278'i açmıyor. ~~Dört durak da ücretsiz olduğu için bu kayıp ücretsiz sınırdan gelmiyor.~~ **Düzeltme (24 Ara, ekip haklı):** ücretsiz duraklar da günlük hakkı harcıyor (`FreeUnlockService.UnlockJourneyStopAsync`); 13 Ara'dan beri yalnız 1. durak harcamıyor. Sınır ve hikâye ayrımı: `durak_gecisleri.md`.
- Bu bir **hipotez** (1 veri noktası): neden geçmedikleri ölçülmüyor.
- Bakılabilecekler: 1276'nın sonu, sıradaki kartı ya da günün saati (masal hikâyesi, gece).

## 3. Etkileşim (okur başına ortalama)
| ID | Kelime dokunuşu | Cümle dokunuşu | Ses dinleyen |
|---|---|---|---|
| 1275 | 9,0 | 3,9 | %72 |
| 1276 | 9,1 | 5,4 | %63 |
| 1278 | 7,3 | 9,7 | %79 |
| 1277 | 6,9 | 9,4 | %69 |
| 916 | 14,5 | 3,8 | %75 |
| 1083 | 15,7 | 4,5 | %64 |
| 124 | 17,0 | 2,4 | %69 |
| 1085 | 24,9 | 7,4 | %70 |

- Dokunuş kaydı 15 Eyl 2026'dan beri tutuluyor.
- Yeni dörtlüde kelime dokunuşu daha az: okur başına 7–9, eski dörtlüde 14–25. Yeni metinlerin kelimesi daha tanıdık olabilir; bu bir **hipotez**.
- 1278 ve 1277'de cümle dokunuşu yüksek, okur başına yaklaşık 9,5.

## 4. Bırakılan yer (bitirmeyenlerin son ilerlemesi)
| ID | 53 öncesi, %0–25 | 53 sonrası, %0–25 | %25 ve üstü |
|---|---|---|---|
| 1275 | 11 | 5 | 0 |
| 1276 | 5 | 4 | 0 |
| 1278 | 1 | 1 | 0 |
| 1277 | 1 | 1 | 0 |
| 916 | 41 | 1 | 0 |
| 1083 | 34 | 1 | 0 |
| 124 | 12 | 0 | 0 |
| 1085 | 7 | 0 | 0 |

**Ölçüm şüpheli.**
- Bitirmeyen 125 okurun hepsi %25'in altında görünüyor, 53'ten sonra başlayan 13 okur da dahil.
- İki olasılık var: okurlar gerçekten ilk sayfada çıkıyor, ya da bitirmeyenin ilerleme yüzdesi hiç yazılmıyor.
- Bu tablo, ilerleme kaydı doğrulanmadan editoryal karara dayanak yapılmamalı.
- 53 ayrımı yaklaşık: 19 Ara 00:00 TR'den önce ve sonra başlayanlar.

## 5. Quiz
| ID | Çözen | Ortalama | Geçen |
|---|---|---|---|
| 1275 | 35 | %73 | %76 |
| 1276 | 27 | %79 | %97 |
| 1278 | 11 | %65 | %82 |
| 1277 | 12 | %70 | %79 |
| 916 | 125 | %73 | %82 |
| 1083 | 67 | %72 | %64 |
| 124 | 69 | %87 | %97 |
| 1085 | 15 | %65 | %56 |

Soru başına doğru oranı, yeni dörtlü:

| ID | Soru | Cevap | Doğru |
|---|---|---|---|
| 1275 | 1 What is Leo's dinner? | 41 | %63 |
| 1275 | 2 Whose dinner does Leo show to Mum? | 41 | %93 |
| 1275 | 3 Leo cooked the chicken and rice. (D/Y) | 41 | **%56** |
| 1275 | 4 "Give me my ___" | 41 | %83 |
| 1275 | 5 Why does Mum call Mrs Hill every evening now? | 41 | %71 |
| 1276 | 1 What does Dad want to do? | 30 | %77 |
| 1276 | 2 Which story does Mia ask for last? | 30 | %77 |
| 1276 | 3 Mia fell asleep before Dad. (D/Y) | 30 | %87 |
| 1276 | 4 "It was not ______." | 30 | %63 |
| 1276 | 5 Why did Dad not see the match? | 30 | %93 |
| 1277 | 1 What does Paul say when Nina wants to talk? | 14 | %86 |
| 1277 | 2 What does Nina bring back? * | 14 | %93 |
| 1277 | 3 The lights are out in the whole street. (D/Y) | 14 | **%36** |
| 1277 | 4 "They want my ______" | 14 | %79 |
| 1277 | 5 Why do the lights go out? | 14 | %57 |
| 1278 | 1 Who says "Not for me" on Monday? | 11 | %64 |
| 1278 | 2 Where does Nora wait in the evening? | 11 | %91 |
| 1278 | 3 ** | 11 | %55 |
| 1278 | 4 "A mouse ______ open a box, Ben." | 11 | %55 |
| 1278 | 5 ** | 11 | %64 |

\* Soru metni bugün değişti (#87), şıklar aynı kaldı; eski cevaplarla karşılaştırılabilir.
\*\* Soru bugün tamamen değişti (#87). Tablodaki cevaplar ESKİ soruya ait ("Ben ate the biscuits…", "What is in the blue box…"); yeni sorunun verisi yok.

- 1277 S3 dikkat çekiyor: 14 cevapta doğru oranı %36. Bu **hipotez** (1 veri noktası, az veri): soru, okurun "bütün sokak" ayrıntısını kaçırdığı yeri ölçüyor olabilir.
- Dört hikâyenin doğru/yanlış sorularının hepsinin cevabı "False" idi; 1278 S3 değişikliğiyle bu kırıldı.

## Toplanamayanlar ve sınırlar
- Onboarding sonrası önerilme: ayrı bir kayıt yok. Yalnız yolculuk ataması ve "ilk okunan metin" sayılabildi.
- Cümle çevirilerinin canlı hâli ve ses üretim ayarları (kuyruk T-İÇERİK 4) bu dosyada yok; sırada.
- Metinlerin md5'i 11 Ara'daki yükleme betiğindeki değerle aynı: hikâye metinleri yayından beri değişmedi. 24 Ara'da yalnız quiz ve balonlar değişti (#87).
