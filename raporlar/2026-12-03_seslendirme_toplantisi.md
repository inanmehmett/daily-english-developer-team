# Toplantı: seslendirme ElevenLabs'e taşınsın mı? (3 Aralık 2026)

**Katılanlar:** Steve İşler (yönetti), Paul Ulus, Nate Gümüş, Charles Kızılağaç, Kent Bekçi, Nassim Talip.
**Girdi:** `raporlar/2026-12-03_seslendirme_karar_notu.md`, Mehmet'in kör test cevapları ve sözlü notu ("Eric bir tık hızlı gibi geldi ama daha net konuşuyor"). Toplantıdan önce aşağıdaki veri çekildi.

## Toplantı öncesi veri
**1. Müşterilerde ses kullanımı** (canlı veritabanı, 26 Kas – 3 Ara, metin açan müşteriler):

| | Okur | Bitiren | İki ya da daha çok gün gelen |
|---|---|---|---|
| Sesi dinleyen | 66 (%67) | 51 (%77; aralık ~%66–86) | 33 (%50; ~%38–62) |
| Dinlemeyen | 33 | 12 (%36; ~%22–53) | 12 (%36; ~%22–53) |

- Dinleyen müşteri ortanca 18,5 cümle dinlemiş.
- Aralıklar Wilson yöntemiyle yaklaşık hesaplandı. Bitirmede aralıklar örtüşmüyor, geri gelmede örtüşüyor.

**2. Eric v3'ün hızı** (kör testteki iki paragraf, duraklamalar çıkarılmış konuşma hızı):

| Paragraf | Google (hız 0,94) | Eric v3 (hız ayarı verilmedi, yani 1,0) |
|---|---|---|
| Sahra | 3,2 kelime/sn | 3,5 kelime/sn (+%10) |
| Treasure Island | 3,3 kelime/sn | 4,0 kelime/sn (+%19) |

- Eric v3 kelimeleri daha hızlı söylüyor, cümle aralarında daha uzun duruyor. Toplam süre Google'dan uzun.
- Mehmet'in "bir tık hızlı" notu ölçümle tutuyor. Sebep bizim ayarımız: v3 isteklerine hız ayarı gönderilmedi.

## Tur 1: görüşler
- **Paul Ulus (içerik, ses):**
  - Öğrenen için netlik hızdan önemli. Hız bir ayar, netlik değil; Mehmet'in "daha net" demesi v3 lehine en güçlü not.
  - Ama Mehmet'in Google'ı seçtiği tek paragraf diyaloglu Treasure Island'dı.
  - Katalog diyalog ağırlıklı klasiklerle dolu: Tom Sawyer, Alice, Treasure Island ve Peter Pan, her biri 450–650 cümle.
  - v3 diyalogda zayıfsa en büyük metinlerde zayıf demek. Bunu ayrıca dinlemek lazım.
- **Nate Gümüş (veri):**
  - Dinleyenler bitirmede açıkça önde (%77 – %36). Ama bu ilişki, neden değil: hevesli okur hem dinliyor hem bitiriyor.
  - Bu tablo "ses önemli bir özellik" demeye yeter, "daha iyi ses daha çok bitirtir" demeye yetmez.
  - Haftada ~100 okurla ses değişikliğinin etkisini ancak büyükse görürüz. Bu yüzden ölçüm kararın gerekçesi olamaz, yalnız zarar var mı diye bakar.
- **Charles Kızılağaç (ölçme):**
  - Kör test doğru kurulmuş (ses düzeyi eşit, sıra karışık, isimler gizli), ama bir eksiği var: hız eşitlenmemiş. v3 %10–19 hızlı.
  - Hızlı ses başlangıç düzeyinde anlaşılırlığı düşürür, kör testte de aleyhine çalışır.
  - Devam eden testi değiştirmeyelim, yoksa cevaplar karşılaştırılamaz. Hız, motor seçildikten sonra seviyeye göre ayarlanır.
- **Kent Bekçi (geliştirme):**
  - Teknik yol belli ve denendi:
    - paragraf tek istekte üretilir;
    - ses sessizliklerden bölünür;
    - kelime zamanlarını hizalama betiği doldurur.
  - Sunucuya ffmpeg eklenecek.
  - Geri dönüş kolay: her metnin sesi kendi ses kimliğiyle duruyor; Google sesleri silinmez, metin bazında geri alınır.
  - Önce yerelde bekleyen işin (zaman damgalı üretim ve cümle sonundaki bozuk ses düzeltmesi) dala alınması lazım. Yeni iş ayrı dalda, testleriyle, küçük parçalar halinde yapılmalı.
- **Nassim Talip (risk):**
  - Para küçük ve geri alınabilir (~45 $), bu iyi.
  - Riskler başka yerde:
    1. Elde tek dinleyicinin 3 paragraflık seçimi var.
    2. Dinleyen-bitiren farkı neden kanıtı değil.
    3. Tek sağlayıcıya bağlanıyoruz; v3'ün kararlılık durumu ve fiyatın sabit kalacağı doğrulanmadı.
    4. Ücretsiz katman sesleri uygulamaya hiç girmemeli.
  - Ön otopsi: "Bir ay sonra bu iş başarısız oldu, neden?" Cevaplar:
    - diyaloglu metinlerde kötü ses;
    - hizalama betiği çalıştırılmadığı için kelime vurgusu olmayan metinler;
    - hızlı ses yüzünden A1 okurunun sesi kapatması.

## Tur 2: itirazlara cevap
- **Paul, Charles'a:** Hız sabitlenince v3'ün farkı kalır mı? Bilmiyoruz.
  - Karar: kör test sürerken v3'ün hız ayarını kabul edip etmediği ayrıca denenecek. Bu denemenin cevabı testin cevaplarına karıştırılmayacak.
- **Steve, Nate'e:** Ölçüm karar vermiyorsa karar neye dayanır?
  - Nate: kör testte en az 3 gerçek dinleyiciye ve ses kullanımında düşüş olmamasına.
  - Kabul edildi.
- **Steve, Nassim'e:** Sağlayıcı riski karşısında ne yapalım?
  - Kent: üretilen ses dosyaları bizde kalıyor; sağlayıcı değişse de üretilmiş ses yaşar. Risk yalnız yeni metinler için.
  - Kabul edildi.

## Kararlar
| # | Karar | Sahibi | Tarih |
|---|---|---|---|
| 1 | ~~Önce ikinci kör test en az 3 gerçek dinleyiciyle tamamlanıyor.~~ **Değişti (3 Ara, Mehmet'in kararı):** dinleme okuyuculara yaptırılmıyor. Gerekçe: işin ehli olmadıkları için seçimde zorlanırlar. Yerine: Mehmet hızı eşitlenmiş v3 ile iki diyaloglu paragrafı daha kör dinliyor; bir İngilizce öğretmeni bulunursa o da dinliyor. Plan şimdi satın alınmıyor. | Mehmet | 7 Ara |
| 2 | Geçiş eşiği: hızı eşitlenmiş v3, diyaloglu paragrafların çoğunda Google'a kaybetmez **ve** Mehmet'in toplam seçiminde önde olur. İkisi tutmazsa Google'da kalınır. | Steve (karar), editör (sayım) | test bitince |
| 3 | v3'ün hız ayarı ücretsiz katmanda denenir (~300 karakter, yalnız ölçüm, uygulamaya girmez). Çalışırsa seviyeye göre hız önerisi: A1 0,85, A2 0,9, B1 ve üstü 1,0. | editör | 5 Ara |
| 4 | Eşik geçilirse ilk adım yalnız Eylül paketi (~45 $). Katalog ancak Eylül'den sonra tartışılır. | Steve, Mehmet (para) | eşikten sonra |
| 5 | Kod sırası: önce bekleyen zaman damgalı üretim işi dala alınıyor, sonra paragraf üretimi ayrı dalda testleriyle yapılıyor. Her yeni sesli metin için hizalama betiği çalıştırılıyor; çalışmazsa metin yayına girmiyor. | Kent (takip), editör (kod) | Mehmet'in onayıyla |
| 6 | Yayından sonra 14 gün izlenecek: Eylül metinlerinde dinleyen okur oranı ve dinleyen başına cümle. Düşüş görülürse o metinler Google sesine geri alınır. | Nate | yayın + 14 gün |

## Şerhler
- **Nassim Talip:** v3'ün kararlılığı ve fiyatın sabit kalacağı satın almadan önce sağlayıcının kendi sayfasından doğrulansın. **Kabul edildi**, 4. kararın önkoşulu.
- **Paul Ulus:** Diyalog riski kör testteki tek paragrafla sınırlı kalmasın. Eşik geçilse bile Eylül paketinde diyaloglu bir metin yayından önce baştan sona dinlenmeli. **Kabul edildi**, 4. karara eklendi.

## Toplantı sonrası (3 Ara)
- **Mehmet:** dinleme okuyuculara yaptırılmayacak (1. karar değişti).
- **Nesnel netlik ölçümü** (editör, konuşma tanıma modeliyle; ücretsiz): üç paragrafta, modelin seste anlayamadığı kelime oranı.

  | Paragraf | Google | Eric v2 | Eric v3 |
  |---|---|---|---|
  | Eiffel (41 kelime) | %2,4 | %0 | %0 |
  | Sahra (75 kelime) | %4,0 | %4,0 | %5,3 |
  | Treasure Island (63 kelime) | %0 | %0 | %0 |

  Üçü de makine için eşit anlaşılır; hatalar özel adlarda ("Prosperi"). Bu ölçüm sesleri ayırmıyor. Aradaki fark tonlama ve doğallıkta; bu da ancak kulakla değerlendirilir.

## Mehmet'ten beklenen
1. Hızı eşitlenmiş v3 ile hazırlanacak ikinci dinleme sayfasını dinlemek (7 Ara'ya kadar); varsa bir İngilizce öğretmenine de dinletmek.
2. Bekleyen zaman damgalı işin dala alınmasına (commit ve push) onay.
3. Eşik geçilirse plan satın alma kararı.
