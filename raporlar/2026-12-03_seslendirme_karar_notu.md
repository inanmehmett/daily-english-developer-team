# Karar notu: seslendirmeyi ElevenLabs'e taşıyalım mı?

**Kimden:** editör · **Tarih:** 3 Aralık 2026 · **Kime:** ekip ve Mehmet
**Ayrıntılı kaynak:** `raporlar/2026-12-01_elevenlabs_plan.md` (fiyatlar bölüm 1–4, bağlam ölçümü bölüm 6, ilk kör testler bölüm 7).

## Soru
Bugünkü Google seslerini (Chirp 3 HD) ElevenLabs'le değiştirmek, harcanacak paraya ve geliştirme zamanına değer mi? Değerse kuyruktaki öbür işlerin neresine girer?

## Neden önemli
- **Ses çoğu okuyucunun kullandığı bir özellik:** son 7 günde metin açan 102 kişinin 69'u (%68) en az bir cümle dinledi (`sentence_listened`). Sayı test hesaplarını da içeriyor, bu yüzden yaklaşık.
- Ses kalitesi bu yüzden okuyucuların çoğuna dokunuyor. Ama kaliteli sesin elde tutmaya etkisi ölçülmedi; bu bir hipotez.

## Şimdiye kadar bilinen
**Kör dinleme (2 Aralık, tek dinleyici: Mehmet; Eiffel metni):**

| Test | Sonuç |
|---|---|
| Cümle: Google – George (İngiliz aksanı) | Google 4, George 2 |
| Cümle: Google – Eric – Brian (hepsi Amerikan) | Eric 5, Google 3, Brian 0 |
| Paragraf (6 cümle): Google – Eric v2 – Eric v3 | **Eric v3** |

**Ne demek:**
- Ses seçimi motordan önemli.
- Bugünkü gibi cümle cümle üretimde ElevenLabs'in farkı küçük.
- Fark, paragraf tek parça üretilince ortaya çıkıyor: akış ve tonlama.
- **Tek kişi, tek paragraf: hipotez.**

**Teknik olarak mümkün (denendi, kod yazılmadı):**
- Paragraf tek istekte üretilip sessizliklerden cümlelere bölünebiliyor. Uygulama değişmez, cümle işaretleme aynen çalışır.
- Kelime işaretleme v3'ün kendi zamanlarıyla olmuyor:
  - kelimelerin yalnız %41'i 0,1 sn içinde;
  - duraklamadan sonra vurgu ~0,85 sn erken yanıyor.
- Çözüm: kelime zamanlarını canlıda zaten çalışan hizalama betiğimiz üretir (ortalama hata 31 ms). Betik çalışana kadar yeni seste yalnız cümle işaretleme görünür.

## Seçenekler ve maliyet
ElevenLabs fiyatı: v3 ve v2'de 1.000 karakterde 0,08 $. Google'ın bugünkü fiyatını bu notta doğrulamadım; bunun yarısından az olduğunu düşünüyorum.

| Seçenek | Ne seslendirilir | Para | Geliştirme |
|---|---|---|---|
| 0. Değiştirme | – | 0 | 0 |
| A. Yalnız Eylül paketi | ~493 bin karakter | ~45 $ (Creator + kullandıkça öde) | 1–2 gün sunucu + hizalama çalıştırma |
| B. Bütün katalog | ~2,28 milyon karakter | ~299 $ (bir ay Scale) | A ile aynı, hizalama daha uzun sürer |
| Sonraki aylar (A ya da B) | ayda ~50 bin karakter | ayda 6 $ (Starter) | – |

**Ücretsiz katmanın sınırı:** ücretsiz katmanda üretilen sesler ticari lisanslı değil; uygulamaya hiçbiri girmeyecek. Gerçek üretim ancak ücretli plan alındıktan sonra yapılır.

## Önerim
1. **Önce ikinci kör test.** 2–3 gerçek kişi, iki yeni metin (Sahra ve Treasure Island), test sayfası hazır. En az ikisi v3'ü seçerse A'ya geçilsin.
2. **A ile başla, B'yi ölç.**
   - Eylül paketi yeni sesle çıksın.
   - Bu metinlerde dinleme oranı ve okumayı bitirme oranı eski sesli metinlerle karşılaştırılsın (`sentence_listened`, `reading_completed`).
   - Fark görülürse B'ye geçilsin.
3. **Ses tek olsun.** Eric v3 (Amerikan aksanı). Kadın sesi gerekirse ayrıca seçilir.

## Ekipten beklenen
- Bu iş, kuyruğun neresine girmeli? (Satın alma ve tutma işleriyle tartılmalı.)
- A için başarı ölçütü: hangi oran, kaç gün sonra, ne kadar fark?

## Mehmet'ten beklenen
- Test sayfasını 2–3 kişiye dinletmek. Bağlantı sohbette verildi; sayfa paylaşılana kadar yalnız Mehmet açabilir.
- Plan satın alma kararı (para).
- Sunucu işinin başlaması için onay.

## Ölçüm notu
- İkinci kör testin sonuçları bu dosyaya eklenecek.
- Seçenekler, dinleyicilere görünmeyen bir anahtarla eşleniyor; anahtar editörde.

## İkinci kör test sonuçları
| Dinleyen | Sahra (P1) | Treasure Island (P2) |
|---|---|---|
| Mehmet (3 Ara) | **Eric v3** | **Google** |

- Mehmet'in üç paragraftaki toplamı: v3 2, Google 1. Diyaloglu Treasure Island paragrafında Google seçildi.
- Sayfanın kaydı çalışıyor: cevap sayfa veritabanına düştü.
