# Eylül paketi: ekibin beş kararı (+ editörün iki sorusu)

**Tarih:** 30 Kasım 2026 akşam · **Karar veren:** ekip (Mehmet kuralı: ürün kararlarını ekip verir, raporlar) · **İsteyen:** editör, `raporlar/2026-12-02_kayit_araci.md` ve `ortak/guncel_is_listesi.md` (30 Kas satırı) · **Turlar:** taslak (Paul, Steve), itiraz (Nassim, Sean), kod kontrolü (Steve).

## Kararlar
| # | Konu | Karar | Kim uygular |
|---|---|---|---|
| 1 | Owens ve Zatopek özetleri 500 karakteri aşıyor (634 / 592) | Aşağıdaki kısaltılmış hâller (432 / 435). Anlam aynı; çıkarılan: Owens'ta Berlin hükümetinin Olimpiyatları gösteriye çevirmesi, Zatopek'te ölçü aletleri listesi | editör (yapılandırma) |
| 2 | "Cities" kategorisi (4 metin, katalogda yok) | **Travel.** Dört metin de bir şehrin ya da yerin hikâyesi; canlıda Santorini, London Eye aynı rafta. Geçici "Culture" kaldırılır. Yeni kategori açılmaz | editör |
| 3 | Çakışan iki ad | **"The Wrong Key" (Quiet Trouble) → "The Sixth Key"**, Türkçe "Altıncı Anahtar". **"The Second Page" (Mill Road) → "Page Two"**, Türkçe "Mektuptaki Sayı" (son turda dil ekibi: dizideki nesne adlarıyla uyumlu; "Belediyeden Gelen Mektup" düz bulundu). Geçici "— Quiet Trouble", "— Mill Road" ekleri kalkar | editör; ad değişikliği Mehmet'in önce/sonra onayına gider (aşağıda) |
| 4 | Hangi seriler dizi olarak bağlanır | **Dizi:** The Shelter on Mill Road (8), Boat Four (8), The Bird Who Was Wrong (5), Four Who Were Too Old (5). **Dizi değil:** Where That Feeling Came From (6), It Wasn't Always Like This, Why Does That Happen, Dutch Corner, Small Wonders, ülke katalogları. Ölçüt: bölümler birbirinin devamı mı (hikâye sürüyor mu) yoksa aynı başlık altında bağımsız parçalar mı | editör (dizi başına betik) |
| 5 | Merak cümleleri (`NextHook`, paketteki 74'ü İngilizce) | **Bağımsız metinlerde boş girilir. Yalnız dizi bölümlerinde Türkçe yazılır** (dört dizide 26 bölüm; her dizinin son bölümü hariç 22). Yazan: Tomris, ayrı turda | ekip (Tomris), sonra editör |
| E1 | Paketteki 19 `IsStarterPack: true` işareti | **Hepsi hayır girer.** Başlangıç metinleri ayrı karar (bugün A1 Two Cups, A2 Eiffel, B1 Egypt); paketten gelen işaret ilk metni sessizce değiştirirdi (eski derlemede A1'in ilki "Onions Are Not Sad" olurdu) | editör |
| E2 | Parti 1 gövdeleri | Mehmet'in onayı gelince 20 metin `veri_2026-11-30_parti1/metinler_duzeltilmis.md`'deki gövdeyle değiştirilir (editörün önerisiyle aynı) | editör |

## 5. kararın gerekçesi (koddan)
- Uygulama merak cümlesini iki yerde gösteriyor:
  1. **Bitiş sahnesinde, yalnız ara sahnede** (`advanced_reader_page.dart:3044-3048`): sıradaki bölüm ya da dizi bölümü varken. Bağımsız bir metinde hiç görünmez.
  2. **Okuma yolculuğu bitiş panelinde** (`journey_finish_panel.dart:41-47`): biten metnin merak cümlesi, sıradaki durağın Türkçe açıklamasının **önüne** geçer.
- Yani İngilizce ya da başka metne göre yazılmış bir cümle, metin bir yolculuğa konduğunda sıradaki metnin açıklamasının yerine görünür. Boş bırakılırsa panel sıradaki metnin açıklamasını gösterir, ki doğrusu bu.
- Dizi dışındaki metinlere Türkçe cümle yazmak hiç görünmeyecek ya da yanlış yerde görünecek bir iş olur.

## 1. kararın metinleri (Summary, İngilizce)
**Owens (432 karakter):** The youngest of ten children of an Alabama farming family moves north to Cleveland, where a teacher mishears his initials and gives him the name the world will know. He trains before school because he works after it. In forty-five minutes in 1935 he breaks three world records and equals a fourth. A year later in Berlin he wins four Olympic gold medals. Then he comes home, and the country that cheered him does not give him a job.

**Zatopek (435 karakter):** A boy from a small Moravian town goes to work in a shoe factory at sixteen and is made to run in a race he did not want to enter. He comes second, and something in the number interests him. He becomes a soldier who runs in army boots, in snow, at night, around the same four hundred metres, until the whole world knows the face he makes when he runs. This is the life of Emil Zátopek, told through the distances written down about him.

## İtirazlar
| İtiraz | Kim | Sonuç |
|---|---|---|
| Where That Feeling Came From'u dizi yapmak "6 bölümlük seri" vaadiyle okuru bağlar | Sean | Tersine kabul: bölümler bağımsız (her biri ayrı bir duygu kelimesi); dizi yapılırsa okur sırayla okumak zorunda sanır. Dizi değil |
| Mini kitaplar dizi değil kitap (bölümlü) olarak girmeli | Steve | Açık: editörün aracı bunları ayrı metin olarak yükledi; kitap olarak yeniden yüklemek mi dizi bağlamak mı daha az iş, editör söylesin. Okura görünüşü ikisinde de "sıralı bölümler" |
| "Travel" yanlış: Köprüden Önce Vapur bir tarih metni | Nassim | Kısmen: History rafında 5 metin var, Travel'da 15; okurun ilgi seçiminde "seyahat" daha çok seçiliyor mu, veri yok. Travel kalır; veri gelince değişir |
| Merak cümlesini hiç yazmayalım | Paul | Reddedildi: dizide bölümler arası geçiş ana tutunma anı; canlıda 43 metinde var ve Türkçe |
