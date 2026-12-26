# Ortak karar kaydı (Mehmet, ChatGPT, ekip)

Kapanmış konular burada durur; yeni veri, teknik engel ya da daha büyük bir ticari fırsat olmadan yeniden açılmaz.
**Yetki:** bu kayıt kod, birleştirme, canlıya alma, mağaza ya da ses üretimi onayı değildir. Her biri Mehmet'in ayrı sözüyle.

## 26 Aralık 2026
**Amaç:** sürdürülebilir gelir ve büyüme. Daha kapsamlı bir özellik belirgin biçimde daha çok kazandıracaksa sadelik uğruna elenmez.

**Ölçü:** yeni işte önce "geri gelmeye ve gelire katkısı ne?" sorulur; özellik sayısı değil.

### İş sırası (26 Aralık 18:35)
| Sıra | İş | Karar | Durum |
|---|---|---|---|
| 1 | 1.0.7 ve onaylı işler | Sürüyor. #58 1.0.8'e | 1.0.7 Mehmet'in telefonunda; mağaza onayı bekliyor |
| 2 | 45 numaralı araştırma | Salt okuma, ekleriyle | Editörde |
| 3 | Deneme hakkının doğru gösterilmesi | Yanlış vaat varsa öncelikle düzelir | Kodda doğrulandı (aşağıda); kodlama onayı bekliyor |
| 4 | Premium satış ekranı | Avantajlar daha iyi anlatılır; hakkı olana deneme açıkça, olmayana doğru teklif | 45'ten sonra taslak |
| 5 | Serbest sıra ve 3/4 geçiş | Kabul | Kapsam aşağıda; 1.0.8 kodlama onayı bekliyor |
| 6 | Denemeden ödemeye dönüşüm | 45'e göre tasarlanır | Araştırma |
| 7 | Kişisel yolculuk, 7 günlük Premium planı | Stratejik hedef, geliştirme yok | Bekliyor |

### Kapanan konular
- **İPTAL: ücretsiz alternatif hikâye önerisi.** Premium ekranında, kilitli hikâye sayfasında ya da teklif kapatıldıktan sonra ücretsiz hikâye önerilmez. (Bugünkü haklar durur: günlük havuz hikâyesinin "Bugün ücretsiz aç" düğmesi öneri değil, mevcut haktır.)
- Ücretsiz erişim hakları değişmez.
- Hikâyeler: A1 korunur, A2 ve B1 adayları saklanır; kapsamlı yeniden değerlendirme, yeni hikâye ve ses yok. Gerçek anlam, çeviri ve tutarlılık hataları düzelir.
- Bildirimler: 24 Aralık düzeni ölçülür, dokunulmaz.
- Kilitli sayfadaki değişiklik kişisel yolculuğun tek karar ölçütü değildir.
- Kişisel planda (ileride): kilitli kitap silinmez, ücretsizler öne geçer, yolculuğu süresiz durduramaz. Sıra: seviye, sonra süre; okurun ilk istediği öne alınabilir.

## Onay bekleyen işlerin kapsamı

### Deneme hakkının doğru gösterilmesi
- **Bulgu [koddan, 26 Aralık]:** iPhone'da yıllık planda herkese "7 gün ücretsiz" yazıyor (`PremiumOffers.displayedTrialDays`, `iosFreeTrialEnabled = true`). Okurun denemesini daha önce kullanıp kullanmadığına bakan bir kontrol yok. Sunucudan gelen `trialState` var ama fiyat ve deneme yazısında kullanılmıyor.
- **Kim etkilenir:** denemesi bitip ödememiş 20 kişinin 15'i iPhone'da; ayrıca başka hesapla deneme kullanmış herkes. Ücret Apple'ın kendi onay penceresinde yazar, ama bizim ekranımızdaki söz yanlış olur.
- **Android:** süre Play'den okunuyor; Play yalnız okurun hakkı olan teklifi vermeli. Editör gerçek hesapla doğrular.
- **Yapılacak:** iOS'ta Apple'ın kendi sorusu (StoreKit 2, `isEligibleForIntroOffer`); cevap gelene kadar ve cevap "hayır"sa deneme yazılmaz. Yedek kural: `trialState = ended` ise deneme yazılmaz. Etkilenen yerler: ödeme ekranı başlığı, düğmesi ve alt satırı, yolculuk bitişi teklifi, deneme teklifi penceresi, satın alma başarı ekranı.
- **Maliyet (tahmin):** küçük; yalnız uygulama. **Öneri:** 1.0.7 henüz gönderilmediği için ona girsin.
- **[Editör, 26 Ara, koddan]:** küçük-orta, yalnız uygulama, ~1,5 iş günü. StoreKit'in `isIntroductoryOfferEligible` işlevi kullanılan eklentide var. Sunucunun `trialState` alanı yalnız son aboneliğe bakar ve yalnız "ödemeden bitti"yi söyler; yedek olarak yeter. StoreKit cevabı yalnız gerçek cihazda ya da StoreKit test dosyasıyla denenir. Ayrıntı `raporlar/2026-12-26_kilitli_hikaye_45.md`.

### Kilitli hikâye sayfası ve Premium ekranı
- Hakkı olana "7 gün ücretsiz oku", olmayana Premium teklifi. Ücretsiz hikâye önerisi YOK. Önce üstteki iş biter.
- Deneme yalnız yıllık planda. Maliyet (tahmin): küçük.
- **[Editör, 26 Ara]:** küçük, ~1–1,5 iş günü, üstteki işten sonra. Şart: "Premium'la oku" olayı 1.0.5'ten beri hiç gelmiyor; havuz sayfası ayrı adla yazılmalı (45(g): 151'in 60'ı havuz sayfası). Bunlar olmadan sınama okunamaz.

### İlk 4 hikâyede serbest sıra ve 3/4 geçiş
- **Sunucu:** yalnız başlangıç yolculuğunda, ücretsiz durakta "sırası gelmedi" yanıtı kalkar. Üç hikâye bitince okur isterse sonraki yolculuğa geçer; yarım kalan yolculuk, ilerlemesi ve kazanılmamış kutusu durur, dördüncü sonradan bitince ödül verilir. Diziler değişmez.
- **Uygulama:** ortadaki kutu "2 hikâye bitti mi"ye bakar; bitiş ekranı sıradaki hikâyenin kendi cümlesini (`hookTr`) gösterir; avatar geriye yürümez; üç hikâye bitince kartta küçük "Sıradaki yolculuğa geç".
- **Maliyet (tahmin, editör doğrular):** orta. Geçiş kısmı sunucuda atama kuralını değiştirir, asıl iş orada.
- **[Editör, 26 Ara, koddan]:** orta, ~3–4 iş günü (sunucu 2–2,5, uygulama 1–1,5). Doğru: asıl iş geçiş. Bugün okurun tek açık yolculuk ataması var; "yarım kalan durur" iki açık atama ya da kapanmış-bitmemiş atama ister. Gizli parça: 2–4. duraklar havuz metni, sırası gelmemiş durak bugün kitap sayfasından açılınca günlük hakkı harcıyor; yolculuk yoluna bağlanmalı.

## Örneklem gerçeği (%80 güç, %5 hata, iki grup)
| Değişim | Grup başına kişi |
|---|---|
| Deneme → ödeme %39 → %49 | ~390 deneme (ayda 21 ile iki grup ~3 yıl) |
| Deneme → ödeme %39 → %59 | ~100 deneme |
| Kilitli sayfada basan %12 → %20 | ~320 |
| Kilitli sayfada basan %12 → %25 | ~140 |
Bu yüzden 10 puanlık ödeme artışı bugünkü hacimle kanıtlanamaz. Karar, erken göstergeler ve uzun pencereyle verilir; büyük etki aranır.
