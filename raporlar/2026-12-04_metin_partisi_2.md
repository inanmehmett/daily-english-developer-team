# Metin partisi 2: 49 başlangıç metni, içerik kalite kontrolü (4 Aralık 2026)

**Kimden:** editör (kuyruk 40) · **İstek:** Mehmet, 3 Ara: "şimdi kalite kontrol işlerini hallet" · **Durum:** düzeltmeler yerelde hazır, canlıya yazılmadı; Mehmet'in onayını bekliyor.
**Yöntem (parti 1 ile aynı):**
1. betik (cümle uzunluğu, kısa cümle, bağlaç, edilgen, perfect);
2. kör okur (seviyesindeki Türk yetişkin);
3. uzman düzeltme (okunabilirlik kuralları 1–7, olgu kontrolü);
4. düzeltmelere bağımsız göz.
Her okuma ayrı bir `claude -p` (sonnet) çağrısı. Hat: `~/DailyEnglish-kapak/kalite/parti2/`.
**Dosyalar:** `veri_2026-12-04_parti2/` → `son/` (düzeltilmiş metinler), `degisiklikler.tsv` (önce → sonra, karar), `kor/`, `uzman/`, `bagimsiz/`.

## Sonuç
- **49 metnin 49'u rafında kalır;** uzman hiçbirine yeniden yazım ya da seviye değişikliği önermedi. Bir metin ekibe soruluyor (aşağıda).
- **304 düzeltme önerisi:** 282'si uygulandı (bağımsız göz 226'sını olduğu gibi kabul etti, 58'ini kendi önerisiyle değiştirdi), 18'i reddedildi, 5'i elle bekletildi (ekibe).
- **Düzeltilmiş metinler seviye sınırında kalıyor:** A1'de 15, A2'de 20 kelimeyi aşan cümle yok. Toplam kelime 16.190 → 16.635 (%2,7 artış; çoğu eklenen bağlaç ve açıklama).
- **Kör okurun anlama puanı:** 4 alan 16, 3 alan 31, 2 alan 2. İlk üç cümle testinden 18 metin geçemedi; düzeltmelerin çoğu açılışta.
- **Olgu:** 43 metinde en az bir "doğrulanmalı" notu var. Çoğu kesin sayı ya da tarih; uzman kaynak gösteremediği için işaretledi, yanlış demiyor. Yayından önce kaynaklı bir olgu turu gerekiyor (aşağıda).

## Birleştirmede yakalanan hata
- Bağımsız gözün iki önerisinde İngilizce cümle yerine Türkçe açıklama vardı ("…cümlesi değişmeden kalır…", "(Tekrarı kaldırır…)"). İlk birleştirme bunları metne yapıştırdı.
- Uygulanan bütün düzeltmeler Türkçe harf, açıklama kalıbı ve tek tırnak için tarandı. Sorunlu 5 öneri elle çözüldü: biri doğru yere uygulandı, dördü ekibe bırakıldı.
- Ders: birleştirmede "sonra" hücresinde Türkçe harf varsa satır otomatik uygulanmaz.

## Ekibe sorulanlar
| Metin | Konu |
|---|---|
| the-animal-that-never-grows-up #9 | Öneri otomatik uygulanamadı: The wild ones in the canals are dark, almost black, and very hard to find.… (uzman dosyasında ayrıntı) |
| the-butterflies-come-back #1 | Öneri otomatik uygulanamadı: The trees look strange.… (uzman dosyasında ayrıntı) |
| the-cat-that-came-back #1 | Öneri otomatik uygulanamadı: It lives only in Spain and Portugal.… (uzman dosyasında ayrıntı) |
| the-cat-that-came-back #2 | Öneri otomatik uygulanamadı: It was the rarest wild cat in the world.… (uzman dosyasında ayrıntı) |
| the-station-master-cat #9 | Öneri otomatik uygulanamadı: It has two round windows for eyes.… (uzman dosyasında ayrıntı) |
| quiet-trouble-the-thursday-bus (Perşembe Otobüsü) | Kör okur puanı 2. Pilot (27 Kas) B1'e taşımayı önermişti; uzman küçük düzeltmeyle A2'de bırakıyor. Karar Charles ve Paul'da. |
| coffee-was-read-not-drunk (Fincanın Dibindeki Sır) | Kör okur puanı 2; düzeltmeler uygulandı, yeniden kör okuma önerilir. |

## Olgu turu (yayından önce)
Uzmanın "doğrulanmalı" dediği iddialar metin metin `uzman/<slug>.md` 4. bölümde. Öne çıkanlar:
- **Kelebeklerin Uzun Yolu:** "bir kral kelebeği yazın birkaç hafta yaşar"; göç eden kuşak 6–9 ay yaşıyor. Metin ayrım yapmıyor, yanlış anlaşılabilir.
- **Bir Gül, Bir Kitap:** tek günde ~7 milyon gül ve 1,5 milyon kitap. Rakam Katalonya geneli için anılıyor olabilir, metin Barselona diyor.
- **Duvarda Asılı Ekmek:** "Türkiye neredeyse en çok ekmek yiyen ülke" sıralama iddiası.
- **Hygge:** kişi başı yılda ~6 kg mum, "Avrupa'da en çok".
- **Vitrindeki Sahte Yemekler:** "gerçeğinden on kat pahalı".
- Ötekiler çoğunlukla yıl ve sayı (1554, 1826, 2006, 2016, "yarım metre"…).
**Öneri:** web kaynaklı bir olgu turu; iddia başına kaynak bağlantısı, düzeltme gerekiyorsa en kısa hâli. Bu turu editör yapar; Mehmet onaylarsa canlıya yazımdan önce.

## Metin metin

| Metin | Seviye | Kör puan | İlk 3 | Öneri | Uygulanan | Ret |
|---|---|---|---|---|---|---|
| Bardağın Kapağı | A1 | 4 | Evet | 5 | 5 | 0 |
| Duvarda Asılı Ekmek | A1 | 3 | Hayır | 7 | 7 | 0 |
| Dört Yıl Uyuyan Salyangoz | A1 | 4 | Evet | 4 | 4 | 0 |
| Dünyanın En Gürültülü Böceği | A1 | 3 | Evet | 3 | 3 | 0 |
| Geceleri Uyuyan Ağaçlar | A1 | 3 | Hayır | 7 | 6 | 1 |
| Göçü Bırakan Leylekler | A1 | 4 | Hayır | 4 | 4 | 0 |
| Hindistan'ın Dakik Yemekleri | A1 | 4 | Evet | 4 | 4 | 0 |
| Kelebeklerin Uzun Yolu | A1 | 3 | Hayır | 2 | 1 | 0 |
| Martıların Simidi | A1 | 4 | Evet | 3 | 3 | 0 |
| Rüyadan Gelen Hayvanlar | A1 | 4 | Evet | 6 | 6 | 0 |
| Tek Ağaçlık Orman | A1 | 3 | Evet | 2 | 2 | 0 |
| Üç Kalpli Hayvan | A1 | 4 | Evet | 5 | 5 | 0 |
| Altıncı Anahtar | A2 | 4 | Evet | 15 | 15 | 0 |
| Amsterdam'ın Eğik Evleri | A2 | 3 | Evet | 4 | 4 | 0 |
| Aynı Su, İki Farklı His | A2 | 3 | Hayır | 8 | 8 | 0 |
| Ağaçtan Yaşayan Köprüler | A2 | 3 | Evet | 5 | 5 | 0 |
| Bir Gül, Bir Kitap | A2 | 3 | Evet | 6 | 6 | 0 |
| Domates Savaşı | A2 | 3 | ? | 9 | 9 | 0 |
| Duvarın Arkasındaki Şehir | A2 | 3 | Evet | 2 | 2 | 0 |
| Fincanın Dibindeki Sır | A2 | 2 | Hayır | 8 | 8 | 0 |
| Gemiyle Gelen Hediyeler | A2 | 4 | Evet | 7 | 7 | 0 |
| Hiç Büyümeyen Hayvan | A2 | 3 | Evet | 9 | 8 | 0 |
| Hygge: Bir Odanın Duygusu | A2 | 3 | Hayır | 12 | 8 | 4 |
| Kargalar Yüzleri Unutmaz | A2 | 3 | Evet | 7 | 6 | 1 |
| Kayanın Altındaki Kasaba | A2 | 4 | Evet | 3 | 3 | 0 |
| Köprüdeki Boşluk | A2 | 3 | Evet | 7 | 7 | 0 |
| Otomatlar Ülkesi | A2 | 3 | Hayır | 7 | 6 | 1 |
| Pembeye Boyanan Şehir | A2 | 4 | Evet | 7 | 6 | 1 |
| Perşembe Otobüsü | A2 | 2 | ? | 8 | 8 | 0 |
| Peynirin Peşinden Koşmak | A2 | 3 | ? | 5 | 4 | 1 |
| Renklerin Bayramı | A2 | 3 | Hayır | 10 | 9 | 1 |
| Roma'nın Gizli Su Yolları | A2 | 3 | Hayır | 10 | 10 | 0 |
| Satrançtaki Kayıp Fil | A2 | 4 | Evet | 3 | 2 | 1 |
| Sisteki Çit | A2 | 3 | Evet | 4 | 4 | 0 |
| Sisten Su Toplamak | A2 | 4 | Evet | 5 | 5 | 0 |
| Sıfırın Hikâyesi | A2 | 3 | Hayır | 7 | 7 | 0 |
| Treni Kurtaran Kedi | A2 | 4 | Hayır | 10 | 9 | 1 |
| Turuncuya Bürünen Ülke | A2 | 3 | Evet | 7 | 7 | 0 |
| Vitrindeki Sahte Yemekler | A2 | 4 | Hayır | 8 | 7 | 1 |
| Yaprakların Arasındaki Işık | A2 | 3 | Hayır | 5 | 3 | 2 |
| Yemekten Sonraki Sohbet | A2 | 3 | Evet | 6 | 4 | 2 |
| Yer Altındaki Sokaklar | A2 | 3 | Hayır | 7 | 7 | 0 |
| Yok Olmaktan Dönen Vaşak | A2 | 3 | Hayır | 9 | 7 | 0 |
| Zürafanın Mavi Dili | A2 | 3 | ? | 7 | 7 | 0 |
| Ölümsüz Denizanası | A2 | 4 | Evet | 5 | 5 | 0 |
| İki Adlı Kedi | A2 | 3 | Hayır | 2 | 2 | 0 |
| İki Kıta Arasında Vapur | A2 | 3 | Hayır | 4 | 4 | 0 |
| İnsandan Çok Bisiklet | A2 | 3 | Evet | 7 | 6 | 1 |
| İstanbul'dan Giden Lale | A2 | 3 | Evet | 7 | 7 | 0 |

## Canlıya yazma (onaydan sonra)
- 49 metnin `OriginalText`'i `son/` hâliyle güncellenir; yedek ve geri alma ile. Metinler kapalı olduğu için okur değişikliği metin açılınca görür.
- **Etkisi:** değişen cümlelerin tur06 balonları anahtar değiştiği için düşer; değişen cümleler için balon turu yeniden koşulur. Quiz soruları değişen cümlelere göre kontrol edilir. Ses henüz üretilmedi, ek iş yok.

## Olgu kontrolü (4 Ara)

Uzmanın şüpheli bulduğu 132 iddia tek tek kaynakla kontrol edildi. Kaynaklar `veri_2026-12-04_parti2/olgu.tsv` dosyasında.

| Sonuç | Adet | Ne yapıldı |
|---|---|---|
| Doğru | 79 | Dokunulmadı |
| Yaklaşık | 43 | Cümle kaynağa göre düzeltildi |
| Yanlış | 6 | Cümle düzeltildi |
| Kaynak yok | 4 | İddia yumuşatıldı ya da cümle çıkarıldı |

Yanlış çıkan 6 iddia:
- Kahve Avrupa'ya Viyana'dan değil, Venedik'ten girdi.
- Salyangozun resmi o öldükten sonra değil, canlıyken çizildi.
- Mumbai'de günde 100 binden fazla değil, on binlerce yemek kabı taşınıyor.
- Ağacın dalları gün doğumunda değil, birkaç saat sonra kalkıyor.
- İstasyon kedisi Nitama 2025'te öldü; görevi Yontama'da.
- Japonya'da toplamda değil, kişi başına en çok otomat var.

Metindeki "a man who sold books" ifadesi, yeni "publisher" bilgisiyle çeliştiği için "made books" olarak değiştirildi. Tüm değişiklikler `olgu_uygulanan.tsv` dosyasında (56 satır).

**Quizler.** Prod'daki quizler yeni metinle karşılaştırıldı.
- 72 açıklama, artık metinde olmayan cümleleri alıntılıyordu; yeni cümlelerle güncellendi.
- 6 soru metni ve 9 cevap değişti: peynir yarışının ilk kaydı, gülün yanına kitabı ekleyen yayıncı, salyangozun resmi, ağacın ölçüldüğü yıl, nehir tüneli, kaya vadisi, lale hikâyesi, hug.

**Prod betiği.** `MigrationScripts/EylulParti2Metin_2026_12_04.sql` ve `_REVERT` hazır.
- Yerel veritabanında ROLLBACK ile çalıştırıldı, hatasız.
- Önce yedek tablo alır.
- Yalnızca kapalı metinlere yazar: 49 metnin hepsi kapalı; ses kaydı yok, cümle verisi yok.
- Mehmet'in onayını bekliyor.

**Sonraki adım.** Değişen cümlelerin bağlam çevirileri (gloss) yok. Metinler açılmadan önce tur07 gloss partisi çalıştırılmalı.
