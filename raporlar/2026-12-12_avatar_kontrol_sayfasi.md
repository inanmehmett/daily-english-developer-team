# Avatar kontrol sayfası (12 Ara 2026)

Kaynak: `raporlar/veri_2026-12-12_esya/kaynaklar.md` içindeki 19 Leonardo görseli (18 avatar + çay).
Sayfalar: `raporlar/veri_2026-12-12_avatar_kontrol/` — her hayvan için 3 aşama × 4 zemin; büyük daire 150 pt, küçük daire 56 pt (2x çözünürlük).

| Dosya | İçerik |
|---|---|
| `baykus.png` … `tilki.png` | 6 hayvan × 3 aşama × 4 zemin (şeftali, petrol, gül, krem) |
| `cay.png` | çay görseli (aşama 3 rozeti), koyu zeminde |
| `ekran_01_zorunlu_ilk_hikaye.png` | zorunlu ekran, ilk hikâye sonrası, seçim yok (Devam Et kapalı) |
| `ekran_02_zorunlu_secili.png` | zorunlu ekran, Tilki + petrol seçili |
| `ekran_03_profil.png` | profilden açılan değiştirme ekranı (kapat + galeriden fotoğraf) |

## Arka plan temizliği
- 13 görsel tek geçişte temiz çıktı (`isnet-general-use`): tilki, martı, sincap (3'er), kedi 0-1, baykuş 0-1 (GrabCut ile rötuş).
- 5 görselde model arka planı hayvandan ayıramadı: baykuş 2 ve kedi 2'de krem/şeftali disk, üç penguende turuncu yay ve penguen 1'de karın (karın rengi zeminle aynı). Bunlar hayvanın dış çizgisine göre elle çizilen çokgenle sınırlandırılıp GrabCut ile yeniden kesildi. Sonuç sayfalarda; disk ve yay kalıntısı kalmadı.
- BiRefNet denendi; bu bilgisayarda (8 GB RAM) süreç kilitlendi, sonuç alınamadı.

## Kadraj
Kare kesim, görselin ölçüsüne göre (merkez x, üst, kenar): baykuş (.50, .03, .66), kedi (.50, .15, .58), tilki (.50, .05, .64), martı (.50, .05, .62), penguen (.50, .12, .62), sincap (.50, .08, .64). Aşamalar arasındaki küçük kayma Image to Image çiziminden; kadraj her hayvanda üç aşamaya aynı uygulandı.

## Uygulamadaki dosyalar
`assets/avatars/{hayvan}_{0,1,2}.webp` + `cay.webp`, 512 px WebP, toplam 820 KB.
Aşama 1 = gözlük, aşama 2 = gözlük + atkı (görsellerde böyle), aşama 3 = aşama 2 + çay rozeti (yapı 52).
