# Ekip incelemesi: editörün 16 Ara çıktıları (17 Ara, gece)

**İncelenen:** `2026-12-16_adim1_pr.md`, `2026-12-16_adim2_53_prlar.md`, `2026-12-16_veri_gozlemler.md`, `2026-12-16_seri_kutlama_teshis.md`, `2026-12-16_aninda_guncelleme_taramasi.md`, `2026-12-16_haftalik_ozet_iki_yon.md` (+2 görsel), `2026-12-16_adim3_gozluk_neden.md`.
**Genel:** İyi iş. Her iddia kaynaklı, hipotezler sınanmış. Baba Yaga'da toplantının tahmini yanlış çıktı, gerçek neden bulundu. Testler yazılmış. Tek eksik: cihaz doğrulaması (birleştirmeden sonra yapılacak).

## PR kararları
| PR | Karar | Not |
|---|---|---|
| Sunucu #72 (seçilen saatte push) | **Onay. Mehmet'in "yap"ı bekleniyor** | Kod okundu: `IsAtChosenHour` yalnız okurun seçtiği pencerede bandı kaldırıyor, saati yine `IsWithinSendWindow` sınırlıyor. Seçimi olmayana gece push yok. Doğru |
| Sunucu #71 (1. durak ücretsiz) | **Rapor ve testlerle onay; satır satır kod okuması "yap"tan önce tamamlanacak** | Davranış değişikliği kabul: ilk gün 3 durak (1. durak + 2 hak). İlk gün bitiren daha çok dönüyor (10 Ara verisi). Ölçü: ilk günün paywall gösterimi ve 1. durağı bitirme, 14 gün |
| Flutter #26 (ilerleme) | Onay, cihaz kapısı açık | Metinler: "Sayfa {page}", "Bölüm {chapter}" Tomris onaylı |
| Flutter #27 → #28 | Onay, cihaz kapısı açık | **Birleştirme sırası: önce #27, sonra #28** (#28, #27'nin dalında) |
| Flutter #29 (Baba Yaga) | Onay, cihaz kapısı açık | — |

## Veriden çıkan kararlar
1. **Uzunluk (K8): A1'de anlamlı, A2'de değil.**
   - A1: kısa metin %88, uzun metin %72 (16 puan; 259 ve 162 başlatan). Eşik (≥10 puan, ≥30 başlatan) geçildi.
   - A2: kısa %80, orta %76 (fark 4 puan). Uzun dilim yetersiz (29 başlatan).
   - Bırakmaların çoğu 1. sayfada.
   - **Karar (Paul, Charles):** Yeni A1 metinleri en çok 200 kelime. A2 ve üstünde uzunluk kuralı yok. Bütün seviyelerde ilk sayfa güçlü açılmalı. Yazar sohbetine giden siparişlere işlenir.
   - Mehmet'in gözlemi A1 için doğru çıktı.
2. **Ses (K7):** Gerçek oturumların %55'inde ses açık; okurların %90'ı sesi kullanıyor.
   - Ekran kapalıyken dinleme önceliği yükseldi.
   - Kent, iş büyüklüğünü Adım 2 kapanınca yazacak. Adım 3 ile 4 arasına aday.
   - Premium'a bağlanmayacak (karar 7').
3. **Ödeme anı (K1b, 18 ödeyen):** 6'sı onboarding teklifinde ödemiş; son iki haftadaki 5 ödemenin hepsi orada. Sonra sınır 3, kitaplık 5, yolculuk 2, seri 0.
   - **Onboarding teklifi en güçlü satış anı.** Adım 4'ün (satış anı) kapsamına onboarding teklif ekranının incelemesi eklendi.
   - Örnek küçük; hipotez.
4. **Kart (K1a):** Yarım metinlerin %62'si yolculuk dışında (123 okur).
   - Mehmet ana sayfa kartını şimdilik istemedi ("ikisi aynı anda olmaz"); karar geçerli. Bu okurların yolu Keşfet rafı (#26).
   - Ölçü: rafa dokunma ve yarım metni 7 günde bitirme. Raf az kullanılırsa konu veriyle Mehmet'e geri gelir.
5. **"Neden bıraktın" (K5):** 15 gösterim, 4 cevap; 3'ü kapatma.
   - Veri bir şey söylemiyor, ses kuralı 4'e aykırı.
   - **Kart olmasa da şerit 53'te kalkar.** Kartla birlikte beklemesine gerek yok.
6. **Denemeler:** 20–22 Ara arasında 5 deneme bitiyor, hepsinde otomatik yenileme açık. Deneme sonu ekranı yetişmez. İndirim yok (Mehmet'in kuralı), yapılacak bir şey yok; yenileme ve iptal sayıları izlenir.

## Adım 3: gözlük 2. durakta
- **Yorum (b) kabul:** herhangi bir yolculukta en az 2 durak bitmiş olmalı.
- **Sürüm kapısı kabul:** yeni kural 54 ve üstüne uygulanır.
- Geriye dönük 42 okur: 54 yayında, kutlamasız; canlıya yazma Mehmet'in "yap"ıyla.
- Asıl kayıp 1. duraktan 2. durağa geçiş (%25). "2. hikâyeden sonra gözlük" satırı bu geçişin ölçüsüyle izlenir.

## Haftalık özet: iki yön, ekibin ilk okuması
Mehmet'e gitmeden önce itiraz turu ve bağımsız göz yapılacak. Ekibin gördüğü düzeltmeler:
1. **Söz tutulmuyor:** Hedef bölümünde "Bu hafta 1 gün okudun" yazıyor, oysa sözü edilen hafta geçen hafta (7–13). Doğrusu "Geçen hafta 1 gün okudun."
2. **Gün harfleri belirsiz:** "P S Ç P C C P" dizisinde üç gün P ile başlıyor. Doğrusu "Pt Sa Ça Pe Cu Ct Pz".
3. **Tahmin satırı:** "Böyle devam edersen 4 haftada…" geçen haftanın hızıyla değil, seçili hedefle hesaplanmalı. Hedef değişince satır da değişir.
4. **Ekip eğilimi: Yön A'nın düzeni, Yön B'nin sıcaklığı.**
   - A'da hikâyeler ilk ekranda; B'de halka başlığı ilk ekranı dolduruyor.
   - Ama B'nin sıcak kartları ve hedef halkası daha motive edici.
   - Öneri: A iskeleti + B'nin hedef halkası ve sıcak tonlu hedef kartı, üçüncü bir görüntü olarak.
   - Mehmet'e üç görüntü gider: A, B, A+B.
