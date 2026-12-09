# Denemeyi iptal edenler ve bırakanlar için ne yapıyoruz? (10 Ara 2026, gece)

**İsteyen:** Mehmet, 01:21. "Denemeyi kapatan, iptal eden, gidenlere hiç bulaşmıyoruz: ne e-posta ne bildirim. Neyi daha iyi yapabiliriz? Geri bildirim de alıyoruz. Bu kullanıcılar için başka neler yapabiliriz?"
**Masada:** Steve, BJ, Sean, Tony (destek), Paul, Nassim.

**Not:** Mehmet'in ilk metinleri ve yolculukları kolaylaştırma, "başarma hissi" fikri **metin kalite kontrolü bitince** konuşulacak. `ortak/durum.md` gündemine yazıldı.

## Bugün ne var (kod ve panel)
| Yer | Durum |
|---|---|
| Kampanyalar | 4 kampanya var, **4'ü de duraklatılmış**: StreakAtRisk, Welcome50, SaveOffer, WinBack50. Yani iptal edene giden bir şey yok. |
| İptal anı | Sunucu `TriggerOnSubscriptionCancelledAsync` çağırıyor; WinBack50 duraklatıldığı için hiçbir şey çıkmıyor. |
| Deneme bitiyor | 2 gün kala bildirim, bildirim ulaşamazsa e-posta (#50, 9 Ara). |
| Geri bildirim | Toplam **5** kayıt (2 hata, 2 fikir, 1 diğer). İptal nedeni soran hiçbir şey yok. |

## Veri: 14 kişi (müşteri)
- 5'i iptal etmiş ama denemesi sürüyor (13–14 Ara'ya kadar açık).
- 9'unun denemesi bitmiş.
- **Çoğu iptalden sonra uygulamaya gelmiyor.** Son görülme genelde denemenin 1–3. günü.
- **İstisnalar:** kayıt 54'te 21 aktif gün, 78 dk okuma; kayıt 57'de 83 dk okuma. Bunlar uygulamayı seven ama ödemeyen kullanıcılar. İptal ettiği hâlde okumaya devam eden okuru kaybetmek, ödemeyen okuru kaybetmekten daha pahalı.
- **E-posta:** 14 kişinin hepsinin hesabında e-posta var.

## Ekibin önerisi
**İlke (BJ, Sean):** Denemeyi iptal eden müşteri değil ama hâlâ okurumuz. İlk hedef onu ücretsiz katmanda döngüde tutmak; ikincisi, haklı bir anda geri teklif.

1. **Neden vazgeçtin? (Tony, Charles)**
   - iOS ve Play, yenileme kapanınca sunucuya bildirim yolluyor.
   - Kullanıcı uygulamayı bir sonraki açışında tek satırlık bir kart çıkar: "Denemeni kapattığını gördük. Neden? Pahalı / Yeterince kullanamadım / Aradığım bu değildi / Sadece bakmak istedim / Başka". Kapatılabilir, bir kez sorulur.
   - Cevap paneldeki geri bildirime düşer. Bu, bugün olmayan "neden" verisini verir.
2. **Kalan deneme günlerini dolu dolu kullandır (Steve):** İptal eden kişinin denemesi bitene kadar her şey açık. Ana sayfada sakin bir satır: "Denemen 14 Aralık'a kadar açık; o güne kadar bütün hikâyeler senin." Bu satış değil, hizmet.
3. **Deneme bitince yumuşak iniş (Don, Paul):** Bitiş günü ilk açılışta: "Denemen bitti. Serin, defterin ve yolculuğun duruyor; her gün bir hikâye ücretsiz devam." Kaybettiklerini değil, kalanları söyler (ses kuralı 4).
4. **Geri dönüş teklifi (Sean; şerh Nassim):**
   - Mağazanın kendi geri kazanım teklifleri: Apple win-back offer, Google Play win-back. Fiyat mağazadan gelir, bizim kampanya indirim vaat etmez.
   - Yalnız denemede **en az 20 dk okumuş** ve bittikten sonra 7–14 gün içinde gelmemiş olana.
   - Tek bildirim, tek uygulama içi kart. WinBack50 kampanyası bu kurala göre yeniden açılır.
   - **Nassim:** "İndirimi beklemeyi öğretir." **Kabul:** teklif kişi başı ömür boyu bir kez ve önceden duyurulmaz.
5. **E-posta (Tony):**
   - Hizmet e-postası serbest: deneme bitiyor, hesabın, "denemen bitti, şunlar duruyor". Bunlar zaten var ya da eklenecek.
   - **Tanıtım ve teklif e-postası için açık izin gerekir.** Türkiye'de ticari elektronik ileti için önceden onay ve İYS kaydı gerekiyor. Mehmet'in kayıtlı şirketi yok, bu yüzden izin altyapısı ve İYS kaydı netleşmeden **teklif e-postası atılmaz**. Bu hukuki bir konu; ekip avukat değil. Onay kutusu onboarding'e değil, profil ayarlarına konur.
6. **Gelen geri bildirime dönüş (Tony):**
   - 7 Ara: "önerilen diziyi açamıyorum" bildirimi, editörün 9 Ara düzeltmesiyle (`17b0d4a0`, dizinin katalogda olmayan bölümleri) çözülmüş olabilir. Sürüm 51 çıkınca kullanıcıya kısa bir teşekkür ve "düzeldi" yazılsın.
   - Geri bildirim sayısı az (5); profil sayfasındaki giriş görünür mü, editör kontrol etsin.

## Ölçü
- İptal edenlerden 14 gün içinde ücretsiz katmanda okumaya devam edenlerin payı.
- Geri kazanım teklifinden dönenler.
- "Neden" cevaplarının dağılımı.

Başlangıç değeri: bugün iptal edenlerin büyük kısmı iptalden sonra gelmiyor; kesin pay 52.1 ile çıkarılacak.

## Kuyruk 52
Editöre gidiyor.

## Mehmet'in kararı (10 Ara 01:26)
"Geri dönüş için indirim uygulama. Bu biraz direkt alanlara haksızlık olur. Bir de taktik olabilir."
**Madde 4 kalktı:**
- İndirimli geri kazanım teklifi yok: mağaza win-back teklifi de yok.
- `WinBack50` duraklatılmış kalır.
- Geri dönüşte yalnız ücretsiz katmanda döngü (madde 2, 3) ve "neden" sorusu (madde 1).

**Ekibe kural:** tam fiyatla ödeyene haksızlık olacak, iptali ödüllendiren hiçbir indirim önerilmez.
