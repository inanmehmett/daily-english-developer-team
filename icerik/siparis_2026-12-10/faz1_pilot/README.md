# Faz 1 pilot: ilk 5 metin (yazar teslimi)

**Tarih:** 10 Aralık 2026 · **Yazar:** yazar sohbeti (Fable) · **Sipariş:** `ortak/icerik_siparisi_2026-12-10.md` (v3)
**Durum:** ekip kontrolü ve kör değerlendirme bekliyor. Uygulamaya hiçbir şey yüklenmedi.

## Metinler

| # | Dosya | Seviye | Grup · Kategori | Tür | Kelime | Yazarın kendi puanı |
|---|---|---|---|---|---|---|
| 1 | [Don't Go Into the Kitchen / Mutfağa Girme](01_daily-life-dont-go-into-the-kitchen.md) | A1 | Günlük hayat · Daily Life | kurgu, ilk durak | 148 | 4.6 |
| 2 | [Show Me Your Dinner / Akşam Ne Yedin?](02_family-show-me-your-dinner.md) | A1 | Günlük hayat · Family | kurgu | 176 | 4.4 |
| 3 | [One More Story / Bir Masal Daha](03_family-one-more-story.md) | A1 | Günlük hayat · Family | kurgu | 175 | 4.8 |
| 4 | [Who Ate My Biscuits? / Bisküvileri Kim Yedi?](04_mystery-who-ate-my-biscuits.md) | A1 | Gizem ve efsane · Mystery | küçük gizem | 192 | 4.4 |
| 5 | [The Captain's Salt / Denizin Dibinde](05_legends-the-captains-salt.md) | A1 | Gizem ve efsane · Legends | kısa efsane | 194 | 4.4 |

Tablo dosyası: `faz1_pilot.csv` (her satır bir metin, ilk sütun `Slug`; quiz ve kelime tablosu JSON sütunlarında).

Kendi puanım yalnız yön gösterir. Geçerli olan ekibin kör değerlendirmesi. En az emin olduğum iki metin 2 ve 4: ikisinde de açılış güçlü ama orta bölüm iz sürme ve koşuşturma anlatımıyla ilerliyor.

## Okunan belgeler
Motor: README, DEVIR NOTU, v3.1 Ekleri, Story Engine v3, Seviye Kartlari, Ogrenen Okur Katmani, Kurgu Disi Playbooklari, Yazim Kilavuzu, Tur Playbooklari §8 (tekil kısa metin). Sipariş v3 ve mevcut adlar listesi. Depo klonlanmadı; Mehmet'in Mac'indeki yerel kopyadan okundu (son commit `70dd810`).

## Mekanik kontrol (betikle, 5 metnin hepsinde)
- Kelime aralığı 120–200; ilk durak 150'nin altında (148).
- En uzun cümle 10 kelime.
- Türkçe çeviride paragraf ve cümle sayısı İngilizceyle birebir.
- Ad ve açıklama sınırları: İngilizce ad en çok 25 karakter, alt satır en çok 29, Türkçe ad en çok 21, açıklama en çok 118, merak cümlesi en çok 79.
- Kelime tablosundaki her kelime metinde en az 2 kez geçiyor; örnek cümleler metinden birebir.
- Quiz açıklamalarındaki alıntılar metinden birebir; boşluk doldurma sorusu kelime tablosundan.
- Parantez, simge, uzun çizgi yok; rakamlar yazıyla.

## Ekibin karar vermesi gerekenler
1. **Yazım standardı.** Ekipten bildirim gelmediği için İngiliz yazımı kullanıldı. İşaret taşıyan yalnız üç yer var: metin 2'de `Mum`, metin 4'te `biscuits`, hepsinde noktasız `Mr` / `Mrs`. Amerikan yazımı seçilirse `Mom`, `cookies` (ad: "Who Ate My Cookies?") ve `Mr.` / `Mrs.` olur. `colour`, `neighbour` gibi kelimelerden bilerek kaçınıldı.
2. **Diyalog oranı.** Seviye kartı A1 kurgu için %50–60 diyor. Tırnak içi oranı metinlerde %43, %34, %43, %23, %18. Kısa metinde açılış diyalogla, dönüş ve son görüntü anlatımla kuruldu; küçük gizem ve efsanede oran doğal olarak düşük. Kart başlangıç durağı için de bağlayıcıysa söyleyin, 2 ve 4'ü buna göre yeniden yazarım.
3. **Merak cümlesi alanı.** Yolculuktaki sıra belli olmadığı için her metnin cümlesi *o metni* tanıtacak biçimde yazıldı. Editör, sırayı kurunca bunu bir önceki durağın `NextHook` alanına koyar.
4. **Efsane.** Metin 5, Norveç halk masalı "Why the Sea Is Salt"ın yeniden anlatımı. Özgün masaldaki el değirmeni A1 için "little machine" oldu, kaptan boğulmuyor (yüzerek dönüyor). Türkçe ad ve kapak değirmeni çağrıştırıyor; kapak tarifinde değirmen görünüyor. Sorun görürseniz kapak "küçük makine"ye çevrilebilir.
5. **Konu tekrarı.** Mevcut adlar listesiyle karşılaştırıldı; aynı konu ya da ad yok. İçerikleri göremediğim için yakın olabilecek iki ad: "The Empty Chair" (A2) ve "Salt" (A2). Ad benzerliği yok ama konuya bir bakın.

## Önerilen sıra (Günlük hayat başlangıç yolculuğu)
1 → 2 → 3. İlk durak en kısa ve en az özel adlı metin; üçüncüsü geçmiş zamana geçiyor.

## Kalan iş
Faz 1'in kalan metinleri, bu 5 metin ekipten ve kör değerlendirmeden geçince yazılır (v3 §8 sipariş akışı).
