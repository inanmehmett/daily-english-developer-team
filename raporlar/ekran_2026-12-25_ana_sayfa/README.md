# Ana sayfa büyük kartı, ekran görüntüleri (Flutter #55, 25 Ara 2026)

Bu görüntüler gerçek cihazdan değil, widget test çizimlerinden. Kart gerçek bileşen; çevresindekiler şöyle:
- Kapak resmi testte ağdan inmediği için kapaklar koyu düz renkte.
- Selam satırı, alttaki raf ve alt menü sahte; yalnız yerleşimi göstermek için konuldu.
- Seri simgesindeki emoji test fontunda çizilmiyor.

Kartın boyu ana sayfadaki aynı formülle hesaplandı. 360×640'ta alttaki "Başka hikâyeler" başlığı ve kapakların üst kenarı görünüyor. Yedi durumun hiçbirinde taşma yok.

| Dosya | Durum |
|---|---|
| 1_375x667_hazir | Okunabilen durak |
| 2_360x640_hazir | Okunabilen durak, 3 düğmeli Android boyu |
| 3_360x640_buyuk_yazi | Yazı ölçeği 1,3 |
| 4_375x667_iki_satirlik_ad | Uzun Türkçe ad, iki satıra iniyor |
| 5_360x640_yarin_acilir | Günlük hak bitti: kapak kararıyor, Premium ve "Yarın hatırlat" çıkıyor |
| 6_360x640_kilitli_durak | Premium kilitli durak: kartta seviyeden ücretsiz bir hikâye var, şerit yolculukta kalıyor |
| 7_360x640_kaldigin_yerden | Yarım bırakılmış, yolculuk dışı bir hikâye: "Kaldığın yerden", düğme "Devam et" |

Mağazaya göndermeden önce gerçek iOS ve Android cihazda bütün ekranların görüntüsü ayrıca alınacak.
