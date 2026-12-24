# Kariyer sayfası değerlendirmesi (25 Aralık 2026) · ÖNERİ, "yap" bekliyor
**İsteyen:** Mehmet, 25 Ara 00:11. **Kaynak:** panel olayları 1–25 Aralık (salt okuma, müşteri), kod `chore/release-1.0.6-53` ve `origin/master`, 21–22 Kasım görüntüleri.

## Veri
407 kişinin 55'i (%14) sayfayı açtı, 40'ı yalnız bir kez. 106 açılışın 23'ü tek kişiden.
| Nereden | Açılış | Kişi | 5 dk içinde okumaya başlayan açılış |
|---|---|---|---|
| Rütbe kutlaması | 30 | 27 | 6 |
| Üst kart | 28 | 11 | 20 |
| Ana sayfa rütbe satırı | 21 | 14 | 12 |
| Profil | 13 | 10 | 5 |
| Bitiş ekranı | 13 | 12 | 6 |

Üst kart sayısı tek bir okurun tekrarlarından etkilenmiş olabilir.

## Bulgular
1. Sayfada okumaya götüren görünür düğme yok; yalnız rozete dokununca açılan pencerede var, o da kütüphaneye gidiyor. 21 Kasım planındaki "Sıradaki hikâye" düğmesi yapılmamış.
2. Rütbe kutlamasının düğmesi ("Yolculuğunu gör") okuru en istekli anında buraya getiriyor; 30 açılışın 6'sı okumaya döndü.
3. İki "yolculuk" var: hikâye yolculuğu ve bu sayfa. İkisi de bej tepeli kıvrımlı yol.
4. İlk iki eşik sunucu kodunda 200 ve 900 XP. 20/350/1.000 önerisi (20–21 Kas) uygulanmadı.
5. Rozetler iyi: renkli, büyüyen bitki fikri anlaşılıyor. Zayıf: soluk uzak rozetler, boş zemin, okurun avatarı yok.

## Öneri
Baştan tasarlanmaz. (a) Alttaki koyu şerit yerine "Sıradaki hikâye" düğmesi; (b) kutlamanın düğmesi doğrudan sıradaki hikâyeyi açar; (c) bayrak yerine okurun avatarı; (d) kullanıcıya "yolculuk" değil "Rütben" denir; (e) eşikler ayrı karar, sunucu işi. Ana sayfadaki üst kart kalkınca giriş profilden ve kutlamadan olur.
Ölçü: rütbe kutlamasından sonra 5 dakikada okumaya başlama (bugün 6/30).

## Yanlış Premium sözü [ÖNCE BU]
`journeyPremiumTitle` "Premium'la yolculuk iki kat hızlı" ve `journeyPremiumBody` "{normal} gün yerine ~{fast} günde": uygulama tahmini günü yalnız ikiye bölüyor (`half = eta / 2`). Sunucu kodunda (`origin/master`) Premium'a iki kat XP veren hiçbir kural bulunamadı; `XPGateway` Premium'a yalnız seri koruması için bakıyor. Premium daha çok hikâye açtığı için okur hızlanabilir, ama "iki kat" sözünün dayanağı yok. Şerit misafirde görünmüyor; Aralık'ta `levelJourney` teklifi 1 kez açılmış. **Öneri: şerit kaldırılsın.**
