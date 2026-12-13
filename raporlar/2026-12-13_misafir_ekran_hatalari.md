# Mehmet'in telefonundan üç hata (13 Ara 2026, 11:01)

**Kaynak:** Mehmet'in iki ekran görüntüsü. Misafir hesap, sürüm 52, ana sayfa. Kod: Flutter `origin/chore/release-1.0.5-52`, sunucu `origin/master` (salt okuma).

## H1. Yolculuğun 1. durağı "Premium'la şimdi oku" diyor
- **Ekranda:** "Senin yolculuğun · 0/4 · Sıradaki: The Cat Knows the Time · Sıradaki hikâye yarın açılır". Ana düğme "Premium'la şimdi oku".
- **Neden:** The Cat Knows the Time, A2 başlangıç yolculuğunun 1. durağı. Ücretsiz durak da günlük hakkı kullanıyor; hak bitince kart Premium'a yönlendiriyor (`journey_home_card.dart` `buttonLabel`).
- **Çözüm:** Kuyrukta T000000000 (Mehmet'in 01:07 kararı): 1. durak her zaman açık ve günlük haktan düşmüyor. Sunucu işi, sürüm beklemez. Bu ekran düzeltmenin gerekçesini doğruluyor.

## H2. "Bugün ücretsiz" etiketi, hak kullanılmışken de görünüyor
- **Ekranda:** Hak kullanılmış ama vitrindeki kayan kartta (The Village That Whistles) "Bugün ücretsiz" yazıyor. Dokununca metin açılmıyor, Premium'a gidiyor.
- **Neden (kod):** `home_hero_carousel.dart:297` → `dailyUnlockable = BookAccess.isDailyUnlockable(book)`. Bu yalnız "havuz metni ve kilitli mi" diye bakıyor, **bugünün hakkı duruyor mu diye bakmıyor** (`FreeUnlockService` → `canUnlockToday`).
- Ses kuralı 8 (söz tutulur) ihlali: etiket tutulmayan bir söz veriyor.
- **Çözüm (istemci, sürüm 53):**
  - Etiket yalnız `canUnlockToday` doğruysa görünür.
  - Hak kullanıldıysa etiket "Yarın ücretsiz" olur, sağ üstte kilit görünmez.
  - Aynı kontrol rafta ve ön izlemedeki "Bugün aç" düğmesinde de yapılır.

## H3. Yarıda bırakılan metne ertesi gün devam edilemiyor
- **Ekranda:** "First Ramadan in London" yarım kalmış, bugün devam edilemiyor.
- **Neden (kod, yüksek olasılık):** `FreeUnlockService.UnlockedIdsAsync` açılmış metni ancak hâlâ havuzda ya da bir yolculuğun ücretsiz durağındaysa açık sayıyor. Kodun yorumu: "Havuzdan ya da yolculuktan çıkarılan metin açılmış olsa da kapanır."
  - 11 Ara'da First Ramadan in London, Two Cups, Thirty-One Mornings, The Bench ve Don't Go Into the Kitchen başlangıç yolculuklarından çıkarıldı (`raporlar/2026-12-11_baslangic_vitrin_secimi.md`).
  - Bu metinleri açmış ama bitirmemiş herkesin erişimi o gün kapandı.
  - Aynı sınıfın ilk yorumu "Açılan metin kalıcı" diyor; kural kendi içinde çelişiyor.
- **Çözüm (sunucu, sürüm beklemez):**
  - Bir kez açılan metin, sonradan havuzdan ya da yolculuktan çıksa da o okur için **kalıcı** açık kalır.
  - Yalnız metin `IsActive = false` olursa kapanır.
- **Editör ölçsün:** Bu kural yüzünden erişimi kapanan ve metni bitirmemiş müşteri sayısı (metin başına). Mehmet'in misafir hesabında da nedenin bu olduğu doğrulansın.

## H4. "Neden bıraktın?" kartında devam yolu yok
- **Ekranda:** "“First Ramadan in London” yarım kaldı. Neden bıraktın?" ve dört düğme: Zor geldi / Sıkıldım / Vaktim yoktu / Başka. Devam düğmesi yok.
- Okur kartı suçlama gibi okuyor (ses kuralı 4). İlk iş devam etmek olmalı, sebep sormak ikinci.
- **Kod:** `abandon_reason_strip.dart` yalnız sebep alıyor.
- H3 yüzünden okur devam da edemiyor. Erişimi kapalı metne "neden bıraktın" diye sormak iki kat kötü.

**Yeni kart (bağımsız eleştirmenden geçti):**

| Yer | Metin |
|---|---|
| Üst satır | Kaldığın yer · {First Ramadan in London} |
| Alt satır | {2} sayfa okudun, {3} sayfa kaldı. *(1 kaldıysa: "Bitirmene bir sayfa kaldı." · son sayfadaysa: "Son sayfadasın." · kalan ≥8 ise: "Hikâyene kaldığın yerden devam et.")* |
| Ana düğme | Devam et |
| Küçük bağlantı | Ara vermenin bir sebebi var mıydı? |
| Seçenekler (bağlantıya dokununca) | Zor geldi · Pek sarmadı · Vaktim yoktu · Başka bir sebep |
| Cevaptan sonra (kart kalır, Devam et yerinde) | Sağ ol, not aldık. |

- **Elenen:** "Bundan sonraki hikâyeleri buna göre seçeceğiz." Uygulama cevaba göre öneri yapmıyor, söz tutulmaz (ses kuralı 8).
- **Kural:** Kart yalnız okurun o metne erişimi varsa çıkar. "Sıkıldım" yerine "Pek sarmadı": okuru değil metni anlatıyor. Ölçü verisinde `bored` adı aynı kalır.

## Sürüm notu
- 52 Apple ve Google incelemesinde; onaylanınca kendiliğinden yayına girecek.
- H1 ve H3 sunucu işi; 52'yi beklemeden düzeltilebilir ve 50 ile 52'nin ikisinde de işe yarar.
- H2 ve H4 istemci işi; sürüm 53'e girer.
- **Ekip önerisi:** 52'yi incelemeden geri çekmeyelim. Sunucu düzeltmeleri bugün çıkarsa en ağır iki hata (ücretsiz metnin Premium görünmesi, açılan metnin kapanması) 52 yayına girmeden kapanır.
