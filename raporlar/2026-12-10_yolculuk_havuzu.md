# Yolculuk havuzu: viral çıtasını geçen mevcut metinler

**Tarih:** 10 Aralık 2026 · **Kaynak:** editör; 2 Aralık kör değerlendirmesi (Sonnet, `rubrik.md`) + 10 Aralık yeniden yazım değerlendirmesi
**Çıta (Mehmet, 10 Ara):** "geçer" + ortalama (kanca, merak, sahne, son, doğallık) en az 4.4 + kanca, merak, son her biri en az 4.
**Havuz koşulu:** aktif, dizi dışı, hiçbir yolculukta durak değil; kelime sınırı A1 300, A2 350, B1 450, B2 500.

## Sonuç
Katalogdaki 446 metinden bu koşulları sağlayan **16 metin** var. Grup başına 4 başlangıç + 6 köprü durağı için bu yetmez; açık `ortak/icerik_siparisi_2026-12-10.md` (v3) siparişine çevrildi. Aşağıdaki metinler sipariş adetlerinden düşüldü ve ilgili grubun başlangıç yolculuğuna yerleşecek.

| Seviye | Grup | Metin | Ad | Kelime | Ortalama | Kanca/Merak/Son |
|---|---|---|---|---|---|---|
| A1 | Kültür ve seyahat | 1128 | Boston Sold Ice to India | 223 | 4.4 | 5/4/5 | pasif, ekip yeniden yazıyor
| A1 | Spor ve macera | 956 | One Hundred | 189 | 4.4 | 4/4/5 |
| A2 | Günlük hayat | 918 | The Neighbour's Pot | 312 | 4.6 | 4/4/5 |
| A2 | Günlük hayat | 921 | I Am Good with Maps | 315 | 4.4 | 4/4/4 |
| A2 | Günlük hayat | 988 | Two More Floors | 326 | 4.4 | 4/4/5 |
| A2 | Spor ve macera | 955 | The Third Lamp | 309 | 4.6 | 4/5/5 |
| B1 | Günlük hayat | 949 | The Oven | 426 | 4.6 | 4/4/5 |
| B1 | Günlük hayat | 961 | The Frame | 390 | 4.6 | 4/5/4 |
| B1 | Günlük hayat | 962 | The Tin Teapot | 366 | 4.6 | 4/4/5 |
| B1 | Günlük hayat | 986 | My Umbrella Is Better | 437 | 4.4 | 4/4/4 |
| B1 | Spor ve macera | 989 | The Last Kilometre | 449 | 5.0 | 5/5/5 |
| B1 | Spor ve macera | 1082 | The Moon's Borrowed Light | 407 | 4.4 | 4/4/5 |
| B2 | Kültür ve seyahat | 178 | Charles Babbage: The Pioneer of Computing | 461 | 4.6 | 5/4/5 |
| B2 | Kültür ve seyahat | 1009 | Samarkand: The Prince Who Counted the Stars | 478 | 4.4 | 5/4/5 |
| B2 | Kültür ve seyahat | 175 | Stephen Hawking: Given Two Years to Live | 466 | 4.6 | 5/4/5 |
| B2 | Gizem ve efsane | 957 | The Platform | 485 | 4.8 | 5/4/5 |

## Mevcut başlangıç durakları çıtaya göre
Bugünkü 12 başlangıç durağından yalnız B1'e yeni giren ikisi (960, 148) çıtayı geçiyor. Diğerleri "geçer" ama ortalaması 3.6–4.2; A1'in ilk durağı 124 (First Ramadan in London) 2.2 ile en zayıfı. Başlangıç yolculukları grup bazlı yeni yolculuklar gelince yeniden kurulacak; o zamana kadar dokunulmadı.

## Uygulama için gereken (editör işi, sipariş gelince)
- Grup başına yolculuk: `Journeys.Interest` bugün tek kategori adı tutuyor; dört grubun birden çok kategoriyi kapsaması için eşleşme grup listesine çevrilmeli (`JourneyService.StarterJourneyAsync`).
- Köprü: başlangıç → köprü → dizi zinciri `NextJourneySlug` ile veri olarak kurulabilir.
- B2 okur bugün B1 yolculuğuna düşüyor (`AssignedLevel`); B2 yolculuğu gelince eşleme B2'ye açılmalı.
