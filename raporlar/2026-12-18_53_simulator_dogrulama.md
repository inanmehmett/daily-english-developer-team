# 53 doğrulaması: simülatör (18 Ara 2026, editör)

**Kapsam:** `adim2_53_prlar.md`, 3. kapı. Simülatörde yapılabilen #26 ve #29 maddeleri.
- Cihaz: iPhone 17 Pro Max simülatörü.
- Kod: `main` = `cad9b777`.
- Hesap: `sarah`.
- Test: `integration_test/build53_verify_test.dart`. Dal `test/build53-verify` yalnız yerelde.
- Görüntüler: `veri_2026-12-18_53_dogrulama/`.

## #26 Kaldığın yerden devam: GEÇTİ

Görüntü: `kesfet_raf.png`. Soldan sağa altı Keşfet ekranı:

| # | Ne yapıldı | Raf |
|---|---|---|
| 1 | Two Cups, 1. sayfa, 65 sn beklendi, çıkıldı | Two Cups %33 (1/3) |
| 2 | Two Cups, 16 pt, 2. sayfada çıkıldı | %67 (2/3) |
| 3 | Baba Yaga açılıp çıkıldı (Sarah 7 Ara'da bitirmiş) | Two Cups kaldı. Bitmiş metin rafa girmiyor, doğru |
| 4 | The Good Plates açılıp çıkıldı (bitmiş) | Two Cups kaldı, doğru |
| 5 | Two Cups, 24 pt, 3. sayfada çıkıldı | %75 (3/4) |
| 6 | Baba Yaga, 24 pt | Two Cups kaldı, doğru |

- Yazı boyutu değişince sayfa sayısı değişiyor (Two Cups 16 pt'de 3, 24 pt'de 4 sayfa); yüzde buna göre doğru.
- Eski hesapta Two Cups 1. sayfada %100 görünüp raftan düşüyordu.

**Bulgu (yeni, düzeltilmedi):**
- Okuyucu kaldığı yeri yalnız sayfa çevrilince ya da 60 saniyede bir kaydediyor (`advanced_reader_bloc.dart:576`, `_persistLastRead`). Açılışta ya da çıkışta kaydetmiyor.
- Sonuç: metni açıp 60 saniyeden önce, sayfa çevirmeden çıkan okur rafta o metni görmez.
- İlk denememde (10 sn içinde çıkış) raf hiç çıkmadı; sebep buydu.
- Ekip karar versin: çıkışta da kaydetmek küçük bir değişiklik. 53'e mi girer, sonraya mı kalır?

**Ayrıca:** Ana sayfada devam kartı yok. Bu, 16 Ara C4 kararına (kart yapılmadı) uygun.

## #29 Baba Yaga vurgu kayması: GEÇTİ

Görüntü: `baba_yaga_son_sayfa_ses.png`.
- 20 pt'de son sayfa (4/4) "In every village…" ile başlıyor ve gövdede çiziliyor.
- Sesli okuma açıkken vurgu "changes a little."dan "But the rule stays the same…"ya doğru cümleyle geçiyor. Kelime alt çizgisi de doğru kelimede.
- **Sınır:** Bu boyutta son sayfa paragraf ortasından başlamadı. Asıl hatanın koşulu ("to say it: never…" ile başlayan sayfa) bu ekranda oluşmadı. Telefonda, hatanın görüldüğü yazı boyutunda bir kez bakılmalı.

## Not
- Sunucu Sarah'yı Premium sayıyor: günlük hak isteği `premium` döndü. Durum raporunda "Premium yok" yazıyordu; mağaza görselleri için bilinmeli.
- Disk: ilk turda boş alan 222 MB'a kadar düştü. Asıl sebep swap (8 GB); simülatör ve uzun süredir açık `flutter run` belleği zorluyor. Her turdan sonra DerivedData ve build silindi; şimdi 9 GB boş.

## Telefonda kalanlar (Mehmet)
- **#27:** Günün Quizi'ni bitir; alevli kutlama çıkmalı.
- **#28:**
  - Quizden sonra profil çubuğu ve hafta noktaları güncellenmeli.
  - Hatırlatma kurup uygulamayı kapatıp aç; düğme "kuruldu" demeli.
- **#29:** Baba Yaga son sayfa, hatanın görüldüğü yazı boyutunda.
