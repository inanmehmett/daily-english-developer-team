# Sürüm 51 cihaz testi raporuna ekip yorumu (11 Ara 2026, sohbet oturumu)
Kaynak: `raporlar/2026-12-11_surum51_cihaz_testi_degisiklikler.md` ve `veri_2026-12-11_surum51/` görüntüleri. Editörün kör değerlendirmesi ayrıca o raporun sonuna eklenecek; bu dosya onunla karşılaştırılsın.

## 0. Görüntüde tutarsızlık (önce bu)
`seri_04_kutlama_4_gun.png`: büyük sayı **4**, başlık "4 gündür…", ama haftalık şeritte **5 işaret** (Pzt–Cum). Ya test verisi (Pzt okunmuş, seri sonra kopmuş), ya şerit "bu hafta okunan günler"i, sayı "kesintisiz gün"ü gösteriyor. İkincisiyse kullanıcı "beş gün okudum, neden 4" der. **Editöre:** sebebi yaz; şerit seriyle aynı şeyi göstermiyorsa koparak geçen günü farklı göster (boş halka) ya da şeridi yalnız serinin günleriyle doldur.

## 1. Kutlama ekranı: sakin mi, rozetli mi (Dieter, BJ, Don, Nassim)
- **BJ:** Kutlama davranıştan hemen sonra gelince iz bırakır; ekranın zamanlaması doğru.
- **Nassim (itiraz):** Ekran artık her gün açılıyor. 30 günlük okura her gün tam ekran "devam et" engeli bir haftadan sonra rutine, sonra sıkıntıya döner. Seri kullanıcıları zaten az (seri dağılımı: 648 kişi 0'da, 4 kişi 4+), ama korunması gereken tam onlar.
- **Dieter:** Sakin ekran temiz ama duygusal tepe yok; büyük "4" bir sayaç gibi duruyor. Ateş profil kartında var, kutlamada yok: iki ekran aynı dili konuşmuyor.
- **Karar önerisi:**
  1. Her gün açılan ekran **sakin kalır**, ama büyük sayının yanına profil kartındaki ateş simgesi büyük boyutta gelir (dil birliği; yeni çizim yok).
  2. Rozet yalnız **eşik günlerinde**: 3, 7, 14, 30. Diğer günler sakin hâl.
  3. 7. günden sonra eşik olmayan günlerde tam ekran yerine okuma bitiş görünümündeki seri satırı yeter (Nassim'in itirazı). Bu bir hipotez: ölçü, kutlamada "Devam et"e basma süresi ve ertesi gün dönüş.
  - Rozetli sürüm **52'ye**: 13 Ara akşamı kod kesimi; yeni görsel cihaz testine sığmaz. Ateşin büyük boyutu küçük iş, 51'e sığarsa girer.

## 2. Ödeme ekranına doğrudan geçiş: nasıl ölçülür (Sean, Nate)
- Örnek küçük (30 günde 18 basış), A/B yapılamaz. Önce/sonra karşılaştırma, 30 gün:
  - `Premium'la oku` basışı → `lockedContent` ödeme ekranı görme oranı (beklenen ~%100; eskiden 18'de 14).
  - Bu kaynaktan deneme başlatma / basış.
- Ayrı tutulacak: önizlemenin üstündeki küçük "Premium" düğmesi kendi kaynağıyla sayılsın, yoksa 14'e karışmaya devam eder. **Editöre:** iki düğmeye ayrı `source` değeri.
- Yorum: kayıp en fazla 4 kişiydi, kazanç da en fazla bu kadar. Doğru karar (aynı soru iki kez soruluyordu) ama büyük etki beklenmez.

## 3. Önizlemede 151'den 133'ünün çıkması (Don, Sean, Nate)
- **Don:** "Hiçbir düğmeye basmadı" kayıp demek değil; çoğu "bu ne?" diye bakan kişi olabilir. Asıl soru: çıktıktan sonra ne yaptı?
- **Ölçüm (editörden veri):** 133 kişiden
  - aynı oturumda ücretsiz bir metin açan,
  - hiçbir metin açmadan uygulamadan çıkan,
  - önizlemede geçirilen süre (2 sn altı = yanlışlıkla/merak; 10 sn üstü = okudu, karar veremedi).
- Önizlemede hiçbir şey açmadan çıkan ve o gün başka metin okumayan grup büyükse sorun gerçek. Ücretsize geçen büyükse önizleme işini yapıyor demektir. Veri gelmeden tasarım önerisi yok.

## 4. Günün Quizi (Charles, Paul)
- **Görünüşünden tahmin edilen kelimeler (enzyme, capsule):** Düzeltme gerekli; quizin işi kelime öğretmek, bu sorular bedava puan. **Paul:** Ayıklama istemcide yapılırsa aynı gün iki sürüm farklı set görür ve "#72"yi paylaşanlar farklı soruları karşılaştırır. Ayıklama **sunucuda, set oluşturulurken** yapılmalı; herkes aynı seti görür. Sürüm 52.
- **Zorluk (overgrown, playwright, enzyme):** Set ortak kalmalı (paylaşım ve "#72" bunun üzerine kurulu). **Charles:** bant A1–B2 yerine **A2–B1** olsun; B2 kelimeleri A1 okuru yanlış yaptırıp küstürüyor, B2 okuru A2 sorudan sıkılmaz çünkü ortalama 7,7/10 zaten. Bunu doğrulamak için: soru bazında doğru oranı; %40 altı sorular hangi seviyeden?
- **Erişim (okuma ekranına davet olmadan):** Veride sorun erişimden çok tekrarda: 166 kişiden 98'i 30 günde yalnız bir kez çözmüş; dönüp yine çözen 69'dan 46'sı. Öneriler:
  1. Günde tek bildirim sırasında quiz zaten aday; okumayan günlerde öncelik quiz olsun (okuyan gün okuma önde).
  2. Quiz sonuç ekranında "Yarınki quiz #73 sabah hazır" satırı (yarına randevu, yeni ekran yok).
  - Ölçü: ilk kez çözenlerin 7 gün içinde ikinci kez çözme oranı (şu an 117'den 46, ~%39).

## Turlarda elenenler
- Kutlamaya her gün rozet: eşik dışı günde rozet değersizleşir.
- Quizde kişiye göre seviye: ortak set ve paylaşım bozulur.
- Önizlemeye "ücretsiz örnek sayfa" eklemek: veri yokken tasarım (Mehmet kuralı).
