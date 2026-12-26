# Ortak karar kaydı (Mehmet, ChatGPT, ekip)

Kapanmış konular burada durur; yeni veri, teknik engel ya da daha büyük bir ticari fırsat olmadan yeniden açılmaz.
**Yetki:** bu kayıt kod, birleştirme, canlıya alma, mağaza ya da ses üretimi onayı değildir. Her biri Mehmet'in ayrı sözüyle.

## 26 Aralık 2026
**Amaç:** sürdürülebilir gelir ve büyüme. Daha kapsamlı bir özellik belirgin biçimde daha çok kazandıracaksa sadelik uğruna elenmez.

| # | Konu | Karar | Durum |
|---|---|---|---|
| 1 | 1.0.7 | Öncelik, değişmez | Mehmet'in telefonunda; mağaza onayı bekliyor |
| 2 | Yolculuk sayfası (#58) | 1.0.8; 1.0.7 dalına birleşmez | Ekip onayladı; 1.0.7 mağazaya gidince 1.0.8 dalına |
| 3 | 44'ün eksikleri ve 45 | Salt okuma | Editörde |
| 4 | Kilitli hikâye sayfası | En öncelikli yeni iş | Kapsam aşağıda, onay bekliyor |
| 5 | İlk 4 hikâyede serbest sıra | 1.0.8 kapsamında | Kapsam aşağıda, onay bekliyor |
| 6 | Denemenin ilk 24 saati | 45'ten sonra tasarlanır | Araştırma |
| 7 | Kişisel yolculuk, 7 günlük Premium planı | Stratejik hedef; kapanmadı | 4–6'dan sonra |
| 8 | Hikâyeler | A1 korunur; A2 ve B1 adayları saklanır; yazım, ses, yeniden puanlama ve Maya bölme yok | Bekliyor |
| 9 | Bildirimler | 24 Aralık düzeni ölçülür, dokunulmaz | Ölçümde |
| 10 | Ücretsiz haklar | Değişmez | Kapalı |
| 11 | Kilitli sayfadaki sınama | Kişisel yolculuğun TEK karar ölçütü değildir (ekibin "artmazsa plan ekranı da satmaz" cümlesi geri alındı) | Kapalı |
| 12 | Sıralama | Seviye, sonra süre; okurun ilk istediği öne alınabilir | Kapalı |
| 13 | Kilitli kitap planda | Silinmez, ücretsizler öne geçer; bütün yolculuğu süresiz durduramaz | Kapalı |

## Onay bekleyen iki işin kapsamı

### Kilitli hikâye sayfası
- **Yapılacak:** deneme hakkı olana "7 gün ücretsiz oku", hakkı olmayana bugünkü Premium düğmesi. Altında aynı seviyeden, o an açabildiği bir hikâye. Ödeme koşulu satın alma sayfasında bugünkü gibi yazar.
- **Teknik engel [koddan]:** uygulama okurun denemesini daha önce kullanıp kullanmadığını bilmiyor; iPhone'da herkese 7 gün gösteriyor (`premium_offers.dart`, `iosFreeTrialEnabled`). Önce sunucudan "deneme kullandı mı" bilgisi gelmeli, yoksa düğme yanlış söz verir. Aynı kontrol bugünkü ödeme ekranında da eksik olabilir; editör doğrular.
- Deneme yalnız yıllık planda. Android'de süre mağazadan okunur; okunamazsa yazılmaz.
- **Maliyet (tahmin, editör doğrular):** uygulamada küçük; sunucuda küçük bir alan.
- **Ayrı ölçme:** düğme ve ücretsiz öneri ayrı dokunuş olarak kaydedilir ama aynı anda çıkar. Sırayla çıkarsak her adım aylar ister (aşağıda).

### İlk 4 hikâyede serbest sıra
- **Sunucu:** yalnız başlangıç yolculuğunda, ücretsiz durakta "sırası gelmedi" yanıtı kalkar (44'teki kod notu). Diziler değişmez.
- **Uygulama:** ortadaki kutu "2 hikâye bitti mi"ye bakar; bitiş ekranı bir önceki durağın `nextHook` cümlesi yerine sıradaki hikâyenin kendi cümlesini (`hookTr`) gösterir; avatar geriye yürümez.
- **Takılma riski:** yolculuk dört hikâye bitmeden kapanmıyor; okur birini hiç istemezse sonraki yolculuğa geçemez. Öneri: üçü bitmişse kartta küçük "Sıradaki yolculuğa geç"; dördüncü ve kutusu yolda bekler.
- **Maliyet (tahmin, editör doğrular):** sunucuda küçük, uygulamada orta; #58'in üstüne.

## Örneklem gerçeği (%80 güç, %5 hata, iki grup)
| Değişim | Grup başına kişi |
|---|---|
| Deneme → ödeme %39 → %49 | ~390 deneme (ayda 21 ile iki grup ~3 yıl) |
| Deneme → ödeme %39 → %59 | ~100 deneme |
| Kilitli sayfada basan %12 → %20 | ~320 |
| Kilitli sayfada basan %12 → %25 | ~140 |
Bu yüzden 10 puanlık ödeme artışı bugünkü hacimle kanıtlanamaz. Karar, erken göstergeler ve uzun pencereyle verilir; büyük etki aranır.
