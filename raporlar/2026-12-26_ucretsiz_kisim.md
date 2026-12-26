# Ücretsiz kısım nasıl olmalı? (26 Aralık 2026)

**İsteyen:** Mehmet, 26 Ara 13:03; ChatGPT'nin iki incelemesi üzerine. **Durum: KAPANDI (Mehmet, 26 Ara 13:08).** Ücretsiz kısım bugünkü gibi kalır, ayrı ölçüm yapılmaz (43 ertelendi). Yeni metinler gelince kuyruk 22 ile yeniden bakılır.

## Bugünkü kural (koddan)
| | Ücretsiz | Kaynak |
|---|---|---|
| Her zaman açık | 5 hikâye | `2026-12-24_ig_hikaye_verisi.md` |
| İlk yolculuk | 4 hikâye, 25 Aralık'tan beri beklemesiz | #91 |
| Her gün | 1 yeni hikâye (ilk gün 2), 21 hikâyelik havuzdan ya da yolculuktan; açılan açık kalır | `FreeUnlockService` |
| Sonraki yolculuklar | İlk 2 hikâye, günlük hakla; gerisi Premium | `FreeStopCount` |
| Çeviri | Günde 25; ilk yolculukta sayılmaz | `freemium_limits.dart`, okuma ekranı |
| Kelime defteri | **Toplam 15 kelime** | `freemium_limits.dart` |
| Günün quizi | Açık | |

İncelemedeki "A1 10, A2 2, B1 1 hikâye" ve "günde 50 çeviri" bugünkü kural değil. İncelemenin önerdiği D modeli (ilk 4 hikâye + her gün 1) **zaten bugünkü sistem**. Defter ise orada sınırsız varsayılmış; bizde 15 kelime.

## Ölçülmüş olan (1 Kasım – 25 Aralık, 867 hesap)
| Takıldığı sınır | Kişi | Sonra abone |
|---|---|---|
| Kilitli hikâye | 94 | 5 |
| Kelime defteri | 26 | 2 |
| Çeviri | 15 | 0 |

- Bir sınıra takılan 109 kişiden 6'sı abone oldu, 3'ü ödedi.
- 4+ hikâye bitirip almamış 57 kişiden 3'ü sonra abone oldu, 1'i ödedi.
- 4+ hikâye bitirmiş **ya da** 4+ gün gelmiş 192 kişi ödemedi. 38'i satın almaya basıp tamamlamadı. 114'ü ödeme ekranını en son ilk kurulumda gördü. (57 ile 192 ayrı tanımlardır.)

## Çıkarım
1. **Ücretsizi kısmak satışı artırmaz (güçlü).** Sınıra takılanın azı alıyor; 4 hikâyeye ulaşan zaten 57 kişi.
2. **Okurun istediği şey daha çok hikâye (güçlü).** En çok takılınan yer kilitli hikâye. Premium'un ana sözü bu olmalı; çeviri ve defter ikinci sırada.
3. **Çeviri sınırı satış getirmiyor (zayıf, 15 kişi).** Okuru hikâyenin ortasında durduruyorsa zararı var, faydası yok.
4. **Üst seviyede ücretsiz hikâye çabuk biter (güçlü, kasım sayısı).** 21 Kasım'da ücretsiz hikâye: A1 9, A2 8, B1 5, B2 2. Her gün gelen B1 okuru bir haftada bitirir. Bugünkü dağılım: 43(a).
5. **İkinci teklif kodda var.** İlk yolculuk bitince deneme teklifi çıkıyor (`starterComplete`), üçüncü hikâyede sessiz bir kart. Yeni teklif tasarlamadan önce bunu kaç kişinin gördüğüne bakılır.

## "Düzenli okuyan neden ödesin?" (hipotez)
Ücretsizde her gün bir hikâye okur. Premium'da **istediğini, istediği kadar** okur; dizinin devamını beklemez. Kelimeyi saklamak ve hikâyeyi anlamak bir alışkanlık işidir, orada durdurmak okuru uzaklaştırır.

## Önerilen yön (karar 43'ten sonra, sırayla ve tek tek)
1. İlk yolculuk ve günde bir hikâye **kalır**. İlk Premium ekranı kalır.
2. İlk değişiklik adayı: **çeviri sınırını kaldırmak**. Koşul: takılanların o hikâyeyi bırakıp gittiği görülürse; DeepL maliyeti de hesaplanır.
3. İkinci aday: B1 ve B2 havuzunu doldurmak (kısa hikâyelerden; Mehmet'in 25 Aralık ölçütü).
4. Üçüncü aday: defter sınırını yükseltmek. 26 kişiden 2'si abone olduğu için acele edilmez.
5. İlk yolculuk bitince çıkan teklif, okurun kendi ilerlemesini göstersin; önce gösterim sayısı.

## İtirazlar
- **Sean:** sınır kalkarsa Premium'un sebebi azalır. Cevap: çeviri sınırından satış yok; asıl sebep hikâye.
- **Nassim:** sayılar küçük, 15 kişiden "hiç satış yok" kesin sonuç değildir. Kabul; bu yüzden 43 beklenir.
- **Mehmet'in 25 Aralık çekincesi:** uzun ücretsiz hikâyeler aylık okuma ihtiyacını giderir. 43(a) ayda okunabilen kelimeyi hesaplar.

## Düzeltme: Ali's First Snow
Bitirme oranı yüksek (36/37) ama 28 Kasım'daki dil incelemesinde başlangıç için elenmişti: çok kolay, yetişkine çocuk hikâyesi gibi geliyor, tırnak işaretleri eksik. **Başlangıç hikâyesi olarak önerilmez.** B1 için ilk aday eski hikâye, 1032 (177 kelime).
