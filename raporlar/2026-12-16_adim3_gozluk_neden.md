# Adım 3 · gözlük 2. durakta (karar 4'): "neden" kapısı

16 Ara. Salt okuma: kod ve canlı veritabanı. Kod yazılmadı. Adım 1 ve 2'nin kapıları kapanınca kodlanacak.

## Kod: aşama nerede hesaplanıyor

- **Sunucu:** `Services/Avatar/ReaderAvatar.cs`.
  - `OnTextCompletedAsync` her metin bitişinde çağrılıyor (`ReadingTextsController.cs` `RecordJourneyProgressAsync`).
  - `RaiseStageAsync`, yolculuk okunurken biten yolculuk kapatılınca çağrılıyor (`JourneyService.cs:404, 422`).
  - Kural şu an tek satır: `aşama = min(bitirilen farklı yolculuk sayısı, 3)`. Aşama yalnız büyür (koşullu UPDATE).
- **Uygulama:**
  - Bitiş cevabındaki `avatarStage`, `avatarStageRaised` ve `journeyId` alanlarını `AvatarStore.applyServerStage` okuyor.
  - Yükselme olunca `earnFrom` doluyor ve `avatar_item_earned` yazılıyor.

## Bulgu: kazanma anı yalnız yolculuk sonunda çiziliyor

- `AvatarEarnMoment`, yolculuk bitiş panelinde yalnız şu iki yerde var:
  - `upcoming == null` iken (`journey_finish_panel.dart:134`);
  - başlangıç yolculuğu bitti kartında (`:308`).
- 2. durak bitince panelde sıradaki durak var, yani `upcoming != null`. Bu durumda kazanma anı monte edilmez.
- **Sonuç:** Kural yalnız sunucuda değişirse gözlük 2. durakta sessizce gelir.
  - Profil ve ana sayfadaki avatar gözlüklü olur ama "kazandın" anı oynamaz.
  - `earnFrom` bekler ve yolculuk sonundaki panelde, yanlış eşyayla (atkı anında gözlükten) oynayabilir.
- **Gerekenler:**
  - Uygulamada 2. durak panelinde de kazanma anı. 54'te bu kutu (karar 10'); kutu onaylanmazsa en az bugünkü 600 ms'lik geçiş.
  - Kilitli eşya metni ("İlk yolculukta 2. hikâyeden sonra").
  - Yolculuk sayfasındaki "Yolun sonunda gözlük" satırı.

## Risk: sunucu sürüm beklemez

- Sunucu birleşince canlıya çıkar. Eski uygulamalar (52, 53) 2. durakta `avatarStageRaised=true` alır, yukarıdaki sessiz geçiş olur.
- **Öneri:** Yeni eşik sürüm kapısıyla açılsın.
  - İstemci sürümü 54 ve üstüyse gözlük 2. durakta verilir.
  - Altında eski kural (yolculuk sonu) geçerli.
- Geriye dönük atama 54 yayına girince, kutlamasız yapılır. Canlıya yazma olduğu için Mehmet'in "yap"ı gerekir.

## Kuralın kesin tanımı (ekip onayı gerekli)

Karar 4' "ilk yolculuğun 2. durağı" diyor. İki yorum var:

| Yorum | Tanım | Bugün sağlayan |
|---|---|---|
| a | Okurun **ilk atanan** yolculuğunda **2. sıradaki** durak bitmiş | 30 okur |
| b | Herhangi bir yolculukta **en az 2 durak** bitmiş | 48 okur |

- Fark şuradan geliyor: bazı okurlar durakları sırasız ya da yolculuk dışından (Keşfet) bitiriyor.
- Kilitli eşya metni ("İlk yolculukta 2. hikâyeden sonra") (a)'ya uyuyor.
- (b) daha basit ve seviye değişiminde yolculuk yeniden atansa da bozulmuyor. **Öneri: (b).**
- Formül: `aşama = bitirilen yolculuk ≥ 1 ise min(bitirilen + 1, 3); değilse (2 durak koşulu ? 1 : 0)`.
- Sonuç: gözlük 1, atkı 2, çay 3. Görseller birikimli, yeni görsel gerekmiyor.

## Veri (canlı, test hesapları hariç)

| Ölçü | Değer |
|---|---|
| Aşama dağılımı bugün | 0: 1.080 · 1: 9 |
| İlk yolculuğu olan okur | 473 (hepsi başlangıç yolculuğu, 4 durak) |
| Geriye dönük gözlük alacak (yorum b, şu an aşama 0) | **42** |
| Son 30 günde 2. durağı bitiren (yeni kuralla aylık kazanan) | **30** |
| Son 30 günde ilk yolculuğu bitiren (bugünkü kuralla aylık kazanan) | 6 |
| 1. durak → 2. durak, 3 gün içinde | 15/59 (%25) |
| 2. durak → 3. durak, 3 gün içinde (**karar 4' ölçüsünün tabanı**) | 8/16 (%50) |

**Okuma:**
- Yeni kural ayda kazanan sayısını yaklaşık 5 katına çıkarır (6 → 30).
- Taban örneği küçük (16). Ölçü için en az 4 hafta gerekecek.
- Asıl kayıp 1. duraktan 2. durağa geçişte (%25). Gözlük bu adımı doğrudan etkilemez. Ancak yolculuk sayfası "2. hikâyeden sonra gözlük" yazarsa, bu satır 1→2 geçişine bir sebep verebilir. 1→2 geçişi de ikinci ölçü olarak izlensin.

## Testler (kodlanınca)

- 2 durak bitince aşama 1 olur ve `avatarStageRaised` döner. 1 durakta aşama 0 kalır.
- Yolculuk bitince aşama 2, ikinci yolculuk bitince 3 olur. Aşama hiç düşmez.
- Eski sürüm istemcide 2. durak aşamayı yükseltmez (sürüm kapısı).
- Uygulama: 2. durak panelinde kazanma anı bir kez oynar. Yolculuk sonunda yeniden oynamaz.

*Sorgular: oturum scratchpad'i `k4_*.sql`, `de-prod-psql-ro`.*
