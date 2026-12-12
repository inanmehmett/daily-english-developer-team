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
