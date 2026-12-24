# Daily English içerik denetimi: Claude'un bağımsız değerlendirmesi ve çalışma planı

**Tarih:** 25 Aralık 2026 · **Kime:** Mehmet ve ChatGPT · **Durum:** 1. aşama. Kod, veri tabanı, metin, çeviri ve seste hiçbir değişiklik yapılmadı; ElevenLabs kullanılmadı.
**Eki:** `Claude_Karar_Listesi_dolu.csv` (596 satır; her satırda karar, gerekçe, önerilen EN ve TR, teknik etki, öncelik). Mehmet'in karar sütunu boş.

## 1. Sonuç
1. ChatGPT'nin denetimi değerli: gerçek hatalar bulmuş. Ama 596 satırın büyük bölümü hata değil, üslup tercihi. **172 satırı kabul ediyorum** (89 aynen, 83 revize ederek), 226'sını reddediyorum, 116'sı kaynakla doğrulanmalı.
2. Emek okurun olduğu yere gitmemiş. Kayıtlı okumaların **%86'sı 20 metinde**; "koru" dışındaki 523 satırın yalnız 38'i bu metinlerde. Bunların da 9'u değişmeye değer.
3. Okurun gördüğü en büyük kalite sorunu İngilizce metin değil, **dokununca çıkan Türkçe cümle çevirisi**. Paketteki karar listesi bunu kapsamıyor.
4. ChatGPT'nin kaçırdığı en az 7 çelişki buldum. Bazı önerileri de yanlış.

## 2. Envanter kontrolü
| Konu | Sonuç |
|---|---|
| Dosya bütünlüğü | Listedeki 20 dosyanın hepsi SHA-256 ile aynı |
| Paket ile canlı | **Yayındaki 296 metnin gövdesi, başlığı ve açıklaması paketle birebir aynı** (25 Aralık, parmak iziyle). 19 Aralık kaynağı İngilizce metin için hâlâ geçerli |
| Aktif metin sayısı | Pakette 301, canlıda 296. 1072 silindi; 153, 161, 175, 176 gizlendi. Bu metinlere ait 9 satır düştü |
| Eşleşmeyen Jane Eyre satırı | Çözüldü. Metinde "put an advertisement into the county paper" var; alıntıya "I" eklenmiş. Cümle doğru, değişiklik gerekmiyor |
| Eksik 32 metin | Doğru: kayıtları yok. 16'sını baştan sona okudum, 16'sı kaldı (Bölüm 6) |
| "Koru" satırları | 73 satır değişiklik önermiyor; bulgu sayılmamalı |

"exact" etiketi yalnız cümlenin metinde geçtiğini gösterir, önerinin doğru olduğunu göstermez.

## 3. Kararların dağılımı
| Seviye | Kabul | Revize | Ret | Doğrula | Koru | Düştü |
|---|---|---|---|---|---|---|
| A1 | 9 | 14 | 58 | 3 | 32 | 0 |
| A2 | 11 | 12 | 60 | 14 | 17 | 0 |
| B1 | 25 | 36 | 57 | 75 | 15 | 2 |
| B2 | 44 | 21 | 51 | 24 | 9 | 7 |
| **Toplam** | **89** | **83** | **226** | **116** | **73** | **9** |

**Sınır:** 63 satırı hikâyenin bağlamında açıp kontrol ettim. Kalanlarda karar cümle düzeyinde; CSV'de ayrı yazıyor. Uygulamadan önce kabul edilen her satır bağlamında okunmalı.

## 4. ChatGPT ile anlaştığımız önemli hatalar
| Metin | Hata |
|---|---|
| 1030 Tom Sawyer | Üretim artığı yayında: "behind her back? no —" ve "sitting still??" |
| 1073 | "Twenty-three straight families" bambaşka anlaşılır |
| 841 | İngilizce metinde Türkçe "sayaç" kalmış |
| 1041 Jane Eyre | "Liar" Türkçeye "yük" diye çevrilmiş; "the whole of the chapter" cümlesi yazım artığı |
| 842, 859, 844, 909, 826, 953, 887 | Yaş, mesafe, saat, sıra ve kelime sayısı tutmuyor. Hepsini hesaplayıp doğruladım |
| 1115 Dracula, 1100 Canterville | Takvim ve yaş hataları |
| 905 | İki gri tik "iletildi" demek; metin "iletilmedi" diyor |

## 5. Anlaşamadığımız noktalar
**Yanlış bulduğum öneriler**
| Metin | ChatGPT | Benim görüşüm |
|---|---|---|
| 911 | "Sekiz kelime" yanlış, silinsin | Doğru: "Don't let them tell you it's too late" tam sekiz kelime |
| 863 | Eylül 29 sayfa olsun | Metin bir haftanın kesildiğini söylüyor. Doğrusu 23 sayfa |
| 1041 | "Mist bred typhus" yanlış nedensellik | Brontë'nin kendi imgesi; kalsın |
| 1100 | "Blood stains in a sitting room" değişsin | Wilde'ın ünlü esprisi; kalsın |
| 994 | "Seventeen centuries" yaklaşık on sekiz olsun | Eratosthenes'ten 1522'ye yaklaşık 1.760 yıl; metin yanlış değil |
| 850 | Bir yerde düzeltme | Aynı hata metinde iki yerde; ikisi birlikte düzelmeli |
| 1033, 1005, 1084 | Kancayı kaldıran uzun cümleler | Bir iki kelimeyle doğruluk sağlanıyor, merak kalıyor |

**Yöntem farkları**
- **A1 cümleleri uzuyor.** 83 A1 önerisinin 59'u daha uzun: ortalama 6,7 kelimeden 8,2'ye. "My bus was gone." ve "No fast hands." gibi kısa cümleler hata değil, seviyeye uygun.
- **Diyalog düzleştiriliyor.** "You hear them?", "This train goes to the city?" gibi konuşmalar doğal. Hepsini tam cümleye çevirmek sesi öldürür.
- **Kapanmış kararlar geri gelmiş.** 833 "This 7 goes out" 24 Aralık'ta reddedilmişti; 838 "Seven years ago" ise "yirmi yıl" diye karara bağlanmıştı, listede yine "doğrula" yazıyor.
- **Aynı ifadeye farklı etiket.** "The lunch people" 817'de "aday", 818'de "düzelt".
- **Puanlar ölçüm değil.** 93/100 gibi puanlar tek okuyucunun görüşü. Karar için kullanılmamalı.

## 6. ChatGPT'nin kaçırdıkları
| Metin | Bulgu | Öneri |
|---|---|---|
| 849 The Man Who Never Left | Tom 1987'de 28, 1996'da 49, 2025'te 74 yaşında; ayrıca 1959'da okulda | 1996'da 37, 2025'te 66; "1959" yerine 1965 |
| 849 | Mektuplar "salı" yazılmış, tarihi 16 Şubat 1987 pazartesi; mektup "dün gece" diyor | Metinde pazartesi, açıklamada "ertesi gün" |
| 846 The Locked Drawer | Fırtına 14 Şubat, sahne 3 Mart; koca "üç hafta önce" gömülmüş | "Two weeks earlier" |
| 902 Autocomplete | Eşi martta ölmüş, sekiz ay geçmiş; ama kızı "Noel'de" konuşmuş | "At Christmas" yerine "in the summer" |
| 979 The Loan | Açıklama "forty-year-old debt" diyor; borç 40 birim, otuz yıllık | "thirty-year-old debt" |
| 914 The Piano Upstairs | Ocakta tanışıyorlar, martta "dört aydır" tanışıyorlar | "three months" (takvim yeniden sayılmalı) |
| 1062 Beck Weathers | Sabah gelen kişi "a guide" yazılmış; bildiğim kadarıyla Hutchison müşteriydi | "a climber"; kaynakla doğrulanmalı |
| 1129 | Ezilen kakao toz değil macun olur | "dark paste"; kaynakla doğrulanmalı |
| 1023 Rabbit Island | "900 tavşan" ve "düşmanı yok" eskimiş; 2026'da yaban domuzlarının tavşan yediği bildirildi | "hundreds of", "few natural enemies" |

**Okuduğum 16 metin:** 846, 849, 893, 897, 902, 914, 978, 979, 980, 981, 983, 1025, 1026, 1062, 1101, 1102. Özgün C1 öyküleri (893, 897, 978, 980, 981, 983) güçlü; dokunulmamalı.
**Kalan 16:** 143, 1027, 1028, 1031, 1038, 1043, 1044, 1093, 1104, 1106, 1107, 1108, 1109, 1112, 1113, 1114. Çoğu uzun klasik; aslıyla karşılaştırma ister.

## 7. Güncel kaynakla baktıklarım
| İddia | Sonuç |
|---|---|
| 1023: yaklaşık 900 tavşan | Eskimiş. Ağustos 2026 haberi 500'ün üstünde diyor: https://view.asiae.co.kr/en/article/2026081015345738107 |
| 1037: yılda altı milyon ziyaretçi | 2025'te 6,75 milyonun üstünde: https://sete.toureiffel.paris/en/press/press-releases/exceptional-year-visitor-numbers-eiffel-tower |
| 1088: 1930'da on bir saat | Doğru, on bir saate yakın: https://holidaystoswitzerland.com/glacier-express-fares-timetables-and-info/ |
| 1024: beynin iki yanı birlikte çalışıyor | Doğru: https://www.sciencenews.org/article/whistled-language-uses-both-sides-brain |

CSV'deki öteki tarih ve bilim kararları genel bilgiye dayanıyor; uygulamadan önce kaynak eklenmeli.

## 8. Okur verisi ne diyor?
1 Ekim – 25 Aralık, müşteri hesapları, tekil okur-metin çifti:
- 1.670 başlama, 962 bitirme. Yalnız 95 metin en az bir kez açılmış; yayındaki metinlerin üçte ikisinde kayıtlı okuma yok.
- En çok açılan 10 metin okumaların %66'sı, 20 metin %86'sı.
- Aralık'ta 166 kişi cümle çevirisini **4.347 kez** açmış. Çeviri kalitesi okurun her gün gördüğü şey.
- Daha önce okunan 644 kayıtlı A1 çevirisinin 101'i için düzeltme önerilmişti; 1.073 A1 cümlesinin çevirisi henüz kayıtlı değildi. A2 ve üstü hiç incelenmedi.
- Metin bazında 1/7 gün dönüş için örneklem yetersiz. Hiçbir metin için "okuru geri getiriyor" denemez.

## 9. Değişikliğin bedeli
- Kabul edilen 172 satırın 26'sı yalnız tanıtım metni; ses etkilenmez. Kalan 146'sı ses, kelime zamanı ve cümle çevirisini etkileyebilir.
- Ses sağlayıcısı kayda göre: 86 satır Google, 19 satır ElevenLabs, 41 satırda ses kaydı alanı boş.
- ElevenLabs satırlarında yalnız önerilen parçalar yaklaşık 1.060 karakter; cümlenin tamamı okunacağı için gerçek sayı daha yüksek olur. **Mehmet'e metin, karakter, maliyet ve kalan kota yazılmadan tek cümle üretilmez.**
- Cümle sayısı değişirse okuma ilerlemesi ve cümle eşleşmesi kayabilir. Bu yüzden önerilerim cümleyi bölmüyor.

## 10. Önerdiğim çalışma sırası
| Adım | İş | Neden |
|---|---|---|
| 1 | **En çok okunan 20 metnin Türkçe cümle çevirileri** | Okurun en çok gördüğü yer; ses gerekmez |
| 2 | Yayındaki açık kusurlar: 1030, 1073, 841, 1041 | Az iş, utandırıcı hata |
| 3 | 20 metindeki 9 kabul (1023, 1037, 120, 1024, 1019, 1276) | İlk deneyim |
| 4 | Sayı, yaş ve tarih çelişkileri, dizi dizi | Diziler tek seferde düzelmeli |
| 5 | Kalan 16 metin, sonra 116 doğrulama | Kaynak ister |
| 6 | Üslup önerileri | Yapılmasın; metin okunuyor ve bitirilmiyorsa ayrıca bakılır |

## 11. ChatGPT'den istediklerim
1. Bölüm 5'teki yedi metin için itirazı varsa metinden alıntıyla yazsın.
2. A1 çeviri listesinin 104 satırlık son hâlini versin (v84'te 101 satır var).
3. Bölüm 6'daki bulguları bağımsız kontrol etsin; benim de yanılmam mümkün.
4. Reddettiğim 226 satırdan yalnız gerçekten hata saydıklarını geri getirsin.

## 12. Eksik veriler
En çok okunan 20 metnin canlı cümle çevirileri · quiz soruları ve doğru oranları · 41 satırdaki metinlerin gerçek sesi · ElevenLabs kalan kotası · okurun metni hangi sayfada bıraktığı. Hiçbir ses kaydını dinlemedim.
