# ElevenLabs ile Eylül paketini seslendirme: araştırma ve karar önerisi (2 Ara 2026)

**İsteyen:** Mehmet, 2 Ara 02:22 ("elevan labs üyeliği için bir araştırma yap … maliyeti ne olur … önceki ve sonraki cümle ile bağlam işini de araştır … hem bizim sistemimizi hem ElevenLabs'i hem de bu işi en iyi şekilde nasıl yaparız"). **Hazırlayan:** ekip. Kaynaklar 2 Ara 2026'da okundu. Kod: `feat/elevenlabs-path` dalı (`b7b4a7d`).

## Karar önerisi
**Model `eleven_v4` (eşit çıkarsa), yöntem cümle cümle üretim, önceki ve sonraki cümle bağlamıyla. Başlangıç Starter planı (ilk ay 1 $). Ölçümden sonra Creator'a ya da Pro'ya geçilir. Eylül paketinin seslendirmesi bağlam ücretsizse yaklaşık 45 $, ücretliyse yaklaşık 136 $.** Bağlamın ücreti bir istekle kesinleşir: ElevenLabs her cevapta harcanan karakteri `character-cost` başlığında bildiriyor. Bunun için tek şart geçerli bir `sk_` anahtarı.

## 1. Maliyet
Seslendirilecek metin: **492.967 karakter** (Eylül paketi, cümle cümle, canlı veritabanından sayıldı). Fiyat bütün planlarda aynı: 1.000 karakter v4, v3 ve Multilingual v2 için 0,08 $, v4 Turbo ve Flash için 0,04 $ ([API fiyatı](https://elevenlabs.io/pricing/api)).

| Bağlam | Model | Ücretlendirilen karakter | Saf | +%15 yeniden üretim |
|---|---|---|---|---|
| Ücretsiz | v4 / Multilingual v2 | 493 bin | 39,4 $ | **45,4 $** |
| Ücretsiz | Flash / v4 Turbo | 493 bin | 19,7 $ | 22,7 $ |
| Ücretli (önceki + sonraki cümle, ~3 kat) | v4 / Multilingual v2 | ~1,48 milyon | 118,3 $ | **136,1 $** |
| Ücretli | Flash / v4 Turbo | ~1,48 milyon | 59,2 $ | 68,0 $ |

Karşılaştırma için: canlıdaki 287 metin 2.284.366 karakter. Bağlam ücretsizse v4 ile yaklaşık 210 $ (%15 payla). Bu iş şimdilik kapsam dışı.

## 2. Plan: kredi mi, karakter mi?
- API fiyat sayfası her planın içerdiği karakteri doğrudan yazıyor: Starter 75 bin, Creator 275 bin, Pro 1,238 milyon, Scale 3,738 milyon (v4, v3 ve v2 için; Flash'ta iki katı). Creator kartında "275k characters of TTS (v4) included" yazıyor. **Yani API'de plan, dolar değeri kadar karakter veriyor (22 $ / 0,08 $ = 275 bin).**
- Web sayfasındaki 121 bin "kredi" sayısı web arayüzü (Studio) içindir. 26. işteki çelişki bu ayrımdan geliyor. Kesin doğrulamayı ilk üretimden sonra hesabın sayacı verir.
- **Bilinmiyor:** plan karakteri bitince otomatik aşım olup olmadığı. Sayfada yazmıyor. Kullandıkça öde bölümü yalnız "kullandığın kadar öde" diyor. Güvenli yol: gerekirse ay içinde üst plana geçmek. Yükseltmede dönem hemen yeniden başlıyor ve kalan kredi yeni kotaya ekleniyor (26. iş).
- **Lisans:** ücretsiz planda ticari lisans yok; bütün ücretli planlarda var. Beta hizmetler hariç, bazı ürünlerin ek koşulları olabilir ([yardım merkezi](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform)). Kütüphane seslerine API ile ücretsiz planda erişilemiyor. Ünlü ses pazarındaki (Iconic Marketplace) sesler zaten kodda engellendi (26.7).

**Plan sırası:**
1. **Starter, ilk ay 1 $:** 75 bin karakter. Bağlam ölçümüne (~500 karakter) ve dinleme denemesine (15 ses × ~400 = ~6 bin) yeter.
2. **Ölçüm sonucuna göre bir ay:**
   - Bağlam ücretsizse **Pro (99 $, 1,24 milyon)**. Paket ve yeniden üretim payı (567 bin) içine sığar. Artan ~670 bin karakter iki ay devreder ve aralık-ocak yeni metinlerine yeter.
   - Daha ucuzu Creator (22 $, 275 bin) ve eksik kalan ~290 bin karakter. Ama aşım koşulu bilinmediği için Pro'yu öneriyoruz. Fark 54 $ ve artan karakter boşa gitmiyor.
   - Bağlam ücretliyse (1,7 milyon %15 payla), Pro yetmez. Ya Scale (299 $, 3,74 milyon) ya da bağlamı kısaltmak (aşağıda 3.3).
3. **Sonrası:** ayda ~50 bin karakter yeni metin ve düzeltme için Starter (6 $).

## 3. Bağlam (request stitching)
1. **Ne işe yarıyor:** ayrı ayrı üretilen parçaların birleşim yerinde çıtırtı, doğal olmayan duraklama ve ton değişikliği oluyor. Bağlam, her isteğe öncesini ve sonrasını bildirerek bunu çözüyor ([ElevenLabs skill belgesi](https://github.com/elevenlabs/skills/blob/main/text-to-speech/SKILL.md)). ElevenLabs etkinin modele, sese ve ses ayarlarına göre değiştiğini söylüyor ([SSS](https://elevenlabs.io/docs/developer-guides/how-to-use-request-stitching)). Bizim cümle cümle üretimimiz tam bu durum.
2. **Hangi modellerde çalışıyor:**
   - **v3'te yok** ([kılavuz](https://elevenlabs.io/docs/eleven-api/guides/how-to/text-to-speech/request-stitching)).
   - **v4'te var.** Kılavuzun güncel örneği `eleven_v4` ile `previous_request_ids` kullanıyor. ElevenLabs v4'ün tanıtımında bağlamın v4'te belirgin biçimde daha güvenilir olduğunu söylüyor ([haber](https://www.unite.ai/?p=474611)).
   - **Multilingual v2'de var.**
   - Bizim kod v3'te çalışmadığı için Multilingual v2'yi seçmişti. v4 o zaman hesaba katılmadı.
3. **Ücret:** resmî belge bağlam metninin ücretlendirilip ücretlendirilmediğini söylemiyor. Üçüncü taraf aracılar ücretsiz yazıyor, ama bu ElevenLabs'in sözü değil ([açık kaynak not](https://github.com/Rowerguy508/ai-radio-dj/pull/364)). **Ölçümle kapanır:** cevaptaki `character-cost` başlığı o isteğin ücretlendirilen karakterini gösteriyor ([kılavuz](https://elevenlabs.io/docs/eleven-api/guides/how-to/text-to-speech/request-stitching)).
   - Ücretliyse bağlamı kısaltırız: önceki ve sonraki cümlenin tamamı yerine son ~150 karakteri ya da yalnız önceki cümle.
   - Ya da `previous_request_ids` kullanırız. Bu, metin göndermiyor, yalnız önceki isteklerin kimliğini gönderiyor.
4. **İstek kimlikleriyle bağlam (`previous_request_ids`):**
   - En çok 3 kimlik gönderilebiliyor ([blog](https://elevenlabs.io/blog/request-stitching-for-text-to-speech-api)).
   - Kimlikler 2 saatten eski olmamalı ve önceki istek tamamen işlenmiş olmalı ([SSS](https://elevenlabs.io/docs/developer-guides/how-to-use-request-stitching), [başvuru](https://elevenlabs.io/docs/api-reference/how-to-use-request-stitching)).
   - Toplu üretimde bir metni baştan sona sırayla üretirken uygun. Ama yalnız bir cümle sonradan yeniden üretilirse komşu kimliklerin süresi geçmiş olur. Orada metin bağlamı gerekir. **İkisi birlikte:** toplu üretimde metin bağlamı ve son 3 kimlik; tek cümle düzeltmede yalnız metin bağlamı.
   - Bağlam her planda var.

## 4. Model
| Model | 1.000 karakter | İstek başına sınır | Bağlam | Not |
|---|---|---|---|---|
| **v4** (`eleven_v4`) | 0,08 $ | 10.000 | var | 28 Eyl 2026'da çıktı. ElevenLabs'in "en yüksek kalite" modeli; sesli kitap ve uzun anlatım için öneriliyor ([belge](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4), [model listesi](https://elevenlabs.io/docs/overview/models.md)) |
| Multilingual v2 | 0,08 $ | 10.000 | var | "Uzun metinde en kararlı" ([model listesi](https://elevenlabs.io/docs/overview/models.md)). Bugünkü kod ayarı |
| v3 | 0,08 $ | 5.000 | **yok** | Dramatik ve duygulu; cümle cümle üretime uygun değil |
| Flash v2.5 / v4 Turbo | 0,04 $ | 40.000 / – | var | Hız için; öğrenen için netlik dinlemede sınanmalı |

**Öneri:** dinleme denemesinde aynı paragraf, aynı ses ve bağlamla **v4 ile Multilingual v2 karşılaştırılsın**. Fiyatları aynı. Eşit çıkarsa v4 seçilsin: daha yeni, bağlamı daha güvenilir, 90'dan fazla dil destekliyor. Flash fiyatı yarıya indiriyor, ama A1–A2 okuru için netlik paradan önce gelir. Denemeye bir Flash örneği de girsin; kulak karar versin.

## 5. Yöntem
- **Cümle cümle üretim kalsın.** Uygulama her cümleyi ayrı klip olarak çalıyor ve cümleye dokununca tekrarlatıyor. Kelime zamanlaması da hizalama betiğinden geliyor. Paragraf üretip bölmek daha az istek demek, ama bölme hatası ve tek cümleyi düzeltmenin zorluğu getiriyor. Bağlam bu farkı büyük ölçüde kapatıyor.
- **Metin değişirse yalnız değişen cümle yeniden üretilir.** Önbellek artık cümle metninin özeti ve ses ile eşleşiyor (17'nin dalı, `0677287`). Değişmeyen cümleler yeniden ücretlenmez.
- **Zamanlama:** `with-timestamps` uç noktası karakter düzeyinde zamanlama veriyor ([başvuru](https://elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps)). Bizim hizalama betiği zaten çalıştığı için zorunlu değil. Betik bir metinde bozulursa yedek yol olarak kalsın.
- **Tutarlılık:** modeller her üretimde biraz farklı çıkıyor. `seed` tutarlılığı artırıyor ama küçük farklar yine de olabiliyor ([belge](https://elevenlabs.io/docs/capabilities/text-to-speech)). Her metne sabit bir seed verilsin; yeniden üretim aynı tona yakın çıkar.
- **Hız:** ses ayarlarında `speed` var. 1,0 varsayılan, altı yavaşlatıyor ([başvuru](https://elevenlabs.io/docs/api-reference/get-voice-settings)). A1–A2 için 0,9 dinleme denemesinde sınansın. Okur hızı uygulamadan da değiştirebiliyor.

## 6. Mağaza beyanı
- **Google Play:** yapay zekâ içerik politikası içerik üreten uygulamalar için. Yalnız yapay zekâyla üretilmiş içeriği barındıran ve kendisi üretemeyen uygulamalar kapsam dışı ([Play yardım](https://support.google.com/googleplay/android-developer/answer/14094294?hl=en)). Bizim ses önceden üretilip barındırılıyor, uygulama üretmiyor.
- **App Store:** resmî bir kural bulamadık. Bir üçüncü taraf yazı, 2.1 kuralının insan yapımı sanılabilecek yapay zekâ içeriğinin belirtilmesini istediğini söylüyor ([yazı](https://dev.to/alichherawalla/enterprise-app-store-rejection-playbook-how-to-ship-ai-features-without-getting-blocked-in-2026-17ko)); Apple'ın metninde doğrulanmadı. **Bilinmiyor.** Ses ayarlarında küçük bir "seslendirme: yapay zekâ" notu zararsız ve yeterli; karar Sean'ın.

## 7. Bizim sistem (kod okundu, `feat/elevenlabs-path`)
| Konu | Durum | Gereken |
|---|---|---|
| Önbellek (aynı sıradaki herhangi sesin klibi) | **Düzeltildi** (`0677287`): metin özeti + ses + dosya varlığı | — |
| Maliyet kaydı | **Var** ama karakteri `text.Length` ile yazıyor; bağlam ücretliyse eksik sayar | Cevaptaki `character-cost` başlığını kaydet |
| Bağlam metni | **Var**: `previous_text` / `next_text`, toplu üretici komşu cümleleri veriyor | Bağlam ücretliyse kısaltma ayarı (ör. 150 karakter) |
| İstek kimlikleriyle bağlam | Yok | Toplu üretimde son 3 `request-id` (isteğe bağlı) |
| Model | Ayarla değişiyor (`ELEVENLABS_MODEL_ID`), varsayılan `eleven_multilingual_v2` | Dinleme denemesinden sonra `eleven_v4` olabilir; kod değişmez, ayar değişir |
| Seed | Yok | Metin başına sabit seed |
| Hız (`speed`) | Yok; ayarlar stability 0,40, similarity 0,80, style 0,30 | Seviyeye göre hız (deneme sonucuna göre) |
| Okur metni açınca anlık üretim | **Kapalı**: okur uç noktası `generateMissing: false`; üretim yalnız yönetici uç noktasında (`[Authorize(Roles = "Admin")]`) | — |
| Ünlü ses pazarı sesleri | **Engellendi** (26.7) | — |
| Kelime zamanlaması | Hizalama betiği (ücretsiz) | `with-timestamps` yedek olarak |
| Anahtar | **Geçersiz**: canlıda anahtarın kimliği yazılı | Mehmet yeni `sk_` anahtarı |

## 8. Ölçümle kapanacak sorular
Anahtar gelince, 26.6 onayının içinde, toplam ≤1.000 karakter:
1. Aynı cümle bağlamsız → `character-cost`.
2. Aynı cümle bağlam metinli → `character-cost`. Fark bağlamın ücretidir.
3. Aynı cümle `previous_request_ids` ile → `character-cost`.
4. İlk üretimden önce ve sonra hesabın sayacı: plan karakterinin dolar mı kredi mi düştüğünü gösterir (bölüm 2).

## Turlarda elenenler
- **Paragraf paragraf üretim (Paul):** daha doğal ve istek sayısı az. Elendi: uygulama cümle klibine dayanıyor, düzeltme maliyeti artar, bağlam farkı kapatıyor.
- **Flash ile bütün paket (Nate):** yarı fiyat, ~23 $. Elendi değil, beklemede: dinleme denemesinde netlikte eşit çıkarsa geri gelir.
- **Hemen Pro (Sean):** tek adım, sade. Elendi: bağlam ücretliyse Pro yetmiyor. 1 $'lık Starter ölçümü kararı netleştiriyor; kayıp yalnız bir iki gün.
- **v3 (Dieter):** en duygulu ses. Elendi: bağlam yok, cümle cümle üretimde robot sesi geri gelir.

## İtirazlar
- **Nassim:** "Bağlam ücretsiz" senaryosu üçüncü taraf iddiasına dayanıyor. Kabul: öneri iki senaryoyu da taşıyor, plan ölçümden sonra seçilecek.
- **Kent:** App Store beyanı belirsiz. Kabul: ses ayarlarına not eklenecek; Apple'ın resmî metni sürüm hazırlığında okunacak.

## Mehmet'ten beklenen
1. ElevenLabs panelinde yeni API anahtarı (`sk_` ile başlar), Railway'de `ELEVENLABS_API_KEY`.
2. Starter planı (ilk ay 1 $) ödemesi. Ölçümden sonra ekip Pro ya da Scale önerecek; o ödeme de senin onayınla.
