# Bildirim metinleri: uygunsuz ifade taraması ve umut veren yeni hâlleri (2 Ara 2026)

**İsteyen:** Mehmet, 2 Ara 18:34: "Başka uygun olmayan ifade içeren bildirimler var mı görelim. Umut verelim, ümitvar olalım. Yapacağız, başaracağız. Örnek almak istediğin uygulama varsa iyi örnekleri alabilirsin." · **Kaynak:** `Services/PushNotificationService/PushText.cs` (sunucu, copy_v4) ve `lib/l10n/app_tr.arb` (uygulama içi). Kod 2 Ara'da okundu. · **Ölçüt:** `ortak/uygulamanin_sesi.md`.

## Sonuç
- Sunucu ve uygulamanın 24 bildirim metni tarandı. **9'u değişmeli.** Yeni hâller 1. tur ve bağımsız eleştiriden geçti.
- **Yeni ilke (Mehmet, 2 Ara):** umut, kullanıcının gerçek ilerlemesinden doğar: okuduğu hikâye sayısı, serisi, sıradaki hikâyenin kaçıncı olacağı. Boş tezahürat yok ("başaracaksın!" gibi). Sesin 7. kuralı korunuyor: övgü sıfatı ve çekingenlik yok.
- **Ekibin hatası:** Mehmet'e verdiğimiz iki taslak ("Ne zaman istersen buradayız", "Bir süredir görüşemedik") 7. kurala aykırıydı. Biri çekingenlik ("istersen"), öbürü arkadaş taklidi. Geri çekildi.

## Değişmesi gerekenler
| Kod | Şimdi | Sorun | Yeni (taslak) |
|---|---|---|---|
| E10 (7. gün, hiç hikâye bitirmemiş) | **Son hatırlatmamız** · "İlk hikâyen {ad}, 5 dakikalık. Bundan sonra yazmayacağız; canın isteyince aç." | "canın isteyince" umursamaz; kapı kapatıyor | **İlk adımın hazır** · "{ad} 5 dakikalık ve senin seviyende. İlk adım için yeter. Bu son mesajımız." |
| E14 (14. gün) | **Son hatırlatmamız** · "Bundan sonra seni dürtmeyeceğiz. {ad} hazır, 5 dakikalık; canın isteyince buradayız." | "dürtmek" laubali, rahatsız ettiğimizi söylüyor; "canın isteyince" | **Sıradaki hikâyen** · "{n} hikâye okudun. Sıradaki {ad}, 5 dakikalık. Bu son mesajımız." (n=0 ise: "{ad} hazır, 5 dakikalık. Bu son mesajımız.") |
| E4 Günün quizi | "10 kısa soru geldi. Canın isterse bir dene." | "Canın isterse" çekingen | "10 kısa soru hazır. Okuduklarını pekiştirir." |
| E12 (3. gün) | **Selam** · "Sıradaki hikâyen {ad}, 5 dakikalık. Müsait olunca uğra." | Başlık bilgi taşımıyor; "müsait olunca" çekingen | **Sıradaki hikâyen** · "{ad} hazır, 5 dakikalık. Bu senin {n}. hikâyen olacak." |
| E13b (7. gün) | **Merhaba** · "{ad} hazır, 5 dakikalık. Müsait olunca uğra." | Aynı | **Hikâyen hazır** · "Kaldığın yerden devam: {ad}, 5 dakikalık. {n}. hikâyen olacak." |
| E5 Kelimeler | "…tekrar etme günü. Bir göz at." | "Bir göz at" zayıf; neden yok | "Defterindeki {n} kelime bugün tekrar için hazır. Tekrar edilen kelime akılda kalır." (15 üstünde sayısız, mevcut kural) |
| Seri tehlikede (uygulama) | **{n} günlük serin bugün bitmesin** · "Gece yarısına kadar kısa bir hikâye yeter." | Kayıp ve saat baskısı; "bitmesin" sesin 4. kuralına yakın | **{n} gündür okuyorsun** · "Bugün kısa bir hikâyeyle serin {n+1}. güne çıkar." (n=1 ise başlık "Serin başladı") |
| Okuma saati (uygulama) | **Okuma saatin** · "Kaldığın hikâye seni bekliyor. Birkaç sayfa bile seriyi işletir." | "seriyi işletir" bozuk Türkçe; seri hikâye bitirince sayılıyorsa (E3 öyle diyor) söz tutulmuyor | Yarım hikâye varsa: "{ad} yarıda kaldı. Birkaç dakikayla bitirebilirsin." Yoksa: "Bugünün hikâyesi hazır: {ad}." |
| Bildirim izni (uygulama içi ileti) | "Bildirim izni verilmedi. Lütfen ayarlardan izin verin." | "siz" dili; sesin 1. kuralı | "Bildirim izni kapalı. Telefonun ayarlarından açabilirsin." |

**Bildirim değil, aynı sorun:** kariyer ekranındaki "Aydın'a yaklaşık 89 günlük okuma kaldı" sesin 3. kuralına aykırı (büyük sayı yıldırır). Yakın değilse sayı yerine "Aydın yolundasın · %57" yazılsın. Kuyruk 28.4 ile birlikte.

## Uygun bulunanlar (değişmez)
- E1, E2 ("Bir gün bile atlamadın"), E3 ("İyi haber … geri alabilirsin"): umut zaten var.
- E6, E7, E8 ("Yerini tuttuk"), E9, E11 a/b/c ("Çayını al"), E13.
- D1–D4: deneme bitişi; açık ve gerekli.
- Seri tamam ("Yarın görüşürüz"), rozet, rütbe, yolculuk ("Hikâyen açıldı").

## İyi örneklerden alınanlar
- **Duolingo:**
  - Yüzlerce hazır metin arasından her okura en çok işe yarayanı seçiyor. Aynı metni sık kullanmıyor, çünkü yeniliği geçince etkisi düşüyor ([Duolingo blog](https://blog.duolingo.com/hi-its-duo-the-ai-behind-the-meme/), [KDD 2020 makalesi](https://research.Duolingo.com/papers/yancey.kdd20.pdf)).
  - **Alınan:** her türe iki üç hâl yazılacak, gönderim kaydında hangisi gittiği tutulacak (copy_v4 ölçümü 10 Ara).
  - "Bu hatırlatmalar işe yaramıyor gibi, göndermeyi bırakıyoruz" diyen son bildiriminin en etkili mesajları arasında olduğu yazılıyor ([kaynak](https://jtbdux-protocol.pages.dev/adoption-and-behavior/behavior-design-patterns/how-duolingo-engineered-50-million-daily-users-and-the-backlash-that-came-with-it)). Bizim "son mesajımız" fikri bununla örtüşüyor; dürüstlük kalıyor, soğukluk gidiyor.
- **Duolingo'dan alınmayan:** suçluluk ("Duo'yu üzdün"). Kullanıcıları kızdırdığı ve utandırmanın ters tepebildiği yazılıyor ([Business Insider](https://businessinsider.nl/duolingo-is-mean-whiny-and-annoying-gen-z-loves-it/)). Mehmet'in umut yönüne de aykırı.
- **Busuu:** her gün aynı, kimliksiz, öğüt veren bildirim değersizdir; bildirim gerçek bir şey getirmeli ([Busuu tasarım yazısı](https://medium.com/busuu/designing-push-notifications-that-dont-suck-af6aaa0ea85)). **Alınan:** her metinde okura özgü bir gerçek (adı geçen hikâye, sayısı, kelimeleri).

## Bağımsız eleştiri (tur 2) ve kabul edilenler
- "Kaldığın yer duruyor" başlığı yarım hikâye çağrıştırıyor, oysa {ad} yeni hikâye olabilir. **Kabul**, E14 başlığı "Sıradaki hikâyen" oldu.
- "Kaldığın yerden devam etmek kolay" kanıtsız. **Kabul**, çıkarıldı.
- "Bir hikâye, bir adım daha" slogan gibi. **Kabul**; yerine okurun gerçek sayısı ("{n}. hikâyen olacak").
- "Selam" ve "Merhaba" başlıkları boş. **Kabul.**
- "Okuma saatin" kullanıcı saat seçmediyse söz tutmuyor, "seni bekliyor" ima yoluyla suçluyor. **Kabul**, gövde değişti. Başlık için editör hangi koşulda gittiğine bakacak.
- Eleştirmen "{ad} hazır" başlığı önerdi. **Reddedildi:** kural 4, hikâye adı yalnız gövdede.
- "Bundan sonra seni rahat bırakıyoruz" önerildi. **Reddedildi:** rahatsız ettiğimizi ima ediyor ("dürtmek" ile aynı sorun).
- **İtiraz, Nassim:** "{n}. hikâyen olacak" için sayının doğru gelmesi şart. Yanlış sayı umut değil güvensizlik doğurur. **Kabul:** editör sayıyı tamamlanan hikâye kaydından alacak; bilinmiyorsa cümlenin o parçası yazılmaz (PushText kuralı).

## Mehmet'ten beklenen
Tablodaki 9 yeni metnin onayı (değiştirmek istediğin olursa söyle). Onaydan sonra editör metinleri bir dalda değiştirir. {n} hesapları ve iki koşullu gövde küçük kod işi. Yayın her zamanki gibi "yap" ile.
