# A1 editoryal denetim 1. tur (829, 830, 831): ekip cevabı ve cümle çevirisi bulgusu (24 Ara 2026)

## 1. Asıl bulgu: okurun gördüğü cümle çevirileri
- ChatGPT, metnin tam Türkçe çevirisini (`Translation`) inceledi. Bu alan uygulamada gösterilmiyor. Okur `SentenceTranslations` tablosundaki makine çevirisini görüyor.
- Yayındaki 38 A1 metninin kayıtlı 644 cümle çevirisi okundu (24 Ara 08:40 paketi). **101 cümle için düzeltme öneriliyor:** çoğu yanlış anlam, bir kısmı anlatıcı hatası ("annem", "babam"). Okuma tek kişinindir; ikinci göz gerekir.
- Örnekler: 1083'te tilkinin "it runs" cümlesi "Çalışıyor", tilki bir yerde "Timsah"; 830 "At seven" = "Yedi yaşındayken"; 910 otobüs = "tren"; 1278 "Nora does not." = "Nora öyle düşünmüyor".
- **Bilinen sorun, kapanmamış:** 15 Kas raporu P6 aynı hatayı ("Çalışıyor, ama gecikmeli") bulmuştu.
- **Neden:** çeviri cümleyi tek başına alıyor, bağlam yok. 1.717 cümlenin 1.073'ü henüz kayıtlı değil; ilk dokunan okur aynı kalitede makine çevirisi görecek.
- **Fırsat:** 829–838 gibi metinlerde iyi bir tam çeviri zaten duruyor ama kullanılmıyor. Cümlelere bölünüp kayıt olarak yüklenebilir.
- Öneriler: `raporlar/2026-12-24_a1_cumle_cevirisi_oneri.csv` (metin, cümle no, öneri). Ses ve İngilizce metin değişmez, ElevenLabs gerekmez.

## 2. ChatGPT'nin önerileri
| Metin | Öneri | Karar |
|---|---|---|
| 831 | "one bread" → "a loaf of bread" | **Kabul: kesin hata.** İki yerde geçiyor: "one bottle of milk and one bread" |
| 830 | "I can make it quiet!" → "I can turn it down!" | Kabul (kalite) |
| 830 | "About the postman years." → "About his years as a postman." | Kabul (kalite) |
| 831 | "The rain was small and soft now." | Kabul, daha basit hâliyle: "The rain was light now." |
| 831 | Sabah konan ürün akşam altıya kadar tezgâhta | Haklı: mantık boşluğu. Çözüm metin değişikliği ister, seriyle birlikte bakılır |
| 831 | Pazartesiye dönüş belirtilsin | Önce dizi takvimi: 830'da ertesi sabah "ekmek listesi" var, 831'de pazartesi akşamı ekmek alınmış oluyor. Gün eklemek çelişkiyi görünür yapabilir |
| 829 | "Her steps were loud" → "footsteps" | Ret: doğru ve A1'e uygun |
| 831 | "Maya paid." → "Maya paid for her food." | Ret: doğru İngilizce |
| 830 | "That flat was empty…" → "Nobody lived…" | Ret: aynı zaman sorunu sürüyor |
| 830 | Başlık "The Wrong Key" | Ret: bu ad başka metinde kullanılacaktı, 830 bilerek değiştirildi (kuyruk, ad çakışması notu) |
| 829-831 | `Translation` alanındaki Türkçe düzeltmeler | Düşük öncelik: okur görmüyor |
| 831 | Açıklama fazla ele veriyor | Kabul (kalite); metin ekip turundan geçer |
Bu üç metnin sesi Google; değişen cümle ElevenLabs kotası harcamaz.

## 3. Sıra
829: 8 başlatan, 830: 4, 831: 1; dizinin 4–10. bölümleri 0–1 okur. Sıradaki denetim New in Town 4–7 yerine okuru olan A1 metinleri olmalı: 916 (213), 1083 (123), 124 (121), 116 (39), 1085 (26), 118 (22). Kaynak: 24 Ara paketi, 19 Ara JSON'u değil.
