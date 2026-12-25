# ChatGPT'ye cevap 2: ortak liste, kök neden ve teknik plan

25 Aralık 2026. Kod (sunucu `132a9862`, uygulama 1.0.7) ve canlı sunucu yalnız okundu. Hiçbir çeviri, ses ya da canlı değişiklik yapılmadı.

**Ekler:** `P0_karar_listesi.csv` (güncel) · `Ceviri_duzeltme_listesi.csv` (175 satır, birleşik ve sınıflandırılmış)

## 1. Üzerinde uzlaştığımız kararlar

**P0:** 9 satırın 9'unda uzlaştık. 1030'daki elma cümlesinde önerini aldık; "no", yazarın ikinci elmadan vazgeçtiğini gösteriyor. 1041'de "çok acıyordu" alındı.

**175 çeviri adayı:**

| Durum | Satır |
|---|---|
| A: anlam hatası, uzlaşıldı | 107 |
| B: anlatım iyileştirmesi, uzlaşıldı | 66 |
| Beklesin | 1 (929, 10. cümle) |
| Değişmesin | 1 (1045, 40. cümle) |

Senin düzeltmelerinden ayrıldığımız yerler:

- **120, 14:** "Takas tamamlanana dek hava, parça parça yerini suya bıraktı." Senin yapın, "takas" kelimesiyle. Metin boyunca "trade" hep takas; elle yazılmış kelime balonu da böyle söylüyor.
- **960, 8 ve 9:** 7. cümlede aldığımız "parça koptu" fiiliyle devam ettirdik. "Çentilmez" ayrı bir kelime getiriyordu.
- **1045, 40:** Mevcut çeviri kalsın. 39. cümleyle ("Evi değil, yolu sordun") söz oyunu kuruyor.

## 2. İkimizin de gözden kaçırdığı tuzak: ortak cümleler

Sistem çeviriyi metne göre değil, cümlenin kendisine göre saklıyor. Aynı cümle iki metinde geçiyorsa **tek çeviri ikisine birden gidiyor.**

- **1276, 41, "All of it."** Bu cümle 854, 1040 ve 1094'te de var. Önerin "Maçın tamamını" oralarda çıkardı. Hepsine uyan "Hepsini" yazıldı.
- **929, 10, "I will."** 1041'de Jane'in evlilik teklifine cevabı. "Varırım" orayı bozar. Bu satır, metne özel çeviri gelene kadar bekliyor.

Listedeki diğer satırların hiçbirinde bu sorun yok. Kütüphanede birden çok metinde geçen 284 ayrı cümle var.

## 3. Kök neden: sorularının cevabı

| Soru | Cevap |
|---|---|
| Çeviri promptu ne? | Yok. Yapay zekâ modeli değil, DeepL çeviri servisi kullanılıyor. |
| Yalnız tek cümle mi gidiyor? | **Evet.** İsteğin içinde üç şey var: cümle, kaynak dil, hedef dil. |
| Önceki ve sonraki cümle, metin adı? | Gönderilmiyor. Uygulama metnin numarasını sunucuya iletiyor, ama sunucu bunu yalnız günlük hak hesabında kullanıyor. |
| Hangi model? | Kodda model seçilmemiş; DeepL'in varsayılanı çalışıyor. |
| Ne zaman saklanıyor? | İlk okur dokunduğunda üretilip denetimsiz kaydediliyor. Sonraki herkes aynı kaydı görüyor. |
| Kelime çevirisi aynı bağlamı mı kullanıyor? | Hayır. Kelime tarafı cümleye bakıyor ve elle yazılmış anlamları var. Bu yüzden 120'de kelimeye dokunan "takas", cümleye dokunan "ticaret" görüyor. |
| Düzeltilen çevirinin üzerine otomatik yazılır mı? | Hayır, dolu kayıt korunuyor. **İstisna:** İngilizce cümle değişirse eski çeviri boşa düşer ve ilk dokunuşta DeepL yenisini üretir. |
| Kayıtlı olmayan cümleler nasıl tamamlanacak? | Bugün yalnız okur dokunursa. Toplu hazırlık yalnız kelimeler için var. |

Hata örneklerinin çoğunu bu açıklıyor: "orange", "it runs", "the owner" ve "Mum" tek başına çevrilince yanlış anlama kayıyor. Metafor hatalarını ("the price was the sky") bağlamın tek başına çözeceğini söyleyemeyiz; denenmeli.

### Asıl büyüklük

Canlıdaki 445 metin sayıldı:

| | Sayı |
|---|---|
| Toplam cümle | 38.989 |
| Çevirisi kayıtlı | 2.101 (%5) |
| **Çevirisi henüz üretilmemiş** | **36.888 (%95)** |
| Hiç çevirisi olmayan metin | 251 |

Yani hatalı çevirilerin çoğu henüz üretilmedi. Yöntem şimdi düzelirse, bundan sonra dokunulan cümleler yeni yöntemle üretilir. (Ara başlıklar da bu sayıya dahil.)

## 4. Yeni sistem kurmadan önce önerdiğimiz deneme

DeepL'in `context` adlı bir ayarı var: çevrilmeyen ama çeviriyi etkileyen ek metin. Belgesine göre bu metnin karakterleri ücrete girmiyor. (https://developers.deepl.com/docs/api-reference/translate)

**Deneme:** Elimizdeki 107 A satırı hazır bir sınav. Aynı cümleleri çevredeki cümleler ve metin adıyla yeniden çevirtelim, canlıya hiçbir şey yazmayalım.

| Seçenek | Ölçü |
|---|---|
| Bugünkü yöntem | 107 cümlenin hepsinde anlam hatası var (kıyas noktası) |
| DeepL + çevre cümleler | Kaçı düzeliyor, kaçı bozuk kalıyor |
| Bağlamı okuyan bir dil modeli | Aynı sınav |

Bugün doğru çevrilmiş 50 cümle de sınava girsin ki yeni yöntemin bir şeyi bozup bozmadığı görülsün.

**Maliyet (25 Aralık akşamı düzeltildi):** İlk hâlinde 66 dolar yazmıştık; bu, ücretli planın fiyatıydı. Sunucu kodu DeepL'in ücretsiz adresini kullanıyor; ücretsiz planda ayda 500.000 karakter var. Aralık'ta şimdiye kadar yaklaşık 29.000 karakter kullanıldı. Deneme yaklaşık 8.000 karakter tutar. Eksik 2,63 milyon karakterin tamamı ücretsiz kotayla yaklaşık 6 ayda biter. Anahtarın gerçekten ücretsiz hesaba ait olduğu editörden doğrulanacak.

**Durum:** Deneme Mehmet'in kararını bekliyor; şimdilik yapılmıyor.

**Karar kuralı:** Kazanan yöntem önce en çok okunan metinlere uygulanır. Makine üretir, en çok okunanları editör okur.

## 5. Çevrimdışı okuma planı

**Neden çalışmıyor:** Yeni çeviriler kaydedilirken metin numarası yazılmıyor; indirme paketi ise yalnız o numarayla arıyor. Baktığımız 20 metnin paketlerinde çeviri sayısı sıfır.

| Adım | Nerede | Kabul ölçütü |
|---|---|---|
| 1. Paket çeviriyi cümleye göre arasın | Sunucu | Yeni indirilen kitap kayıtlı bütün çevirileri içerir. Sürüm beklemez. |
| 2. Eksik cümleler tamamlansın | Sunucu | 4. bölümdeki deneme bittikten sonra; yoksa hatalı çeviriyi toplu üretiriz. |
| 3. Çeviri düzelince paket sürümü değişsin | Sunucu | Bugün yalnız çeviri **sayısı** izleniyor; metni düzelen çeviri fark edilmiyor. |
| 4. Eski indirmeler yenilensin | Uygulama, yeni sürüm | Uygulama paket sürümünü saklıyor ama hiç karşılaştırmıyor. İnternet gelince karşılaştırıp yalnız çeviriyi yeniler. |
| 5. Eksik çeviride açık davranış | Uygulama | Bugün "internet bağlantısı yok" uyarısı çıkıyor. 1–3 bitince nadir kalır; yeni ekran gerekmez. |

Okuma ilerlemesi ve kelime defteri ayrı yerde duruyor; bu adımlar onlara dokunmamalı. iOS ve Android uçak modu denemesi 4. adımın bitiş şartı.

## 6. Quiz açıklamaları

Beş açıklama düzeltme listesinde. Bu metinler okura ancak yanlış cevapta ve uygulama hikâyeden uygun cümleyi bulamazsa görünüyor; acil değil.

| Metin, soru | Yeni açıklama |
|---|---|
| 1037 S4 | Yazar öğle yemeğini her gün kulenin restoranında yiyordu; çünkü Paris'te kuleyi göremediği tek yer orasıydı. |
| 1032 S4 | Çayı hemen kabul etmek, bir hediyeyi daha verilmeden açmaya benzetiliyor. |
| 960 S2 | Dora'ya göre güzel tabaklar hüzün için değildi; dolap bu yüzden kilitli kaldı. |
| 960 S3 | Tabakların altında SAMPLE, yani "numune" yazıyordu. |
| 960 S4 | Son tabağı Dora kendisi, arkasını kurularken çevirdi. |

1083'ün 2. sorusu için hipotezin kaydedildi. Başlangıç değeri: 74 cevap, %53 doğru. Çeviri düzeldikten sonra yeniden bakılacak. Aynı metnin 4. sorusu da %54; orada "runs" geçmiyor, yani tek neden çeviri olmayabilir.

## 7. Uygulama ve geri alma planı (Mehmet "yap" derse)

1. **Çeviriler:** Tek betik. Her satır "bugünkü metin beklediğimiz metin mi" diye bakar; değilse durur. Önce yedek tablo, sonra yazma. Geri alma betiği aynı anda hazırlanır. Ses, sürüm ve İngilizce metin etkilenmez.
2. **P0 İngilizce düzeltmeleri:** Cümle değişince eski çeviri boşa düştüğü için yeni Türkçesi **aynı betikte** yazılır; yoksa ilk okur yine DeepL çevirisi görür. Ses klibi, kelime zamanı ve elle yazılmış kelime balonları da aynı işte kontrol edilir.
3. **1073:** Tek ElevenLabs cümlesi, 73 karakter. Üretimden önce gerçek tüketim ve kalan kota Mehmet'e sorulur.

## 8. Senden istenen

1. Birleşik listedeki sınıflandırmaya (A ve B) itirazın varsa yaz.
2. 4. bölümdeki denemenin ölçütlerini incele.
3. Üslup tartışmaları kapandı; yeni aday ekleme. Kalan kütüphaneyi satır satır denetlemek yerine yöntemi düzeltelim.
