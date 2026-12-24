# Uygulamanın sesi

**Karar:** Mehmet, 18 Kasım 2026: "Kullanıcılar bizim sıcak dostlarımız, canlarımız. Soğukluk olmasın, robotluk da olmasın." · **Sahibi:** Paul Ulus (metin), Dieter Koç (yerleşim).
Uygulamada kullanıcının okuduğu her cümle bu belgeye uyar.

## Kurallar
1. **Bir arkadaş gibi konuş:** "sen" diye, kısa, gündelik Türkçeyle. Resmî ve teknik dil yok.
2. **Önce iyi haber, sonra durum.** "Bugün 25 kelimeye baktın" sınırdan önce gelir.
3. **Sayı ancak yakınsa.** Küçük ve ulaşılabilir sayı cesaret verir ("Çaylak'a 58 XP kaldı"); büyük sayı yıldırır ("3.000 XP kaldı" yazılmaz). Uzaktaysa sayı yerine yol ve davet: "İlerlemeni gör".
4. **Suçlama ve eksik dili yok:** "kaçırdın", "kullandın", "bitti", "yetersiz", "başarısız", "erişim yok" yazılmaz.
5. **Satış da sıcak:** "Premium seni bekliyor", "istersen". Zorlamak, korkutmak, geri sayım yok.
6. **Hata olursa:** kısa bir özür ve ne yapabileceği. Teknik ileti gösterilmez.
7. **Abartı yok:** ünlem ölçülü, övgü gerçek bir şey için. Yapılmayan şey kutlanmaz.
8. **Söz tutulur:** ekrandaki her cümle kodun yaptığıyla aynıdır (README madde 9).
9. **Görselin gösterdiğini yazı tekrar etmez** (Mehmet, 24 Ara 2026: "Her şeyi yazarak açıklamayalım, hissettirelim."). Yazı yalnız okurun başka türlü anlayamayacağı şeyi söyler; ücret ve kural bilgisi açık yazılır.

## Bu sürümün metinleri
| Yer | Durum | Metin |
|---|---|---|
| Bitiş ekranı, XP satırı | Sıradaki rütbeye 60 XP ve altı | "+{n} XP · {Rütbe} olmana çok az kaldı!" |
| | 61–200 XP | "+{n} XP · {Rütbe}'a {kalan} XP kaldı" |
| | 200 XP'den uzak | "+{n} XP · {Rütbe} yolunda bir adım daha. İlerlemeni gör ›" |
| | Rütbe o an kazanıldı | "Artık {Rütbe}'sın! Yolunu gör ›" |
| Ana sayfa kişi kartı | Yakın (200 ve altı) | "{Rütbe}'a {kalan} XP · yolunu gör ›" |
| | Uzak | "{Rütbe} yolundasın · ilerlemeni gör ›" |
| Çeviri sınırı | | "Bugün 25 kelimeye baktın, eline sağlık. Yarın yine buradayız. Sınırsız bakmak istersen Premium seni bekliyor." Düğmeler: "Premium'a bak" / "Okumaya devam et" |
| Defter sınırı | | "Defterin 15 kelimeyle doldu, hepsi yerinde duruyor. Yeni kelime eklemek istersen Premium'da yer bol." (17 Ara: eski metin kelimelerin silineceğini ima ediyordu) Düğmeler: "Premium'a bak" / "Tamam" |
| Günün son hikâyesi bitti | İlk gün (iki hikâye) | "Bugünlük iki hikâye, harika gidiyorsun. Sıradaki yarın seni bekliyor." |
| | Sonraki günler (bir hikâye) | "Bugünün hikâyesini okudun, harika gidiyorsun. Sıradaki yarın seni bekliyor." |
| Kilitli içerik | | "Bu hikâye Premium'da. İstersen şimdi açalım." Düğmeler: "Premium'a bak" / "Şimdi değil" |
| Günlük açma kullanılmış (kapak sayfası) | Bugün "Bugünkü hakkını kullandın" + geri sayım | "Bugünün hikâyesini okudun. Yenisi yarın açılır; beklemek istemezsen Premium seni bekliyor." Geri sayım kalkar; düğme "Yarın açılır" |
Rütbe adına gelen ek (Çaylak'a, Meraklı'ya, Okur'a) Türkçe ses uyumuna göre yazılır.

## Bildirimler (Mehmet, 26 Kasım 2026)
> **23 Ara 2026 23:57, Mehmet:** "Amacımız kullanıcıyı geri getirmek. Kullanıcı geri getiriyorsak, daha fazla satıyorsak tüm kuralları yıkabilirsin. Ötesi yok." Madde 1 ve 2'deki hikâyeden cümle, merak ve hikâye adı yasağı **kalktı**; kararı okuma ve satış ölçüsü verir. Kalan sınır: söylenen şey hikâyede ve okurun kaydında doğru olur; ücret bilgisi açık kalır; izinsiz tanıtım bildirimi gitmez.

1. Bildirim bir arkadaşın kısa mesajı gibidir. Satmaz, kışkırtmaz, sır vaat etmez.
2. Başlık iki üç kelime: önce kullanıcıya özgü doğru bir bilgi ("4. gün", "7 kelimen", "Haftan hazır"); yoksa sade bir selam ya da haber. Hikâyeden cümle, merak cümlesi, soru ve ünlem yığını başlık olmaz. (9 Ara: Mehmet bildirimleri ekibe bıraktı; veri: kişiye özgü seri bildirimi %12,6 dokunma, genel ortalama %2,9.)
3. Gövde ne olduğunu düz söyler, sonra tek küçük davet: "Günün ücretsiz metni açıldı. Hemen oku."
4. Hikâyenin adı gerekiyorsa yalnız gövdede ve Türkçe adıyla.
5. Suçlama, sahte aciliyet, abartı yok.
6. Ücretle ilgili bildirim (deneme bitiyor) ne olacağını açıkça söyler: sonrasında hangi planın süreceğini ve iptal edilebildiğini.

7. His, kullanıcıya özgü doğru bir bilgiden doğar ("5 gündür okuyorsun", "Defterine eklediğin 7 kelime"); övgü sıfatından ("harika", "güzel") ve çekingenlikten ("istersen", "acelesi yok") doğmaz. Arkadaş taklidi yapılmaz ("aklımıza geldin", "seni özledik").
8. Başlığın tamamı 22 karakteri geçmez; ad başlıkta ancak sığıyorsa, yoksa gövdenin başında.
9. "Son hatırlatmamız" diyen bildirimden sonra gerçekten susulur.

Onaylı metinler (26 Kas 17:44): `ortak/editor_gorevi_2026-11-26_bildirim_metinleri.md`. Örnekler ve türlerin dökümü: `raporlar/2026-11-26_bildirim_ornekleri_taslak.md`, `raporlar/2026-11-26_editor_cevap.md` ("Bildirim dökümü"). Reddedilen yön: hikâyeden merak cümlesi çıkarıp başlığa koymak ("Kedi bugün gelmedi.").

**11 Ara 2026 KARAR (§6 geçerli; mahalle mizahı yok, araştırmaya dayalı ses) — eski taslak notu: (Mehmet: "motivasyonel, duygu hoplatan, ama pazarlamacı değil"):** Bildirim sesi "mahalleden bir okur arkadaş": kişisel bilgi + tek küçük değer + umut; mahalle mizahı (hedefi kullanıcı değil), dönen şablonlar, suçlama yok. Kurallar ve bütün metinler: `raporlar/2026-12-11_bildirim_sesi_yeniden.md`.

## Sonraki iş
Paul, yayından sonraki iki haftada uygulamadaki bütün metinleri bu kurallarla tarar (yalnız metin değişikliği).

## Yayındaki içerikte üç değişiklik türü (24 Ara 2026)
1. **Kesin hata** (kanıtlanmış dil, çeviri, mantık, quiz hatası): düzeltilir.
2. **Kalite iyileştirmesi** (doğru ama daha iyi olabilir): kazanç ve maliyet (ses üretimi dahil) karşılaştırılır.
3. **Performans hipotezi** (kısa metin, başka ses, kanca, sıra): okur verisiyle sınanır.
İyi olan metin tekrar tekrar değiştirilmez. Üçünde de canlıya çıkış Mehmet'in "yap"ıyla.
