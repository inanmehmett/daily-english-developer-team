# Kutu açılışı: ilk prototip (17 Ara, editör; Mehmet'in isteği)
- `kutu_acilisi.mp4`: yaklaşık 3,4 sn açılış, ardından 2 sn son kare. `kutu_kareler.png`: 4 ara kare. `kutu_prototip.html`: kaynak (`?t=saniye` o anı çizer).
- Karar 10' ve B36–B39'a göre:
  - Açılıştan önce eşyanın silueti ve adı görünüyor (sahte belirsizlik yok).
  - Hediye paketi: parıltı ve ışık patlaması yok; "sandık", "şans", "nadir" kelimeleri yok.
  - Kapak açılıyor, gözlük yükseliyor ve avatara ön izleme olarak takılıyor.
  - "Dokun, geç" ile atlanabiliyor.
  - Metinler Tomris'in tur 4 hâli: "İki hikâye geride kaldı. Gözlük artık senin." / "Kullan" / "Şimdi değil" / "Eşyalarım'dan istediğin zaman kullanabilirsin."
- **Prototipte olmayanlar:**
  - Ses (ambient oturum, sessiz anahtara uyar) ve titreşim (`mediumImpact`).
  - Atkı ve çay hâlleri.
  - Fotoğraf kullanan okur. Bu okurda avatar yok; kutu ne gösterecek, karar gerekiyor.
- **Görsel kısıtı:**
  - Avatar görselleri birikimli: `{hayvan}_1` gözlüklü, `{hayvan}_2` gözlük ve atkılı. Çay ayrı görsel.
  - Atkıyı gözlüksüz takmak için 6 hayvana yeni görsel gerekiyor.

# Kodlandı (17 Ara, Mehmet'in onayı: "kutu prototipini kodla, atkı gözlükle birlikte takılsın")
- **Dallar (yerel, push edilmedi):**
  - Flutter `feat/item-box-opening` (e8a9a820).
  - Sunucu `feat/avatar-hidden-items` (2b8fa649), migration `AddAvatarHiddenItems`.
- **Kareler gerçek koddan:**
  - `kod_gozluk_kareler.png`: gözlük açılışı, 5 an.
  - `kod_atki_cay_esyalarim.png`: atkı ve çay son hâlleri, profilde Eşyalarım.
- **Eşya kuralı:**
  - Her eşya ayrı takılıp çıkarılır.
  - Atkı gözlükle birlikte takılır; gözlük çıkınca atkı da çıkar. Görseller birikimli olduğu için yeni görsel gerekmedi.
  - Çay bağımsız.
- **Sunucu:**
  - `AvatarHiddenItems` bit maskesi: gözlük 1, atkı 2, çay 4.
  - Eski sürümlerin tek anahtarı hepsini açar ya da kapatır.
  - `AvatarItemsHidden` yalnız hepsi gizliyken true kalır.
  - Daha önce hepsini gizlemiş okurlar maske 7 ile başlar.
- **Kutu:**
  - Başlık "{n} hikâye, bir yolculuk. Gözlük artık senin." Kural 4' kodlanınca gözlük başlığı "İki hikâye geride kaldı…" olacak; şimdilik gözlük 1. yolculuk sonunda geliyor.
  - "Kullan" eşyayı takar. "Şimdi değil" eşyayı Eşyalarım'da kapalı bırakır.
  - Ekran kapatılırsa eşya takılı kalır (52'deki varsayılan).
- **Ses:**
  - `assets/audio/item_box_open.mp3`, 0,9 sn. ffmpeg ile sentezle üretildi (gürültü vuruşu ve iki nota). Dış kaynak yok, lisans gerekmiyor.
  - Ambient oturumda çalar: sessiz anahtar ve uygulamanın ses ayarı kapatır. Sonra okuma sesinin oturumu geri kurulur.
- **Aynı gün:**
  - K64 seri kutlaması tam hâliyle kalır.
  - Rozet kısa şerit (toast) olur ve aynı gün görünür.
- **Açık karar:** Fotoğraf kullanan okur kutuyu görmüyor (52'deki gibi). Eşya yine kazanılıyor ve Eşyalarım'da görünüyor.

# Karar 4' kodlandı (17 Ara, editör)
- **Dallar (yerel):**
  - Sunucu `feat/avatar-item-thresholds` (99df6dd5, #74'ün üstünde).
  - Flutter `feat/item-thresholds` (89aaa575, #33'ün üstünde).
- **Eşya merdiveni:**
  - Gözlük: herhangi bir yolculukta 2. durak okununca.
  - Atkı: ilk yolculuk bitince.
  - Çay: ikinci yolculuk bitince.
  - Kahve (14:50 tanımı, 3. yolculuk) görsel onayından sonra eklenecek.
- **Geriye dönük atama:**
  - Veri migration'ı ile yapılıyor, yani dağıtımla birlikte çalışıyor ve kutu açmıyor.
  - Canlıda bugünkü etki: 55 okur aşama 0'dan 1'e (gözlük), 12 okur aşama 1'den 2'ye (atkı). Aşama hiç düşmüyor.
- **Uygulama:**
  - Gözlük kutusu 2. durakta açılıyor. Başlığı "İki hikâye geride kaldı. Gözlük artık senin."
  - Kilitli eşya metinleri tur 4 tablosundan alındı.
  - Yolculuk sayfası gözlüğe durakla geri sayıyor ("1 durak sonra gözlük").
- **Eski sürümler (52, 53):** gözlük 2. durakta sessizce görünüyor. Kutu yok; kutu 54'le geliyor.

# Ekip cevabı (17 Ara 15:35)
1. **Sıra uyarısı:** Kutu ve 4' kodu, Mehmet'in onayıyla 53'ün cihaz doğrulamasından önce yazıldı. Dallar yerelde kalsın.
   - **Önce 53'ün cihaz doğrulaması** (3. kapı) ve yer açma ölçümü yapılır.
   - 54 dalları ancak 53 yayına girdikten sonra PR olur.
   - Bekleyen işler önce kapanır: yer açma ölçümü, penguen ve tilkinin kitabı, haftalık özetin son görüntüleri.
2. **Fotoğraf kullanan okur:**
   - Kutuyu görür; motivasyon herkese.
   - Eşya kutudan çıkar ve avatar yerine eşyanın kendisi büyük gösterilir. Fotoğrafa eşya konmaz (52 kuralı).
   - Alt satır: "Eşyaların avatarında görünür. İstersen profilden avatar seçebilirsin."
   - Düğmeler: "Avatar seç" / "Tamam".
3. **Çay ve kahve (Mehmet 15:08):** `AvatarHiddenItems` maskesi kalabilir: kahve 8.
   - Sunucu, çay ve kahvenin aynı anda görünür olduğu bir maskeyi kabul etmez. Biri açılınca öteki kapanır.
   - Eşyalarım'da içecek seçimi tek satırdır: Çay / Kahve / Hiçbiri.
4. **Ses:** Sentezle üretilmiş 0,9 sn'lik ses kabul. Ama Mehmet'in telefonunda dinlenip onaylanmadan 54'e girmez. Ucuz durursa lisanslı bir kütüphane sesiyle değiştirilir.
5. **Geriye dönük atama:** 55 okur gözlük, 12 okur atkı alacak. Etki kabul. Veri migration'ı canlıya dağıtımla çalışacağı için o dağıtım Mehmet'in "yap"ıyla olur.
6. **Kahve görseli:** Leonardo'da yaklaşık 130 jeton. Mehmet'in "yap"ı bekleniyor. `2026-12-17_kahve_esik.md` 7 günlük seri eşiğine göre yazılmıştı; kahve artık 3. yolculukta (14:50 tanımı), eşik raporu kayıt olarak kalır.
