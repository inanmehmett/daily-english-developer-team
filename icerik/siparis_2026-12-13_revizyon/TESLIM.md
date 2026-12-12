# TESLİM: 37 metin revizyonu (yazar sohbeti)

**Sipariş:** `YAZAR_PROMPTU.md` (13 Aralık 2026). **Durum:** P1 ve P2 teslim edildi (13 Ara). P3 ve P4 başlamadı.

Yazar kendi puanını vermedi; bu turda yazar tarafında kör okuma yapılmadı. Metinleri editörün kör ölçümü ölçer.

| Metin | Paket | Ne yapıldı | Kelime (eski → yeni) | Ses | Açık soru |
|---|---|---|---|---|---|
| A Message to the Wrong Group (B1b) | P1 | Metin aynı. Tam paket. İki ad seçeneği | 268 → 268 | Maupassant, aynı | Ad A (bugünkü) mı, B (Sent to the Family Group / Aile Grubuna Gitti) mi |
| Very Short (Faz1-3) | P1 | Metin aynı. Tam paket, paket biçimine çevrildi | 194 → 194 | Jerome, aynı | yok |
| The Tiger and the Persimmon (Faz1-8) | P1 | "Persimmon" ilk geçtiği yerde görünür: küçük, yuvarlak, turuncu; bebek iki eliyle tutuyor. Açıklama cümlesi yok. Tam paket | 193 → 223 | Jerome, aynı | Kaplan artık meyveyi görüyor; "stronger than a tiger" mantığı yeniden ölçülmeli |
| 1129 Mexico Drank Its Chocolate | P1 | Son bölümde tek tarih (1519); 1847 cümlesi çıktı; son görüntü çekirdek. Tam paket | 223 → 227 | bilgi metni, aynı | Paket yazar v2 metnine kurulu; canlıda ses varsa eski metne ait, bu sürüm için yeni ses gerekir. Slug ve kapak yolunu editör doldurur |
| 1251 The Ferry Simit | P1 | Metin aynı. Tam paket (çeviri yeni) | 240 → 240 | kurgu sahne, aynı | Türkçe ad İngilizce adla aynı şeyi söylemiyor; istenirse "Vapurda Simit". Slug ve kapak yolunu editör doldurur |
| Lights Out (1277) | P1 | Metne dokunulmadı. Ad ve açıklama gözden geçirildi: öneri yok | canlı | canlı | yok |
| Who Ate My Biscuits? (1278) | P1 | Metne dokunulmadı. Açıklama için bir öneri (ilk cümle metinde karşılıksız) | canlı | canlı | Canlıdaki açıklama hangisi; ben göremiyorum |
| The Last Glass of Tea (A1a) | P2 | Açılış: ilk iki cümlede saat ve risk. Final aynen | 144 → 147 | Hemingway, aynı | yok |
| Who Pays the Bill? (A2b) | P2 | Ortaya tek engel: garson yavaş yazıyor, Ben dönmek üzere. Uzunluk aynı | 193 → 194 | Maupassant, aynı | yok |
| Can You Pass the Money? (A2a) | P2 | Sondaki tekrar duruyor; ardına sürpriz: bu kez Tom başkasının parasını uzatıyor ve teşekkür etmiyor | 195 → 195 | Çehov, aynı | yok |
| Dad in the Passenger Seat (B1d) | P2 | Açılış: ilk iki cümlede kim, nerede, risk. Final aynen | 292 → 286 | Çehov, aynı | yok |
| The Plumber Is Coming Tomorrow (B1c) | P2 | Bahaneler birbirine bağlanıp büyüyor (köpek, taşınma, piyano, bel). Yapı ve final aynen | 291 → 294 | Doyle, aynı | yok |
| My Mother's Friend's Son (B1a) | P2 | Metin aynı. Türkçe ad önerisi: Elalemin Oğlu (13) ya da Arkadaşının Oğlu (16) | 294 → 294 | Jerome, aynı | Hangi ad |
| The Cat on My Chair (A1b) | P2 | İlk duraktan çıktı; yeniden yazılmadı | 147 | Jerome, aynı | Köprüde Very Short ile art arda gelmesin (ikisi de "ben" anlatıcılı) |

## Notlar
- **P1 dosyaları tam paket:** metin, Türkçe ad ve açıklama, 5 soruluk quiz, kelime tablosu, kalıp tablosu, çeviri. Çeviride paragraf ve cümle sayısı İngilizceyle birebir (betikle denetlendi). Kalıp tablosu `## CHUNKS` başlığında; `PACKAGE_FORMAT.md` bu bölümü tanımıyor, parser atlar. `TitleTR`, `DescriptionTR` ve `NextHook` META'da ek satırlar; parser bunları da atlar.
- **P2 dosyaları:** değişiklik notu, META, özet ve metin. Çeviri, kelime ve kalıp tablosu, quiz bu metinler kör ölçümde çıtayı geçince yazılacak; geçmeyen metin için paket boşa yazılmasın diye.
- **Kimlikler:** yeni metinlerde slug'lar 11 Aralık teslimindekiyle aynı. 1129 ve 1251'in canlı slug ve kapak yolunu bilmediğim için o iki alana "canlıdaki kayıt korunur" yazdım.
- **Zaman:** A1 metinleri geniş zaman; 1129 geçmiş zaman (tarih anlatımı, ölçülen sürüm böyle). A2 ve B1 geçmiş zaman.
- **Sıradaki:** P3'te 1256, 1128, 1137 (doğruluk için kaynak taraması gerekiyor); sonra P3'ün kalanı ve P4.
