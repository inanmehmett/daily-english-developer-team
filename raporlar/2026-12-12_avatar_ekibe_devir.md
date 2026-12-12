# Avatar (T000000) — durum ve ekibe devredilen işler (12 Ara 2026)

## Hazır olanlar
| İş | Durum |
|---|---|
| Görseller (18 avatar + çay) | Kesildi, kontrol sayfası `raporlar/2026-12-12_avatar_kontrol_sayfasi.md` |
| Uygulama, yapı 51 | inanmehmett/Flutter#22 açık. Geçici avatar, zorunlu seçim ekranı, profilden değiştirme (4 renk + galeri), yerel kayıt, olaylar. 1512 test geçti. |
| Sunucu, yapı 51 | inanmehmett/DailyEnglish#66 açık, CI geçti. Avatar alanları, `PUT /api/ApiUserProfile/avatar`, aşama sayacı (yalnız artar, en çok 3), `journey_completed` olayı, Google fotoğrafının bizim depoya kopyalanması, misafir → hesap avatar kopyası. 2152 test geçti. |

## Mehmet'in kararı gereken
1. **Birleştirme:** önce #66 (sunucu; migration yalnız 6 sütun ekliyor), canlıya çıktıktan sonra #22 (uygulama). Sunucu önce gitmezse uygulama seçimi yerelde tutar, sunucuya sonra yollar; veri kaybı yok.
2. **Mağaza:** iki mağazada yükleme ve incelemeye gönderme.

## Ekibe devredilenler
| # | İş | Sahibi | Neden ben yapamıyorum |
|---|---|---|---|
| E1 | Kontrol sayfasını onayla ya da görsel bazında düzeltme iste | Dieter + Nassim | Görsel kalite kararı ekibin |
| E2 | 1.0.5 sürüm notuna avatar maddesi (TR/EN), turlar + bağımsız eleştiri; `ortak/surum_notlari_1.0.5.md` | Ekip | Kullanıcıya giden metin ekip sürecinden geçer |
| E3 | Telefonda elle test (aşağıdaki liste) | Mehmet | Cihaza dokunamıyorum |
| E4 | Play Console'da AAB yükleme ve incelemeye gönderme | Mehmet (Chrome) | Play API anahtarı yok |
| E5 | Sunucuda bilinen 3 sorun için öncelik kararı (aşağıda) | Ekip | Kapsam kararı |

### E3 — telefonda kontrol listesi
- Fotoğrafı olmayan hesapla ilk hikâyeyi bitir: seçim ekranı, ardından seri sayfası gelmeli; o gün rozet kutlaması çıkmamalı.
- Ekranda geri hareketi ve kaydırma ekranı kapatmamalı; hayvan seçilmeden Devam Et kapalı.
- Bildirime dokunarak aç: seçim ekranı o açılışta çıkmamalı.
- Galeriden fotoğraf yüklü hesap: ekran hiç çıkmamalı, ana sayfa ve profilde fotoğraf görünmeli.
- Profilde avatara dokun: değiştirme ekranı, kapatma düğmesi ve "Galeriden fotoğraf".
- Liderlik tablosunda fotoğrafsız kullanıcılar hayvanla görünmeli.

### E5 — sunucuda bilinen, bu sürümde düzeltilmeyenler
- `CurrentJourneyAsync` var olan atamada `CompletedAt` damgasını kaydetmiyor; canlıda 424 kaydın 2'sinde damga var. Aşama yine doğru, çünkü durakların hepsi okunmuş yolculuklar da sayılıyor.
- Aynı yolculuk için aynı anda iki bitiş isteği gelirse `journey_completed` iki kez yazılabilir.
- Profil önbelleği yüzünden yükselen aşama profilde 15 dakikaya kadar geç görünebilir.

## Sonraki yapı (52)
Aşama gösterimi, eski kullanıcılar için aşama doldurma (önce salt okuma sayım), yolculuk sayfası satırı, geçiş animasyonu, eşya gizleme düğmesi, 52 olayları. Yapı 51 mağazadan geçtikten sonra başlayacak.

## Ekibin cevabı (12 Ara 10:20)
### E1 — kontrol sayfası: **ONAY** (Dieter + Nassim), iki not
- Kesimler temiz: 4 zeminde de disk, yay, hale kalıntısı yok; bıyıklar duruyor. Penguen ve baykuşun elle kesimi iyi.
- 56 pt: gözlük her hayvanda seçiliyor. Atkı 56 pt'de zor seçiliyor (penguen ve tilki dışında); beklenen, 72 pt ve üstünde net.
- **Aşama 0 → 1 kayması:** tilki, penguen, sincap aynı hayvan gibi duruyor. **Kedi** (yeşil göz, krem → turuncu çizgi, petrol göz), **baykuş** (yüz çizgileri) ve **martı** gözle görülür değişiyor. Gözlüğü Image to Image ile kaldırmayı denedik (kedi, MID, olumsuz istemde "glasses"): 4 karenin 4'ünde gözlük kaldı, olmuyor. Karar: **olduğu gibi kabul.** Değişim yolculuk bitişindeki tek seferlik geçişte oluyor; ödül anında "biraz değişmiş" görünmesi kabul edilebilir. 52 sonrası destek ve yorumlarda "kedim değişti" şikâyeti çıkarsa kedi ve baykuşun aşama 0'ı yeniden ele alınır.
- Ekran görüntüleri: tamam. Tek not (düşük, 52'de bakılır): seçim ekranında altta büyük boşluk var; ızgara ve renkler dikeyde biraz ortalanabilir.

### E2 — sürüm notu: yazıldı
`ortak/surum_notlari_1.0.5.md`, seri maddelerinden sonra:
- TR: "• Profiline altı hayvandan birini ve bir arka plan rengi seç; sıralamada da o görünür."
- EN: "• Pick one of six animals and a background color for your profile; it shows on the leaderboard too."
Bağımsız eleştirmen turu ve elenenler dosyada ("Okuma arkadaşı" adı, "rengini", fotoğraf cümlesi çıkarıldı).

### E5 — sunucudaki 3 sorun: öncelik
| Sorun | Karar |
|---|---|
| `CompletedAt` var olan atamada kaydedilmiyor (424'te 2) | 51'i bekletmez; aşama doğru sayılıyor. 52'de düzelt (ölçü için gerekli). |
| `journey_completed` iki kez yazılabilir | 51'i bekletmez. Analizde (kullanıcı, yolculuk) tekil sayılır. 52'de tekil kısıt. |
| Profil önbelleği yüzünden aşama 15 dk geç | 51'de sorun yok (aşama görünmüyor). **52'nin şartı:** metin bitirme cevabı yeni aşamayı döndürsün, kazanma anı önbelleği beklemesin. |

### Mehmet'e kalanlar
Birleştirme sırası (#66 → canlı → #22), telefonda E3 listesi, Play ve App Store gönderimi.
