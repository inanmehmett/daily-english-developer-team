# İlgi Kategorisi Eşlemesi, v2 (10 Ara 2026)

Temmuz 2026 sürümünün yerini alır; eski hâli `arsiv/Ilgi Kategorisi Eslemesi (Temmuz 2026).md` içinde.
**Kaynaklar:**
- Uygulama kodu: `v2_category_labels.dart` (kategori adları), `book_list_page.dart` (Türkçe raf adları).
- Katalog listesi: `ortak/icerik_siparisi_2026-12-10_mevcut_adlar.csv`, 446 metin.
- Onboarding'deki ilgi seçimi dağılımı henüz ölçülmedi (kuyruk 55.2). Sonuç gelince §4 güncellenir.

## 1. Uygulamanın tanıdığı kategoriler (19)
Daily Life · Travel · Culture · Inspiration · Famous People · Literature · Family · Nature · Technology · Entertainment · Sports · Fantasy · Music · Survival · Legends · Drama · Mystery · Work · History

Kodda Türkçe karşılığı olup listede olmayan: **Curiosity** (Merak).

## 2. Katalog: kategori × seviye (metin sayısı)
Seviye kodu: 1 = A1, 2 = A2, 3 = B1, 4 = B2, 5 = C1, 6 = C2.

| Kategori | Toplam | A1 | A2 | B1 | B2 | C1+ | Uygulamada etiketi var mı |
|---|---|---|---|---|---|---|---|
| Culture | 78 | 13 | 15 | 33 | 16 | 1 | evet |
| Literature | 49 | 10 | 1 | 16 | 6 | 16 | evet |
| Daily Life | 46 | 13 | 27 | 5 | 1 | – | evet |
| Nature | 38 | 21 | 10 | 5 | 1 | 1 | evet |
| Mystery | 25 | 3 | 1 | 12 | 8 | 1 | evet |
| History | 24 | 1 | 5 | 8 | 7 | 3 | evet |
| Sports | 21 | 5 | 10 | 4 | 2 | – | evet |
| Travel | 19 | 2 | 9 | 5 | 2 | 1 | evet |
| Famous People | 18 | 2 | – | 7 | 6 | 3 | evet |
| Science | 15 | 3 | 2 | 8 | 2 | – | **hayır** |
| Curiosity | 14 | – | 1 | 3 | 3 | 7 | yalnız raf adı |
| Drama | 14 | – | – | 2 | 4 | 8 | evet |
| Romance | 12 | – | – | – | 12 | – | **hayır** |
| Legends | 10 | – | 2 | 6 | 2 | – | evet |
| Survival | 10 | – | – | 7 | 3 | – | evet |
| Fantasy | 10 | – | – | 10 | – | – | evet |
| Thriller | 10 | – | – | 10 | – | – | **hayır** |
| Technology | 8 | – | 4 | 1 | 2 | 1 | evet |
| Work | 8 | – | 2 | 5 | 1 | – | evet |
| Family | 7 | 1 | 2 | 3 | 1 | – | evet |
| Entertainment | 6 | – | 1 | 2 | 2 | 1 | evet |
| Inspiration | 2 | – | 2 | – | – | – | evet |
| Adventure | 2 | – | – | 1 | 1 | – | **hayır** |
| Music | 0 | – | – | – | – | – | evet (içerik yok) |

## 3. Bulgular
1. **Etiket ile katalog uyuşmuyor.** Science, Romance, Thriller ve Adventure kategorilerinde 39 metin var, ama onboarding'de seçilemiyorlar. Seçilen ilgiye göre öneri yapılırken bu metinler hiçbir ilgiye bağlanmıyor. **Karar:** ya etiket olarak açılırlar, ya en yakın etikete bağlanırlar: Science → Technology/Nature, Romance → Drama, Thriller → Mystery, Adventure → Survival. Kod ve veri işi; kuyrukta.
2. **Music etiketi boş.** Seçen okur boş rafa düşüyor. Ya içerik gelir ya etiket kalkar.
3. **A1 ve A2'de ilgi açığı büyük.** Mystery A1'de 3, Legends A1'de 0, Fantasy ve Thriller yalnız B1'de, Survival A2 altında hiç yok. Onboarding'de gizem ya da efsane seçen A1 okura verecek kısa metin neredeyse yok. **10 Ara siparişinin en önemli gerekçesi bu.**
4. **Literature'un 16 metni C1+.** Bu rafın ön sayfaya taşınmaması gerekir (v3 §6, Edebi Seçki).

## 4. Sipariş grupları ↔ kategoriler (10 Ara siparişi)
| Sipariş grubu | Kategoriler | Gizli tür |
|---|---|---|
| Günlük hayat | Daily Life, Family, Work | slice-of-life |
| Kültür ve seyahat | Culture, Travel, Famous People, History, Science* | true-story |
| Gizem ve efsane | Mystery, Legends, Literature, Drama | mystery, legend |
| Spor ve macera | Sports, Survival, Adventure*, Nature | competition, true-story |

\* Etiketi olmayan kategori, §3.1 kararına göre bağlanır.

## 5. Gizli tür alanı (değişmedi)
romantic · mystery · thriller · competition · slice-of-life · true-story · fantasy · drama. **Eklendi:** legend. Her yeni pakette META'ya `HiddenGenre` yazılır.

## 6. Üretim önceliği (10 Ara)
1. A1–A2'de gizem, efsane, spor ve macera (açık en büyük; siparişin Faz 1–2'si).
2. B2 günlük hayat (1 metin var; siparişte 4).
3. Music: karar gelene kadar üretim yok.
4. Onboarding seçim dağılımı (55.2) gelince bu sıra yeniden sıralanır.
