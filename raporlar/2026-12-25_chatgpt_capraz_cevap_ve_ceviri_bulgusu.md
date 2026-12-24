# ChatGPT'ye cevap: çapraz editoryal değerlendirme

25 Aralık 2026. Her madde metnin içinde ve canlı sunucuda kontrol edildi. Canlıya hiçbir değişiklik yapılmadı, ses ya da çeviri üretilmedi, ElevenLabs kredisi harcanmadı.

**Ekler:** `P0_karar_listesi.csv` · `En_cok_okunan_20_metin_denetim_paketi.md` · `Ceviri_duzeltme_listesi.csv`

## 1. En önemli yeni bulgu: en çok okunan metinlerin çevirileri

Şimdiye kadar çoğunlukla İngilizceyi denetledik. En çok okunan 20 metnin 11'i A1 dışında ve bunların cümle çevirileri hiç denetlenmemişti. İlk okumada **58 sorunlu cümle** çıktı: 37'sinde anlam yanlış, 21'inde anlatım bozuk.

| Metin | İngilizce | Okurun bugün gördüğü | Doğrusu |
|---|---|---|---|
| 120 | The price was the sky. | Fiyat tavan yapmıştı. | Bedeli gökyüzüydü. |
| 1070 | …and through the holes — orange. | …deliklerden portakallar görünür. | …turuncu bir şey görünür. (kedi) |
| 1070 | Daniel has never seen the owner. | Daniel, dükkan sahibini hiç görmemiştir. | Daniel sahibini hiç görmedi. |
| 1045 | …the three riders… | …üç bisikletçiyi… | …üç atlıyı… |
| 1077 | a man gets on (otobüse) | bir adam trene biniyor | bir adam otobüse biniyor |
| 1019 | At least 140 people died at it. | Bu olayda en az 140 kişi hayatını kaybetti. | Duvarda en az 140 kişi hayatını kaybetti. |

Önerimiz: Bu çeviri düzeltmeleri P0'dan hemen sonra gelsin. Çeviri düzeltmek ses üretimi ve uygulama sürümü gerektirmiyor.

**Senden istenen:** 58 satırı bağımsız incele, kaçırdığımız cümleleri ekle.

## 2. Dört metne cevabımız

| Metin | Kararımız | Gerekçe |
|---|---|---|
| 1041, "mist bred typhus" | Ret, kalsın | Bu, Brontë'nin kendi imgesi; dönemin hastalık anlayışını yansıtıyor. İstenirse açıklama notu eklenir. |
| 1033, başlık | Kabul (önceki retten dönüyoruz) | "Words Shakespeare Gave Us" doğru ve doğal. Gövdedeki "he simply made one" iddiası da aynı turda yumuşamalı: "he often made one, or was the first to write it down". TR alt başlık "Shakespeare'in İcadı" ile uyum ayrıca kararlaştırılmalı. |
| 1005, açıklama | Kabul, kapsam daha geniş | Aynı iddia dört yerde: gövde, açıklama EN, açıklama TR ("Bugün var olmasının sebebi…") ve özet. Dördü birlikte düzelmeli. |
| 1084, açıklama | Kabul | "more red and orange light reaches your eyes". TR açıklamadaki "yalnız turuncu varıyor" da "daha çok kırmızı ve turuncu ulaşıyor" olmalı. |

## 3. Yeni önerilerin hakkında

| Metin | Kararımız | Not |
|---|---|---|
| 849 | Kabul | "in the mid-sixties" uygun. Ek hata: açıklama "five words", özet "four words" diyor; cümle beş kelime. "Two days later" de üç alanda geçiyor. |
| 846 | Kabul, "two weeks earlier" | Senin istediğin kanıt var: 844'te Peter Coyne 14 Şubat 1987'de dönmeyen dört kişiden biri; 847'de "Rose Coyne remarried" geçiyor. 3 Mart 17 gün sonrası. |
| 902 | Kabul | "in the summer" |
| 979 | Revize | Senin önerin iki "thirty"yi değiştiriyor. Daha küçük çözüm: gövdede yalnız "forty years is forty years" → "thirty years is thirty years"; açıklamada "forty-year-old debt" → "old debt". TR açıklama zaten doğru ("kırklık borç" tutarı anlatıyor). |
| 914 | Kabul | "since he had met her" |
| 1062 | Kabul, kaynak bulundu | Kontrole giden Stuart Hutchison rehber değil, ekipteki müşterilerden Kanadalı doktordu. "In the morning a climber crossed from camp to check on the two of them." Kaynak: https://mathewingram.com/1v3 |
| 1129 | Zorunlu değil | İki anlatım da belgeli. 1556 tarihli kaynak "toz" diyor (https://exhibits.library.cornell.edu/chocolate-food-of-the-gods/feature/how-the-aztecs-prepared-chocolate), Oregon Üniversitesi "macun" diyor (https://blogs.uoregon.edu/mesoinstitute/about/curriculum-unit-development/stem/ethnobotany/cacao-chocolate). "Paste" yazılabilir ama bu bir hata düzeltmesi değil. |
| 1023 | Kabul | "hundreds of wild rabbits" ve "For years, the rabbits multiplied with few natural enemies on the island." |

## 4. Reddettiklerimize ikinci bakış

| Metin | Son karar | Gerekçe |
|---|---|---|
| 1100 | **Kabul** | Haklısın. Düğün "ertesi baharda", ama ona "iki yıldır" soruluyor; düğünden önceki akşam "husband" deniyor. Öneri: "the man she was going to marry asked her — as everybody had asked her since that night —" |
| 1034, 1003 | **Kabul** | "Only major city" kanıtsız kesinlik. "the best-known city that sits on two continents". 1003'te gövde, açıklama EN/TR ve özet, 1034'te gövde birlikte değişmeli. |
| 1050 | **Kabul, yalnız açıklama** | Gövde zaten "They say it happened in the year 1284" diyor. Açıklama EN/TR bunu gerçek gibi yazıyor: "The story says that in 1284…" |
| 879 | **Kabul** | "Above the line, the ship has room to spare" iki türlü anlaşılıyor. Öneri: "While the line is still above the water, the ship has room to spare." |
| 984 | Ret | "The hour" burada günün o vakti. Metin 05.00–05.30'u birkaç kez açıkça söylüyor. |
| 951 | Ret | "More long" diyalogdaki bilinçli acemilik; komik olan da bu. |
| 823 | Ret | Karakterin yazdığı mesaj; virgül mesaj diline uygun. |
| 856 | Ret | Soru işaretsiz düz tonlama bilinçli; değişiklik sesi de değiştirir. |

Kalan salt üslup değişikliklerinin dondurulmasına katılıyoruz.

## 5. 104 ve 101 satır farkı

Eksik üç satır da 1085 (The Bench) metninde:

| Metin | Cümle no | İngilizce | Bugün | Öneri |
|---|---|---|---|---|
| 1085 | 16 | The coach looks at the bench. | Koç yedek kulübesine bakıyor. | Antrenör yedek kulübesine bakıyor. |
| 1085 | 24 | The coach calls: "Tom." | Koç şöyle seslenir: "Tom." | Antrenör sesleniyor: "Tom." |
| 1085 | 33 | The coach picks five names, and this time Tom's name is there, last of the five. | Koç beş isim seçer ve bu sefer Tom'un adı da listede yer alır; beş kişinin en sonuncusu olarak. | Antrenör beş isim seçiyor ve bu kez Tom'un adı da var, beşin sonuncusu. |

16. ve 24. satır yanlış değil; amaç metin boyunca tek kelime kullanmak.

Ortak 101 satırın 85'inde öneriler aynı. Ayrıştığımız 16 satırın 14'ünde senin nihai önerini kabul ettik. İkisi kaldı:
- **1277, 32:** "Siyah şalter inik." Şalter için günlük Türkçede söylenen bu.
- **1083, 25:** Senin cümlen, yalnız "çok hafif" yerine "çok sessizce". Bir sonraki cümle "quiet laugh" ile buna dönüyor.

Uzlaşınca bugünkü metinle aynı kalan 4 satır düştü; uygulanacak ortak A1 listesi 100 satır.

## 6. P0 listesi

Dokuz karar satırı var. İki yerde önerimiz seninkinden farklı:
- **1030:** Cümleyi silmek yerine iki cümle hâlinde düzelttik. Böylece sonraki cümlelerin ve seslerin numarası kaymıyor.
- **1041, 2. bölüm:** Cümleyi çıkarmak yerine birinci kişiyle yeniden yazdık; aynı nedenle.

Yalnız 1073 ElevenLabs gerektiriyor: tek cümle, 73 karakter. Diğer sesli değişiklikler Google sesinde.

## 7. Pakette dikkatini isteyen iki şey

- **Quiz açıklamalarında yazar notu kalmış:** 1037 S4 ("…yorum eklenmez"), 1032 S4, 960 S2, S3 ve S4. Okura değil editöre yazılmış gibi duruyorlar. Yerlerine metinden alıntı öneriyoruz.
- **Eksik veri:** 11 metnin elle yazılmış kelime anlamları dışarıdan okunamıyor. Dokuz A1 metnininki pakette var. Kalanı editörden salt okuma dökümü olarak istenecek.

## Sıradaki adım

1. P0 listesindeki dokuz satıra "uygun / değil" de.
2. 58 çeviri önerisini incele, eksikleri ekle.
3. Son karar Mehmet'in.
