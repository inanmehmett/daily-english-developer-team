# Canlı bilgi metinlerinde doğruluk taraması (11 Ara 2026, editör; salt okuma)

**Kapsam:** sesi olan 88 aktif bilgi metni. Sonnet ilk taramayı yaptı (`metin-degerlendirme/yeniden/rubrik_dogruluk.md`); işaretlenen her iddiayı Opus ayrıca doğruladı ("hata", "küçük", "yanlış alarm").

## Sonuç
- Sonnet 87 metinde 550 işaret koydu. Opus bunların **186**'sını "hata" saydı (71 metin); 361'i "küçük" (öğrenen metni için kabul edilebilir sadeleştirme), 3'ü yanlış alarm.
- Okur sayısı düşük: 71 metnin yalnız 4'ünü 20'den çok müşteri başlattı. Üçü başlangıç yolculuğu durağı (1023, 120, 1037).
- Ses: 61 metin Google (chirp), 10 metin ElevenLabs.
- **Doğrulayıcı da yanılabilir.** Örnek: 1056'da "Olimpiyatlarda yarışmış" iddiasını Opus "kayıt yok" diye işaretledi; birçok yayın Prosperi'yi "eski olimpik pentatloncu" olarak anıyor. Düzeltmeden önce her "hata" bir kez daha kaynakla kontrol edilmeli.

## Okuru en çok olan dört metin

### 1023 · Rabbit Island (134 başlatan müşteri)
- "For thirty years, it had no name at all." — Ada hiçbir zaman adsız kalmadı, yalnızca haritalardan çıkarıldı. Gizlilik 1929–1945 arasında, yaklaşık 16 yıl sürdü; otuz yıl uydurma bir rakam. **Öneri:** "For about fifteen years, it was a secret."
- "The factory was closed and the buildings were left standing." — Savaştan sonra tesislerin çoğu yakıldı ya da yıkıldı. Bugün yalnızca bazı yapılar (ör. elektrik santrali, depo kalıntıları) ayakta. **Öneri:** "The factory was closed, and some of its buildings were left standing."
- "not to feed them bread or vegetables, which make them ill" — Ekmek ve atıştırmalıklar zararlıdır, ancak sebzeler (lahana, havuç vb.) adada yaygın ve uygun yiyeceklerdir. Metin sebzelerin tavşanları hasta ettiği gibi yanlış bir bilgi veriyor. **Öneri:** "not to feed them bread or snacks, which make them ill"

### 120 · Why Penguins Can't Fly (101 başlatan müşteri)
- "A penguin swims faster than any flying bird can swim — around 10 to 15 kilometres per hour for long distances, with short bursts much faster." — Ölçümlerde penguenlerin uzun mesafedeki olağan yüzme hızı yaklaşık 1,5–2,5 m/s, yani saatte 6–9 km civarında. 10–15 km/sa, gerçek bir ölçüm gibi sunulan abartılı bir rakam. **Öneri:** "A penguin swims faster than any flying bird can swim — around 6 to 9 kilometres per hour for long distances, with short bursts much faster."
- "In Antarctic water, the flying bird dies in minutes." — Antarktika karabatağı ve petreller gibi uçabilen kuşlar Antarktika sularında yüzer ve dalar; dakikalar içinde ölmezler. Okur yanlış bir genelleme öğrenir. **Öneri:** "Few flying birds can hunt this deep in Antarctic water. The penguin is at home."

### 1037 · The Tower Paris Wanted Gone (72 başlatan müşteri)
- "Nobody wanted it to stay forever." — Yanlış bir genelleme. Gustave Eiffel kulenin kalmasını açıkça istedi ve kulenin yıkılmaması için bilimsel kullanımını destekledi. 1889'da kule halk arasında da çok sevildi. Plan geçiciydi ama 'kimse istemiyordu' ifadesi okuyucuya yanlış bilgi verir. **Öneri:** "The tower was not meant to stay forever."

### 1024 · The Village That Whistles (53 başlatan müşteri)
- "The brain treats the whistles as speech and as music at the same time." — Güntürkün ve ark. (2015) yalnızca iki yarıkürenin de neredeyse eşit katıldığını gösterdi. Beynin ıslığı müzik olarak işlediği bulunmadı; bu, çalışmaya atfedilen bir abartı. **Öneri:** "The brain uses both sides almost equally to understand the whistles."

## Bütün metinler (okur sayısına göre)

| Metin | Başlık | Ses | Başlatan müşteri | Yolculuk | Hata |
|---|---|---|---|---|---|
| 1023 | Rabbit Island | eleven | 134 | durak | 3 |
| 120 | Why Penguins Can't Fly | eleven | 101 | durak | 2 |
| 1037 | The Tower Paris Wanted Gone | eleven | 72 | durak | 1 |
| 1024 | The Village That Whistles | chirp | 53 |  | 1 |
| 1019 | The Note That Opened Berlin | eleven | 16 |  | 3 |
| 161 | Famous People's First Jobs | eleven | 12 |  | 2 |
| 1059 | Eleven Days in the Amazon | eleven | 11 |  | 2 |
| 1088 | The Slowest Express in the World | chirp | 10 |  | 2 |
| 1089 | The Train with No Driver | chirp | 6 |  | 2 |
| 991 | Rome Under Rome | chirp | 5 |  | 1 |
| 992 | The Trevi Fountain | chirp | 3 |  | 1 |
| 1124 | Ketchup Had No Tomatoes | eleven | 2 |  | 2 |
| 996 | Athens Voted on Everything | chirp | 1 |  | 4 |
| 1126 | England Rented Its Pineapples | eleven | 1 |  | 2 |
| 1215 | Snow Monkeys | eleven | 1 |  | 4 |
| 1062 | Twice Left for Dead | chirp | 1 |  | 3 |
| 994 | Alexandria's Lost Library | chirp | 1 |  | 1 |
| 1086 | Electric Taxis of 1899 | chirp | 1 |  | 3 |
| 1008 | Petra: Carved from a Cliff | chirp | 1 |  | 3 |
| 1087 | The British Museum's Tax Paper | chirp | 1 |  | 1 |
| 876 | Why Do Onions Make You Cry? | chirp | 0 |  | 4 |
| 175 | Hawking: Two Years to Live | chirp | 0 |  | 1 |
| 1067 | The See-Through Umbrella | chirp | 0 |  | 2 |
| 990 | The World Built Rome | chirp | 0 |  | 3 |
| 178 | Charles Babbage: The Pioneer of Computing | chirp | 0 |  | 9 |
| 1066 | The Night India Lights Up | chirp | 0 |  | 4 |
| 1011 | Timbuktu: Salt, Gold and Books | chirp | 0 |  | 4 |
| 1007 | London: The Fire of 1666 | chirp | 0 |  | 5 |
| 877 | Why Do Planes Leave White Lines? | chirp | 0 |  | 2 |
| 1061 | The Seamstress of Wrangel Island | chirp | 0 |  | 1 |
| 997 | Baghdad and the Algorithm | chirp | 0 |  | 1 |
| 1020 | The Third Signature | chirp | 0 |  | 4 |
| 1149 | This Frog Freezes Every Winter | eleven | 0 |  | 1 |
| 153 | After Harry Potter | chirp | 0 |  | 2 |
| 1082 | The Moon's Borrowed Light | chirp | 0 |  | 4 |
| 1000 | The Street Called Straight | chirp | 0 |  | 5 |
| 1016 | The Siberian Blast of 1908 | chirp | 0 |  | 2 |
| 1017 | Krakatoa: The Loudest Sound | chirp | 0 |  | 3 |
| 1056 | Nine Days in the Sahara | chirp | 0 |  | 1 |
| 1001 | The Bankers of Florence | chirp | 0 |  | 5 |
| 871 | Why Does Bread Go Stale? | chirp | 0 |  | 4 |
| 1021 | Gutenberg's Metal Letters | chirp | 0 |  | 1 |
| 1060 | Shackleton and the Endurance | chirp | 0 |  | 2 |
| 1018 | The Solar Storm of 1859 | chirp | 0 |  | 1 |
| 995 | Angkor Under the Jungle | chirp | 0 |  | 1 |
| 1034 | A Tea Between Two Continents | chirp | 0 |  | 2 |
| 1014 | Vienna: Music Was a Job | chirp | 0 |  | 2 |
| 1055 | 41 Days After the Hurricane | chirp | 0 |  | 3 |
| 1002 | The Walls of Great Zimbabwe | chirp | 0 |  | 5 |
| 999 | Cusco Built Without Cement | chirp | 0 |  | 2 |
| 872 | Why Can't You Tickle Yourself? | chirp | 0 |  | 3 |
| 873 | Why Do Exit Doors Open Out? | chirp | 0 |  | 6 |
| 998 | Cairo Ate a Pyramid | chirp | 0 |  | 2 |
| 1015 | Xi'an: The Army Under the Field | chirp | 0 |  | 1 |
| 1074 | The Night Dylan Was Booed | chirp | 0 |  | 1 |
| 1058 | The Air Bubble | chirp | 0 |  | 2 |
| 1012 | Varanasi: Three Thousand Years | chirp | 0 |  | 1 |
| 1004 | Jerusalem: The City Everyone Wanted | chirp | 0 |  | 3 |
| 874 | Why Are Mirrors Slightly Green? | chirp | 0 |  | 1 |
| 878 | Why Do Roads Have Lines Across Them? | chirp | 0 |  | 7 |
| 1064 | When Sushi Was Street Food | chirp | 0 |  | 1 |
| 879 | Why Do Steel Ships Float? | chirp | 0 |  | 3 |
| 1033 | Words Shakespeare Made Up | chirp | 0 |  | 1 |
| 1072 | The Year They Bought Nothing | chirp | 0 |  | 4 |
| 1009 | Samarkand: Ulugh Beg's Stars | chirp | 0 |  | 3 |
| 1048 | The Bell Witch | chirp | 0 |  | 3 |
| 1068 | The Village with 45 Bins | chirp | 0 |  | 1 |
| 176 | Henry Ford's Five-Dollar Day | chirp | 0 |  | 6 |
| 875 | Why Do Photos Turn Orange? | chirp | 0 |  | 4 |
| 1005 | Kyoto: On the Target List | chirp | 0 |  | 2 |
| 1013 | Venice: Standing on a Forest | chirp | 0 |  | 2 |

## Ek: bütün "hata" kararları

### 1023 · Rabbit Island
- "For thirty years, it had no name at all." — Ada hiçbir zaman adsız kalmadı, yalnızca haritalardan çıkarıldı. Gizlilik 1929–1945 arasında, yaklaşık 16 yıl sürdü; otuz yıl uydurma bir rakam. **Öneri:** "For about fifteen years, it was a secret."
- "The factory was closed and the buildings were left standing." — Savaştan sonra tesislerin çoğu yakıldı ya da yıkıldı. Bugün yalnızca bazı yapılar (ör. elektrik santrali, depo kalıntıları) ayakta. **Öneri:** "The factory was closed, and some of its buildings were left standing."
- "not to feed them bread or vegetables, which make them ill" — Ekmek ve atıştırmalıklar zararlıdır, ancak sebzeler (lahana, havuç vb.) adada yaygın ve uygun yiyeceklerdir. Metin sebzelerin tavşanları hasta ettiği gibi yanlış bir bilgi veriyor. **Öneri:** "not to feed them bread or snacks, which make them ill"

### 120 · Why Penguins Can't Fly
- "A penguin swims faster than any flying bird can swim — around 10 to 15 kilometres per hour for long distances, with short bursts much faster." — Ölçümlerde penguenlerin uzun mesafedeki olağan yüzme hızı yaklaşık 1,5–2,5 m/s, yani saatte 6–9 km civarında. 10–15 km/sa, gerçek bir ölçüm gibi sunulan abartılı bir rakam. **Öneri:** "A penguin swims faster than any flying bird can swim — around 6 to 9 kilometres per hour for long distances, with short bursts much faster."
- "In Antarctic water, the flying bird dies in minutes." — Antarktika karabatağı ve petreller gibi uçabilen kuşlar Antarktika sularında yüzer ve dalar; dakikalar içinde ölmezler. Okur yanlış bir genelleme öğrenir. **Öneri:** "Few flying birds can hunt this deep in Antarctic water. The penguin is at home."

### 1037 · The Tower Paris Wanted Gone
- "Nobody wanted it to stay forever." — Yanlış bir genelleme. Gustave Eiffel kulenin kalmasını açıkça istedi ve kulenin yıkılmaması için bilimsel kullanımını destekledi. 1889'da kule halk arasında da çok sevildi. Plan geçiciydi ama 'kimse istemiyordu' ifadesi okuyucuya yanlış bilgi verir. **Öneri:** "The tower was not meant to stay forever."

### 1024 · The Village That Whistles
- "The brain treats the whistles as speech and as music at the same time." — Güntürkün ve ark. (2015) yalnızca iki yarıkürenin de neredeyse eşit katıldığını gösterdi. Beynin ıslığı müzik olarak işlediği bulunmadı; bu, çalışmaya atfedilen bir abartı. **Öneri:** "The brain uses both sides almost equally to understand the whistles."

### 1019 · The Note That Opened Berlin
- "Schabowski later said plainly that the announcement had been a mistake in its timing." — Schabowski'nin böyle bir açıklaması belgelenmemiş. Bilinen ifadesi, notta ertesi güne kadar ambargo olduğundan haberi olmadığıdır. **Öneri:** "Schabowski later said he had not been told that the rules were meant to start the next day."
- "Jäger returned to work the next day and was pensioned off when the border service ended, and for years he was known mostly as the man who had disobeyed." — Jäger emekli edilmedi. Sınır teşkilatı kapanınca işini kaybetti, sonra taksi şoförlüğü yaptı ve gazete bayisi işletti. Uzun yıllar pek tanınmadı, ancak 2000'lerden sonra bilinir oldu. **Öneri:** "Jäger returned to work the next day. When the border service ended, he lost his job and later drove a taxi and ran a newspaper stand; for years, few people knew his name."
- "The document that opened it was never actually meant to be read aloud." — Not, Schabowski'ye duyurulmak üzere verilmişti. Asıl sorun, kuralların ertesi sabah yürürlüğe girecek olması ve o gece başlamamasıydı. **Öneri:** "The rules that opened it were never actually meant to start that night."

### 161 · Famous People's First Jobs
- "He has said the bouncer job taught him how to deal with people — a skill, he noted, that turned out to be useful in his later work." — 2013'te Roma'daki bir kilise ziyaretinde Francis fedailik yaptığını söyledi. Ancak insanları kiliseye geri kazanmayı edebiyat ve psikoloji öğretmenliğine bağladı, fedailiğe değil. Ayrıca 2025'te öldüğü için 'has said' de uygun değil. **Öneri:** "He later talked openly about the bouncer job, but he said that teaching literature and psychology helped him most in his later work."
- "all three men tell the stories themselves, every time with a smile" — Papa Francis 21 Nisan 2025'te öldü, bu yüzden geniş zaman yanlış. 'Her seferinde gülümseyerek' ifadesi de belgelenemez bir genelleme. **Öneri:** "all three men told these stories themselves, often with a smile"

### 1059 · Eleven Days in the Amazon
- "she had grown up at Panguana, a research station her family ran deep inside the same rainforest" — Juliane çocukluğunu Lima'da geçirdi. Panguana'da yalnızca ergenliğinde, yaklaşık bir buçuk yıl yaşadı. Okur, onun istasyonda büyüdüğünü yanlış öğrenir. **Öneri:** "she had spent part of her teenage years at Panguana, a research station her family ran deep inside the same rainforest"
- "today she directs Panguana, the research station where she grew up" — Panguana'yı yönettiği doğru, ancak orada büyümedi; yalnızca ergenliğinde bir süre yaşadı. **Öneri:** "today she directs Panguana, the research station where she lived as a teenager"

### 1088 · The Slowest Express in the World
- "It leans to one side, like the train on a mountain curve. It is a joke about the ride" — Eğri saplı bardak virajlarla değil, hattın dik yokuşlarıyla ilişkilendirilir. Bardak, eğimde içecek dökülmesin diye tasarlanmış olarak anlatılır. Metin okura yanlış bir bağlantı öğretiyor. **Öneri:** "It leans to one side, like the train on a steep mountain slope. It is a fun souvenir, but there is a real idea behind it"
- "on the steepest parts of the line, a normal glass really does look like it is standing at an angle" — Normal bardak masa ve vagonla birlikte eğilir, bu yüzden yolcuya düz görünür. Eğik görünen, bardağın içindeki içeceğin yüzeyidir. Cümle fiziksel olarak yanlış bir bilgi veriyor. **Öneri:** "on the steepest parts of the line, the wine in a normal glass really does look like it is standing at an angle"

### 1089 · The Train with No Driver
- "in its first five months, the line carried four million people" — 1900 sonuna kadar taşınan yolcu sayısı dört milyonun çok üzerindedir (yaklaşık 15-17 milyon). Belirli ve yanlış bir sayı veriliyor. **Öneri:** "in its first five months, the line carried millions of people"
- "One of them, Porte des Lilas, has a second life: it is rented as a film set" — Porte des Lilas, 3bis ve 11. hatlarda açık ve işlek bir istasyondur. Film seti olarak kiralanan, yalnızca kullanılmayan eski peronudur (Porte des Lilas – Cinéma). Okur istasyonun tamamen kapalı olduğunu öğrenir. **Öneri:** "One of them, an old unused platform at Porte des Lilas station, has a second life: it is rented as a film set"

### 991 · Rome Under Rome
- "The letters SPQR, the signature of the ancient Senate" — SPQR 'Senatus Populusque Romanus', yani 'Roma Senatosu ve Halkı' demektir. Yalnızca Senato'nun değil, Roma devletinin imzasıdır. Okur yanlış bir anlam öğrenir. **Öneri:** "The letters SPQR, the signature of the ancient Senate and People of Rome"

### 992 · The Trevi Fountain
- "It brings free mountain water into the city." — Aqua Virgo'nun kaynakları Salone'de, Roma'nın doğusunda alçak bir arazide. Su dağlardan gelmiyor; okur yanlış bilgi öğrenir. **Öneri:** "It brings free spring water into the city."

### 1124 · Ketchup Had No Tomatoes
- "But they had no salty little fish." — İngiltere'de tuzlanmış hamsi (ançüez) vardı ve yaygın olarak kullanılıyordu. 18. yüzyıl İngiliz ketçap tariflerinin bir kısmında hamsi geçer. Okur yanlış bir bilgi öğrenir. **Öneri:** "But they could not make the same fish sauce."
- "For a hundred years, English ketchup was mushroom sauce." — Mantar ketçabı en yaygın türdü ama tek tür değildi; ceviz ve hamsili ketçaplar da yaygındı. Cümle, hemen öncesindeki 'her mutfak farklı ketçap yaptı' ifadesiyle de çelişiyor. **Öneri:** "For a hundred years, most English ketchup was mushroom sauce."

### 996 · Athens Voted on Everything
- "All of them are Greek, and all of them grew up in one city." — Yunan felsefesi Milet'te (İyonya), matematik ise İyonya, Güney İtalya ve İskenderiye'de doğup gelişti. Okur bunların hepsinin Atina'da doğduğunu sanır. **Öneri:** "All of them are Greek, and many of them grew up in one city."
- "Athens invented the vote — and then used it for everything." — Oylama Atina'dan önce de vardı (ör. Sparta meclisi, daha eski Yunan meclisleri). Ayrıca Atina'da birçok görevli oyla değil kurayla seçilirdi. **Öneri:** "Athens built a whole city around the vote — and used it for almost everything."
- "the city voted for the winners" — Kazananları tüm kent oylamazdı. Kurayla seçilen on hakem oy verir, bu oyların bir kısmı kurayla sayılırdı. **Öneri:** "and a small group of judges, chosen by lot, voted for the winners"
- "the inventor of the vote used it to sentence its wisest man to death" — Atina oylamayı icat etmedi. Bu ifade aynı yanlış olguyu tekrarlıyor. **Öneri:** "the city of the vote used it to sentence its wisest man to death"

### 1126 · England Rented Its Pineapples
- "Families paid for one and put it on the table. They did not eat it." — Zenginler ananası gösteriş için sergilediği gibi yiyordu da; seralarda yetiştirilen ananaslar tatlı olarak sofraya gelip yeniyordu. 'Yemediler' genellemesi okura yanlış bilgi veriyor. **Öneri:** "Families paid a lot for one and put it on the table. Often they showed it to visitors before they ate it."
- "Nobody ate it." — Kiralama anlatısında bile meyve en sonunda satılıp yeniyordu. 'Kimse yemedi' ifadesi desteksiz ve yanıltıcı. **Öneri:** "In the end, the shop sold it, and someone ate it."

### 1215 · Snow Monkeys
- "No other monkeys in the world do this." — Yanlış. Hakodate Tropik Botanik Bahçesi'ndeki Japon makakları da kışın kaplıca suyunda yıkanır. Okur yanlış bir bilgi öğrenir. **Öneri:** "Very few monkeys in the world do this."
- "The next day, a few more got in." — Uydurma ve yanlış bir zamanlama. Davranış yıllar içinde, önce yavrular ve genç maymunlar arasında yavaşça yayıldı. Ertesi gün başkalarının girdiğine dair bir kayıt yok. **Öneri:** "Later, a few more got in."
- "A few winters later, the whole group used the hot water. They sat in it every cold day." — Grubun tamamı suya girmez. Banyo yapanlar çoğunlukla dişiler ve yavrulardır. Yetişkin erkekler nadiren girer. **Öneri:** "A few winters later, many monkeys in the group used the hot water. They sat in it on cold days."
- "They stay in the forest until the snow comes back." — Maymunlar yazın da parka ve havuzun çevresine gelir. Sadece suya pek girmezler. Park yıl boyu açıktır ve maymunlar orada görülür. **Öneri:** "They come to the pool, but they stay out of the water until the snow comes back."

### 1062 · Twice Left for Dead
- "Weathers had undergone eye surgery years earlier, and at high altitude the surgery came undone" — Radyal keratotomi yaklaşık 18 ay önce yapılmıştı. Ameliyat bozulmadı. Düşük hava basıncı korneanın şeklini geçici olarak değiştirdi. **Öneri:** "Weathers had undergone eye surgery a year and a half earlier, and at high altitude the low air pressure changed the shape of his eyes"
- "he died high on the mountain that night." — Rob Hall o geceyi sağ atlattı. 11 Mayıs akşamı telsizle eşiyle konuştu ve ondan sonra öldü. **Öneri:** "he died high on the mountain a day later."
- "Weathers later said his last clear image was of his wife and children standing in front of him." — Weathers aile görüntüsünü 'son net anı' olarak anlatmadı. Bu görüntüyü komadan uyanıp ayağa kalkmasını sağlayan bir hayal olarak anlattı. **Öneri:** "Weathers later said he suddenly saw a clear image of his wife and children in front of him, and it made him get up."

### 994 · Alexandria's Lost Library
- "His golden coffin was buried there, and Roman emperors travelled to see it." — Strabon'a göre altın tabut MÖ 1. yüzyılın başında bir Ptolemaios kralı tarafından eritildi ve yerine cam ya da kaymaktaşı bir tabut kondu. Augustus ve sonraki imparatorlar altın tabutu değil, mezarı gördü. **Öneri:** "His body was buried there, and Roman emperors travelled to see his tomb."

### 1086 · Electric Taxis of 1899
- "a Belgian bullet-shaped machine that did it in 1899" — La Jamais Contente Fransa'da yapıldı ve rekor Fransa'da (Achères) kırıldı. Belçikalı olan araç değil, onu tasarlayıp süren Camille Jenatzy'ydi. Okur aracın Belçika yapımı olduğunu sanır. **Öneri:** "a bullet-shaped machine, driven by a Belgian, that did it in 1899"
- "In Norway, close to nine out of ten new cars sold today are electric." — Bu oran 2024 verisi (yaklaşık %89). 2025'te yaklaşık %96'ya çıktı. Metin 'today' dediği için okur güncel olmayan bir bilgi öğrenir. **Öneri:** "In Norway, almost all new cars sold today are electric."
- "The newest idea on the road is 125 years old." — Metnin kendi tarihi 1899'dan bugüne (2026) 127 yıl geçti; New York'taki elektrikli taksiler 1897'de başladı. Kesin sayı metnin kendi içinde de tutarsız. **Öneri:** "The newest idea on the road is more than 125 years old."

### 1008 · Petra: Carved from a Cliff
- "Almost nothing here was built. It was carved, from the top down, into the mountain itself." — Petra'da taşla inşa edilmiş pek çok yapı vardı: Qasr al-Bint, Büyük Tapınak, sütunlu cadde, evler, kiliseler. Yalnızca kaya cepheleri oymadır; 'neredeyse hiçbir şey inşa edilmedi' okura yanlış bilgi verir. **Öneri:** "Its most famous monuments were not built. They were carved, from the top down, into the mountain itself."
- "By the Middle Ages, the city was empty except for local Bedouin families who lived among the tombs and knew the site well. Europe forgot it entirely." — 12. yüzyılda Haçlılar Petra'da al-Wu'ayra ve al-Habis kalelerini kurdu. Orta Çağ'da bölgede Avrupalılar da vardı; Avrupa Petra'yı ancak Haçlılar ayrıldıktan sonra unuttu. **Öneri:** "By the late Middle Ages, the city was empty except for local Bedouin families who lived among the tombs and knew the site well. Crusaders built small forts there in the 1100s, but after they left, Europe forgot it entirely."
- "an enormous platform, the size of a football pitch" — Platform yaklaşık 56 x 49 metredir. Bu, bir futbol sahasının (yaklaşık 105 x 68 m) yarısından küçüktür. Haberlerde olimpik yüzme havuzuyla karşılaştırılmıştır. **Öneri:** "an enormous platform, bigger than an Olympic swimming pool"

### 1087 · The British Museum's Tax Paper
- "the language of the pharaohs had fallen silent" — Unutulan şey dil değil, hiyeroglif yazısının okunuşuydu. Mısır dili Kıpti dili olarak yüzyıllarca yaşadı ve hâlâ ayinlerde kullanılıyor. Champollion şifreyi çözerken Kıpticeden yararlandı. Cümle okura dilin tamamen öldüğünü öğretiyor. **Öneri:** "the writing of the pharaohs had fallen silent"

### 876 · Why Do Onions Make You Cry?
- "Before that, chemists had a good half-answer: they knew the gas that reaches your eyes, and they knew what the onion was made of, but the two lists did not match. Something in the onion had to be building the gas at the moment of cutting, and nobody had caught it." — 2002'den önce bilim insanları eksik bir parça aramıyordu. Alliinazın oluşturduğu ara maddenin gaza kendiliğinden dönüştüğünü düşünüyorlardı. Uyuşmayan listeler ve aranan parça anlatısı uydurma. **Öneri:** "Before that, chemists thought they had the full answer: they believed the gas simply formed by itself after the onion was cut. They were wrong."
- "The Japanese team found the tool: an enzyme, sitting in the onion, doing nothing at all until the cells are torn open." — 2002'de bulunan, ikinci bir enzim olan gözyaşı faktörü sentazıdır. Metin onu, sonraki paragrafta ayrı odada tutulan ve 1940'lardan beri bilinen alliinazla aynı enzimmiş gibi sunuyor. Okur alliinazın 2002'de bulunduğunu öğrenir. **Öneri:** "The Japanese team found a second enzyme, a tool that turns a broken onion compound into the gas. Nobody had known it was there."
- "it reaches the wet surface of your eye, and it becomes a mild acid on contact." — Gözde asit (sülfürik asit) oluştuğu yaygın bir efsanedir. Gaz, gözdeki sinir uçlarını (TRPA1) doğrudan uyarır. **Öneri:** "it reaches the wet surface of your eye, and it sets off the small nerves there, which sting."
- "It floods the area with water to dilute and wash away the acid, which is what tears are for." — Yıkanan bir asit yoktur. Gözyaşı tahriş eden gazı seyreltip yıkar. Refleks gözyaşı için 'işe yarar' ifadesi kabul edilebilir. **Öneri:** "It floods the area with water to dilute and wash away the gas, which is what these tears are for."

### 175 · Hawking: Two Years to Live
- "A few years ago, an episode of The Simpsons was described as" — Hawking'in rol aldığı 'They Saved Lisa's Brain' bölümü 1999'da yayımlandı. 'A few years ago' ifadesi okura bölümün yakın zamanda çıktığı izlenimini veriyor; oysa bölüm yaklaşık 27 yıllık. **Öneri:** "In 1999, an episode of The Simpsons was described as"

### 1067 · The See-Through Umbrella
- "more than one for almost every person in the country" — Nüfus yaklaşık 123-124 milyon. 120-130 milyon şemsiye kişi başına yaklaşık bir tane eder, 'birden fazla' demek verilen sayılarla çelişiyor. **Öneri:** "about one for every person in the country"
- "umbrellas are the number one lost item" — Tokyo Emniyeti'nin son yıllardaki istatistiklerinde ilk sırada kimlik ve kart gibi belgeler var. Şemsiyeler yılda yaklaşık 300 bin adetle en çok kaybedilen eşyalar arasında ama birinci değil. **Öneri:** "umbrellas are one of the most common lost items"

### 990 · The World Built Rome
- "Roman traffic circles it all day" — Piazza del Popolo 1998'den beri büyük ölçüde yayalara ayrılmıştır; dikilitaşın etrafında artık araç trafiği dönmez. **Öneri:** "Tourists walk around it all day"
- "Rome's early kings came from Etruria, a richer civilization to the north." — Geleneğe göre ilk krallar (Romulus, Numa, Tullus, Ancus) Latin ve Sabin kökenliydi. Yalnızca son üç kral Etrüsk'tü. Metin tüm ilk kralların Etrüsk olduğunu öğretiyor ve Romulus anlatısıyla da çelişiyor. **Öneri:** "Rome's later kings came from Etruria, a richer civilization to the north."
- "visitors can still walk kilometres of them" — Yeraltı mezarları kilometrelerce uzanır, ancak rehberli turlarda ziyaretçiler yalnızca birkaç yüz metrelik küçük bir bölümü gezebilir. **Öneri:** "visitors can still walk through some of them"

### 178 · Charles Babbage: The Pioneer of Computing
- "In 1991, engineers at the Science Museum in London finished building a machine from someone else's plans. It was three metres long, made of eight thousand bronze and steel parts" — 1991'de yalnızca hesaplama bölümü tamamlandı ve yaklaşık 4.000 parçaydı. 8.000 parça, 2002'de bitirilen yazıcıyla birlikte tüm makineyi kapsar. Parçalar arasında dökme demir de vardır. **Öneri:** "It was three metres long, made of about four thousand bronze, iron and steel parts"
- "Their author, Charles Babbage, had died believing the machine would never exist" — Belgeler tersini gösteriyor: Babbage, ileride birinin böyle bir makine yapıp kendisini haklı çıkaracağına güvendiğini yazmıştır. **Öneri:** "Their author, Charles Babbage, had died without ever seeing the machine built"
- "The complete machine defeated the workshop technology of the era; the project collapsed" — Proje, mühendis Joseph Clement ile anlaşmazlık, maliyet ve finansman sorunları yüzünden durdu. Teknolojinin yetersizliği iddiası, Science Museum'un çalışmasının çürüttüğü yaygın bir efsanedir. **Öneri:** "A quarrel with his engineer and arguments about money stopped the work; the project collapsed"
- "Then Babbage did something stranger: he stopped improving the calculator and designed a computer." — Babbage 1847-1849'da hesap makinesine dönüp Fark Makinesi No. 2'yi tasarladı. 1991'de yapılan makine de bu tasarımdır. **Öneri:** "Then Babbage did something stranger: he put the calculator aside and designed a computer."
- "None of it could be built." — Makine tamamlanmadı ama deneme parçaları yapıldı. İnşa edilmesinin imkânsız olduğu da kanıtlanmış değil. Metnin kendi sonucuyla da çelişiyor. **Öneri:** "None of it was ever finished."
- "Victorian workshops could not cut metal precisely enough" — Science Museum, dönemin ulaşabildiği hassasiyetin yeterli olduğunu gösterdi. Asıl engel para ve organizasyondu. **Öneri:** "and no one would pay to build it"
- "Babbage died in 1871, out of money and out of patience" — Babbage büyük bir miras almıştı. Kendi parasının bir kısmını harcadı ama yoksul ölmedi. **Öneri:** "Babbage died in 1871, disappointed and out of patience"
- "the design was flawless; only the century was wrong" — Yapım sırasında çizimlerde hatalar bulundu ve düzeltilmeleri gerekti. Tasarım temelde sağlamdı ama kusursuz değildi. **Öneri:** "the design worked; only the century was wrong"
- "One of the two machines ever built now stands in California, in a museum surrounded by the descendants of his idea — a hall of computers, every one of them a mill and a store." — İkinci kopya, Computer History Museum'da 2008-2016 arasında ödünç olarak sergilendi, sonra sahibi Nathan Myhrvold'a geri döndü. **Öneri:** "The second machine ever built spent eight years in California, in a museum surrounded by the descendants of his idea — a hall of computers, every one of them a mill and a store."

### 1066 · The Night India Lights Up
- "Astronauts who pass over India on one particular night of the year report the same thing: the country is brighter than usual. Cities shine harder, and thin lines of light appear where villages usually sit in the dark." — Astronotların her Diwali'de bunu bildirdiğine dair belgelenmiş bir kayıt yok. Ünlü 'uzaydan Diwali' görseli farklı verilerin birleşimidir ve NASA ek ışığın uzaydan zor fark edildiğini belirtmiştir. Metin bunu gerçek bir tanıklık gibi sunuyor. **Öneri:** "On one particular night of the year, India is brighter than usual. Cities shine harder, and thin lines of light appear where villages usually sit in the dark."
- "Power companies prepare for a record evening as lights, decorations, and screens switch on together." — Hindistan'da elektrik talebi zirvesi yaz aylarında görülür. Diwali'de sanayi ve iş yerleri kapandığı için toplam talep genelde düşer, rekor kırılmaz. **Öneri:** "Power companies prepare for a busy evening as lights, decorations, and screens switch on together."
- "India's gold shops make a large share of their whole year's sales" — Dhanteras altın satışında yılın en yoğun günlerindendir, ancak birkaç günlük satış yıllık talebin küçük bir yüzdesidir. 'Yıllık satışın büyük kısmı' ifadesi yanlış bilgi verir. **Öneri:** "India's gold shops have some of their busiest days of the year"
- "And the morning after, the lamps go out, a billion people go back to work" — Diwali beş gün süren bir festivaldir. Ertesi gün Govardhan Puja, Padwa veya yeni yıl kutlanır, ardından Bhai Dooj gelir. İnsanlar ertesi sabah işe dönmez. **Öneri:** "And a few days later, the lamps go out, people go back to work"

### 1011 · Timbuktu: Salt, Gold and Books
- "A University Before Oxford Was Old" — Oxford'da öğretim 11. yüzyıl sonunda başladı. Sankore 14. ve 15. yüzyılda yükseldiğinde Oxford yüzlerce yıllıktı. Başlık okura Timbuktu'nun daha erken olduğu izlenimini veriyor. **Öneri:** "A Centre of Learning in the Desert"
- "Travellers wrote that manuscripts were the most profitable goods in the city — worth more than salt, and sometimes more than gold." — Kaynak tek bir gezgin, Leo Africanus. O, kitap ticaretinin diğer işlerden daha kârlı olduğunu yazdı. Tuz ve altınla karşılaştırma ona yanlış atfedilmiş. **Öneri:** "One traveller, Leo Africanus, wrote that selling books brought more profit than any other business in the city."
- "the first to arrive found a quiet town of mud houses and could hardly believe it was the famous place" — Şehre ilk ulaşan Gordon Laing'dir (1826) ve dönüşte öldürülmüştür. Hayal kırıklığını anlatan, 1828'de gelip sağ dönen René Caillié'dir. **Öneri:** "the first to come back alive found a quiet town of mud houses and could hardly believe it was the famous place"
- "The city that spent its gold on books did not lose them." — 2013'te Ahmed Baba Enstitüsü'nde yaklaşık 4.000 el yazması yakıldı veya kayboldu. Çoğu kurtarıldı, ama hepsi değil. **Öneri:** "The city that spent its gold on books did not lose most of them."

### 1007 · London: The Fire of 1666
- "And the disaster did something else: the plague that had killed roughly a hundred thousand Londoners the year before never returned on that scale." — Cümle, vebanın bitmesini yangına bağlıyor. Bu yaygın bir efsanedir: salgın zaten azalıyordu ve en çok etkilenen dış mahalleler yanmamıştı. **Öneri:** "The plague, which had killed roughly a hundred thousand Londoners the year before, was already fading, and it never returned on that scale."
- "Insurance began here as a business: companies formed to cover fire losses" — Ticari sigortacılık (örneğin deniz sigortası) çok daha önce vardı. Yangından sonra Londra'da başlayan şey yangın sigortasıdır. **Öneri:** "Fire insurance began here as a business: companies formed to cover fire losses"
- "It was the first city anywhere to pass a million" — Antik Roma, Chang'an ve Bağdat gibi şehirlerin daha önce bir milyona ulaştığı genel kabul görür. **Öneri:** "It was one of the first modern cities to pass a million"
- "In 2010, builders digging a new office found a Roman temple" — Mithras tapınağı 1954'te bulundu. 2010'daki Bloomberg kazısında yeni bir tapınak değil, binlerce Roma eseri çıkarıldı. **Öneri:** "In 2010, builders digging a new office found thousands of Roman objects"
- "in 2013, archaeologists working on a railway line uncovered thousands of skeletons from plague burials" — 2013'te Crossrail kazısında Charterhouse Square'de yalnızca yaklaşık 25 veba dönemi iskeleti bulundu. Binlerce iskelet sonradan Bedlam mezarlığından çıktı ve bunların çoğu vebaya ait değildi. **Öneri:** "in 2013, archaeologists working on a railway line uncovered skeletons from a plague burial ground"

### 877 · Why Do Planes Leave White Lines?
- "it does not condense into droplets but freezes straight into ice crystals." — Kontrail oluşumunda su buharı önce is ve aerosoller üzerinde sıvı damlacıklara yoğunlaşır, sonra bunlar hemen donar. Metin bunu açıkça reddediyor. **Öneri:** "it condenses into tiny droplets that freeze almost at once into ice crystals."
- "Those long-lasting trails are used by weather forecasters as a sign of humidity high up — and often of rain coming in a day or so." — Kalıcı izlerin yüksekteki nemi gösterdiği doğru. Ancak bunun 'sık sık bir gün içinde yağmur' işareti olması halk inanışıdır. Meteorologların tahminde bunu kullandığı iddiası da doğru değildir. **Öneri:** "Those long-lasting trails are a sign of humidity high up — and sometimes of a change in the weather."

### 1061 · The Seamstress of Wrangel Island
- "writing mostly about her son" — Günlük ağırlıklı olarak günlük işleri, avlanmayı, havayı ve Knight'ın hastalığını anlatır. Oğlundan söz edilir ama günlüğün ana konusu o değildir; okuyucu yanlış bilgi edinir. **Öneri:** "writing about her work, the weather and the hunting, and often about her son"

### 997 · Baghdad and the Algorithm
- "this city was buying their books by weight — and the price, according to one story, was gold" — Rivayet, Halife Me'mun'un çevirmene (Huneyn bin İshak) çevirdiği kitapların ağırlığınca altın ödediğini anlatır. Metin ise şehrin Yunan kitaplarını ağırlığına göre satın aldığını kesin bilgi gibi veriyor. Okur yanlış bir bilgi öğrenir. **Öneri:** "this city was translating their books — and, according to one story, paying translators the weight of the books in gold"

### 1020 · The Third Signature
- "The missiles could reach most of the United States within minutes." — Küba'ya ulaşan R-12 orta menzilli füzeler yalnızca ABD'nin güney ve doğu kesimlerine erişebiliyordu. Ülkenin çoğunu kapsayacak R-14 füzeleri adaya hiç ulaşmadı. **Öneri:** "The missiles could reach large parts of the United States, including Washington, within minutes."
- "including short-range weapons whose use was, in an invasion, delegated to local commanders" — Yetki devri taslak olarak hazırlanmış ama imzalanmamıştı. 22 Ekim'de Moskova, kendi onayı olmadan kullanımı açıkça yasakladı. **Öneri:** "including short-range weapons meant for use against an invasion"
- "Washington had planned air strikes for the end of that week." — 27 Ekim zaten haftanın sonuydu ve kesinleşmiş bir tarih yoktu. Saldırı seçeneği sonraki haftanın başı için konuşuluyordu. **Öneri:** "Washington was preparing air strikes that could begin within days."
- "He had done nothing except refuse to sign." — İmzalanacak bir belge olduğuna dair kayıt yok. Arkhipov sözlü olarak karşı çıktı, metnin kendisi de onayı sözlü olarak anlatıyor. **Öneri:** "He had done nothing except say no."

### 1149 · This Frog Freezes Every Winter
- "Before the winter, the frog fills them with sugar." — Şeker yüklemesi kıştan önce olmaz. Vücutta buz oluşmaya başlayınca karaciğer glikojeni dakikalar içinde glikoza çevirip hücrelere gönderir. Okur, zamanlama hakkında yanlış bilgi öğrenir. **Öneri:** "When the ice starts to come, the frog fills them with sugar."

### 153 · After Harry Potter
- "Years later, reading internet jokes and memes about his character, he was surprised to discover that people had considered him cool; at the time, he says, he felt as insecure as anyone that age." — Bu anekdot, belgelenmiş bir röportaja dayanmıyor gibi görünüyor ama gerçek bir alıntı gibi sunuluyor. Okur uydurma bir anıyı gerçek sanabilir. **Öneri:** "As a teenager, he has said, he often felt awkward and unsure of himself, like anyone that age."
- "He has said that for a long time even hearing his own name felt strange — people around him used his character's name more often than his real one." — Grint'e ait böyle belgelenmiş bir söz yok. Belgelenen şu: insanlar ona hâlâ sık sık 'Ron' diye sesleniyor ve kimliğinin karakterle iç içe geçtiğini söyledi. **Öneri:** "He has said that strangers still often call him "Ron" instead of his real name."

### 1082 · The Moon's Borrowed Light
- "The bright silver disc in the night sky is, up close, one of the darkest objects a person will ever look at." — Ay yüzeyi eski asfalt kadar koyudur. Kömür, siyah kumaş ve lastik gibi pek çok günlük nesne ondan daha koyudur. 'Görülebilecek en koyu nesnelerden biri' ifadesi okura yanlış bir bilgi verir. **Öneri:** "The bright silver disc in the night sky is, up close, as dark as an old road."
- "every few years, official clocks around the world quietly insert an extra second to stay honest" — Son artık saniye 2016 sonunda eklendi ve o tarihten beri yenisi eklenmedi. Uygulamanın en geç 2035'te bırakılmasına da karar verildi. Geniş zamanla kurulan 'birkaç yılda bir eklenir' cümlesi bugün doğru değil. **Öneri:** "since 1972, official clocks around the world have sometimes inserted an extra second to stay honest"
- "The energy the Earth loses does not disappear — it pushes the Moon." — Dünya'nın kaybettiği dönme enerjisinin büyük kısmı gelgit sürtünmesiyle ısıya dönüşür. Ay'a aktarılan asıl şey açısal momentumdur, yani 'dönüş'tür. Metin, enerjinin Ay'a gittiğini açıkça söylüyor. **Öneri:** "The spin the Earth loses does not disappear — it pushes the Moon."
- "one that only shines back, once a second, at whoever is asking exactly how far away it is" — 'Saniyede bir' bilgisi uydurmadır. Gözlemevleri genellikle saniyede onlarca lazer atışı yapar (örneğin APOLLO 20 Hz kullanır). Panellerin belirli bir ritmi yoktur. **Öneri:** "one that only shines back at whoever is asking exactly how far away it is"

### 1000 · The Street Called Straight
- "The Romans replaced it with a temple to Jupiter, keeping the same enormous walled enclosure." — Büyük duvarlı avlu (temenos) Aramilerden kalma değildir; Romalılar inşa etti veya büyük ölçüde genişletti. Metin, avlunun Roma öncesine ait olduğunu düşündürüyor. **Öneri:** "The Romans replaced it with a temple to Jupiter and built an enormous walled enclosure around it."
- "an accidental achievement of medieval craft that science only understood in the twentieth century" — Nanotüp bulgusu 2006'da, yani 21. yüzyılda yayımlandı. İncelenen kılıcın 17. yüzyıldan olması ise küçük bir ayrıntı. **Öneri:** "an accidental achievement of old craft that science only understood in the twenty-first century"
- "inside them the streets are too narrow for cars" — Düz Sokak dahil eski şehrin bazı sokaklarında araç trafiği vardır. Yalnızca birçok ara sokak arabalar için dardır. **Öneri:** "inside them many of the streets are too narrow for cars"
- "Damascus has been ruled by Arameans, Assyrians, Persians, Greeks, Romans, Byzantines, Arabs, Crusader raiders, Mongol armies, Mamluks, and Ottomans." — Haçlılar Şam'ı hiç yönetmedi; 1148 kuşatması başarısız oldu. **Öneri:** "Damascus has been ruled by Arameans, Assyrians, Persians, Greeks, Romans, Byzantines, Arabs, Mongol armies, Mamluks, and Ottomans."
- "Later rulers moved the capital away, and Damascus went back to being a city of trade and craft." — Abbasiler başkenti Bağdat'a taşıdı, ancak Şam daha sonra yeniden başkent oldu (Nureddin, Eyyubiler) ve bugün Suriye'nin başkentidir. Metin bunun tersini düşündürüyor. **Öneri:** "Later rulers moved the capital to Baghdad, but Damascus stayed an important city, and today it is the capital of Syria."

### 1016 · The Siberian Blast of 1908
- "trees lying flat with their roots pointing outwards" — Ağaçlar merkezden dışarıya doğru devrildi: kökleri merkezi, tepeleri dışarıyı gösteriyordu. Metin yönü ters veriyor. **Öneri:** "trees lying flat with their tops pointing outwards"
- "and planned to sell the iron" — Kulik'in göktaşı demirinin Sovyet sanayisi için değerli olacağını umduğu belgelenmiş. Demiri satmayı planladığına dair bir kaynak yok; bu uydurulmuş bir niyet. **Öneri:** "and hoped the iron would be useful for industry"

### 1017 · Krakatoa: The Loudest Sound
- "where a coastguard reported what he thought was distant gunfire" — Rodrigues'teki bu kaydı tutan kişi adanın polis şefi James Wallis'ti, bir sahil güvenlik görevlisi değil. Okur yanlış bir ayrıntı öğrenir. **Öneri:** "where the chief of police reported what he thought was distant gunfire"
- "global average temperatures fell by more than half a degree for several years" — Belgelenen düşüş yaklaşık 0,3–0,4 °C ve sıcaklıklar 1888 civarında normale döndü. 'Birkaç yıl boyunca yarım dereceden fazla' ifadesi abartılı bir rakam veriyor. **Öneri:** "global average temperatures fell by almost half a degree for a few years"
- "which had not been possible for any earlier catastrophe" — 1866'dan itibaren transatlantik kablo vardı. 1871 Chicago yangını gibi daha önceki felaketler de başka kıtalarda günü gününe izlendi. Mutlak 'hiçbir felaket' iddiası yanlış. **Öneri:** "on a scale that few earlier catastrophes had seen"

### 1056 · Nine Days in the Sahara
- "who had competed at the Olympic Games" — Prosperi modern pentatlon sporcusuydu ama Olimpiyat Oyunları'nda yarıştığına dair güvenilir bir kayıt yok. İtalya'nın 1984 olimpik pentatlon takımında da yer almıyordu. Haberlerdeki 'olimpik pentatloncu' ifadesi gevşek bir kullanımdır. **Öneri:** "a 39-year-old police officer from Rome and a former modern pentathlete"

### 1001 · The Bankers of Florence
- "Within those few streets, in about two hundred years, lived Dante, Giotto, Brunelleschi, Donatello, Botticelli, Machiavelli, Leonardo da Vinci, Michelangelo, and Galileo." — Dante 1265'te doğdu, Galileo 1642'de öldü. Bu isimler yaklaşık 375 yıla yayılır, iki yüzyıla değil. Galileo ve Dante bir dönem Floransa'da yaşadığı için 'lived' kabul edilebilir. **Öneri:** "Within those few streets, in about three hundred and fifty years, lived Dante, Giotto, Brunelleschi, Donatello, Botticelli, Machiavelli, Leonardo da Vinci, Michelangelo, and Galileo."
- "Their bank opened branches from London to Constantinople" — Medici Bankası'nın İstanbul'da şubesi yoktu. Şubeleri Londra, Bruges, Cenevre, Lyon, Avignon, Milano, Venedik, Roma ve Pisa'daydı. **Öneri:** "Their bank opened branches from London to Rome"
- "they did not take a crown. Officially they were ordinary citizens. In practice they controlled the city for most of three centuries" — Resmen sıradan vatandaş olarak yönetmeleri yalnızca 15. yüzyıl için geçerli. 1532'de dük, 1569'da Toskana büyük dükü oldular ve 1737'ye kadar resmen hükümdar olarak yönettiler. **Öneri:** "at first they did not take a crown. Officially they were ordinary citizens. Later they became dukes, and they controlled the city for most of three centuries"
- "Medici money bought the rest. Cosimo and later Lorenzo de' Medici paid artists to compete for public commissions" — Kamu siparişleri ve yarışmaları loncalar, katedral kurulu ve cumhuriyet yönetimi düzenledi. Metnin örnekleri olan David ve savaş resimleri, Mediciler sürgündeyken sipariş edildi. **Öneri:** "Medici money bought much of the rest. Cosimo and later Lorenzo de' Medici paid many artists, and the city's guilds and government made artists compete for public commissions"
- "The paintings never left home" — Mutlak ifade yanlış: pek çok Floransa eseri Londra, Paris ve başka müzelerde (ör. Uccello'nun San Romano panelleri). **Öneri:** "Many paintings never left home: they hang a few hundred metres from where they were made."

### 871 · Why Does Bread Go Stale?
- "Or think of a shirt you have folded, unfolded and worn all day. In the wardrobe it lies flat and neat again along the same lines, because the fabric remembers where it was pressed." — Bütün gün giyilmiş bir gömlek dolapta kendiliğinden eski katlarına dönüp düzgünleşmez. Okuyucu yanlış bir gündelik bilgi öğrenir. **Öneri:** "Or think of a shirt with a sharp pressed line. You wear it all day, but in the evening the line is still there, because the fabric remembers where it was pressed."
- "squeezing the water out of the loose parts and into the crumb" — Nişasta zaten ekmek içindedir (crumb). Açığa çıkan su nişastadan ekmeğin diğer kısımlarına, örneğin glutene ve kabuğa doğru gider. **Öneri:** "squeezing the water out of the starch and into other parts of the bread"
- "That is the whole answer: bread does not lose water when it goes stale. It rearranges." — Açıkta duran ekmek bayatlarken su kaybeder. Ana neden nişastanın yeniden dizilmesidir ama tek neden değildir. Genel ifade yanlış bilgi veriyor. **Öneri:** "That is the main answer: bread does not go stale because it loses water. It goes stale because it rearranges."
- "that they went hard for the same reason — and that neither of them lost a drop of water." — Tezgâhta açıkta bırakılan dilim bir gecede belirgin şekilde su kaybeder ve kurur. İki dilim aynı nedenle sertleşmez. **Öneri:** "that the slice in the bag went hard without losing water — and that the slice on the counter went hard and dried out too."

### 1021 · Gutenberg's Metal Letters
- "Books existed in the hundreds, not the millions." — Orta Çağ Avrupa'sında milyonlarca el yazması üretildiği tahmin ediliyor. Tek bir büyük manastır kütüphanesinde bile yüzlerce kitap olabiliyordu. 'Yüzlerce' açıkça yanlış ve metnin sonundaki 'bin yılda üretilenden fazla' karşılaştırmasıyla da çelişiyor. **Öneri:** "Books were rare and expensive, and most people never owned one."

### 1060 · Shackleton and the Endurance
- "In August 1914, Ernest Shackleton sailed from England with twenty-seven men and a ship named Endurance." — Endurance Ağustos 1914'te Plymouth'tan Shackleton olmadan ayrıldı. Shackleton gemiye sonradan, Buenos Aires'te katıldı. Ekip de orada değişti; Blackborow gemiye kaçak olarak orada bindi. Okur Shackleton'ın İngiltere'den gemiyle yola çıktığını öğreniyor, bu yanlış. **Öneri:** "In August 1914, a ship named Endurance left England for Antarctica. Its leader was Ernest Shackleton, and in the end he had twenty-seven men with him."
- "The manager, who had known Shackleton for years" — Stromness müdürü Thoralf Sørlle, Shackleton ile 1914 sonunda, Endurance South Georgia'dayken tanışmıştı. Yani yaklaşık bir buçuk yıl önce; "yıllardır" bilgisi uydurma bir ayrıntı. **Öneri:** "The manager, who had met Shackleton before the expedition went south"

### 1018 · The Solar Storm of 1859
- "Earth had passed that point in its orbit about nine days earlier." — Bulutu ölçen STEREO-A, yörüngede Dünya'nın yaklaşık 120 derece önündeydi; Dünya o noktadan önce geçmemişti. Kaçışın asıl nedeni Güneş'in dönüşüdür. NASA'ya göre patlama yaklaşık bir hafta önce olsaydı Dünya'ya çarpacaktı. Metin okura yanlış bir bilgi öğretiyor. **Öneri:** "If the sun had released it about a week earlier, it would have hit Earth."

### 995 · Angkor Under the Jungle
- "and even an entire earlier city, Mahendraparvata, on a plateau nearby" — Mahendraparvata ve Phnom Kulen'deki tapınaklar yazıtlardan ve önceki kazılardan biliniyordu. Lidar şehri ilk kez bulmadı, kentsel planını ortaya çıkardı. Metin yeni keşif izlenimi veriyor. **Öneri:** "and even the street plan of an earlier city, Mahendraparvata, on a plateau nearby"

### 1034 · A Tea Between Two Continents
- "Every morning, thousands of people in Istanbul do something impossible in any other city on Earth: they commute between two continents." — Ural Nehri'ni kıta sınırı kabul eden yaygın görüşe göre Magnitogorsk, Orenburg ve Atırau da iki kıtaya yayılır. 'Başka hiçbir şehirde imkânsız' ifadesi yanlış. Metnin sonraki cümlesi 'only major city' diyerek doğru sınırı zaten koyuyor. **Öneri:** "Every morning, thousands of people in Istanbul do something very rare for a big city: they commute between two continents."
- "The ferry from Kadıköy to Eminönü takes about fifteen minutes." — Şehir Hatları'nın Kadıköy–Eminönü seferi yaklaşık 20–25 dakika sürer. On beş dakika belirgin şekilde eksik. **Öneri:** "The ferry from Kadıköy to Eminönü takes about twenty minutes."

### 1014 · Vienna: Music Was a Job
- "A string quartet is four players because that is what fitted in a private salon." — Dört kişilik yapı salonun büyüklüğünden değil, dört sesli armoni geleneğinden gelir. Salonlarda daha büyük topluluklar da çalıyordu; Esterházy sarayının bir orkestrası vardı. Metin yanlış bir nedensellik öğretiyor. **Öneri:** "A string quartet of four players was ideal for a private salon."
- "The city's coffee house culture is now on the UNESCO list of intangible heritage." — Viyana kahvehane kültürü 2011'de Avusturya UNESCO Komisyonu'nun ulusal envanterine girdi. UNESCO'nun uluslararası listesinde yer almıyor, ama metin okura bunu uluslararası liste gibi sunuyor. **Öneri:** "The city's coffee house culture is now on Austria's national list of intangible cultural heritage."

### 1055 · 41 Days After the Hurricane
- "Her last memory of the storm is his voice shouting a single word — "Oh no" — and then nothing." — Tami'nin anlatımında Richard'ın son sözü "Oh my God!" olarak geçiyor. "Oh no" uydurma bir alıntı ve zaten tek kelime de değil. **Öneri:** "Her last memory of the storm is his voice shouting "Oh my God!" — and then nothing."
- "the boat had drifted hundreds of kilometres from where the storm had taken him" — Bu bilgi belgeli değil ve direksiz bir teknenin 27 saatte yüzlerce kilometre sürüklenmesi olası görünmüyor. Somut bir rakam gerçekmiş gibi sunulmuş. **Öneri:** "the boat had drifted far from where the storm had taken him"
- "a book she dedicated to Richard, whose harness line had held, and whose boat had not" — Cümle olayı tersine çeviriyor. Halat Richard'ı tutamadı, tekne ise yüzmeye devam etti. Metnin kendi anlatımıyla da çelişiyor. **Öneri:** "a book she dedicated to Richard, whose harness line had broken, and whose boat had survived"

### 1002 · The Walls of Great Zimbabwe
- "It encloses a space larger than a football pitch." — Büyük Çevre Duvarı'nın çapı en fazla yaklaşık 89 m, iç alanı yaklaşık 5.000 m²'dir. Bu, standart bir futbol sahasından (yaklaşık 7.000 m²) küçüktür. Okur yanlış bir karşılaştırma öğrenir. **Öneri:** "It encloses a large space, about ninety metres across."
- "and coins from Kilwa, a Swahili trading city on the coast of today's Tanzania" — Alanda bulunduğu belgelenen, Kilwa'da basılmış tek bir bakır sikkedir. Çoğul kullanım bulguyu olduğundan büyük gösteriyor. **Öneri:** "and a coin from Kilwa, a Swahili trading city on the coast of today's Tanzania"
- "including a herringbone band along the top of the Great Enclosure" — Büyük Çevre Duvarı'nın üstündeki ünlü süsleme zikzak (chevron) desenidir. Balıksırtı desen daha çok Khami ve Naletale gibi sonraki yerleşimlerde görülür. **Öneri:** "including a zigzag (chevron) band along the top of the Great Enclosure"
- "A treasure hunter named Richard Nicklin Hall was appointed to the site in 1902" — Hall bir gazeteciydi. British South Africa Company onu 1902'de alanın sorumlusu (küratör) olarak atadı. Define avcıları, ondan önce alanı yağmalayan Rhodesia Ancient Ruins şirketiydi. **Öneri:** "A journalist named Richard Nicklin Hall was appointed to the site in 1902"
- "The ruins stayed, and so did the objects" — Sabuntaşı kuşların çoğu sömürge döneminde alandan götürüldü ve ancak 1981 ile 2003'te iade edildi. Biri hâlâ Güney Afrika'dadır. Metin nesnelerin yerinde kaldığını ima ediyor. **Öneri:** "The ruins stayed, and some of the objects survived"

### 999 · Cusco Built Without Cement
- "faster than a horse, in country where horses could not go" — İspanyollar İnka yollarında ve And dağlarında atla yolculuk etti; atların bölgeye gidemediği yanlış. 'Attan hızlı' karşılaştırması kroniklerde geçer, o kısım kabul edilebilir. **Öneri:** "faster than a horse on those steep mountain roads"
- "the curved Inca wall of the temple still stands inside it, carrying a colonial building on its back" — Qorikancha'nın ünlü kavisli duvarı manastırın içinde değil, dış tarafındadır. Kilisenin altında durur ve sokaktan görülür. **Öneri:** "the curved Inca wall of the temple still stands at its base, carrying a colonial building on its back"

### 872 · Why Can't You Tickle Yourself?
- "why your own voice sounds unremarkable to you and unfamiliar in a recording" — Kayıttaki sesin yabancı gelmesinin iyi bilinen nedeni kemik iletimidir; konuşurken kafatası yoluyla gelen sesi kayıtta duymayız. Bunu tahmine bağlamak okuyucuya yanlış bir neden öğretir. **Öneri:** "why your own voice does not make you jump when you speak"
- "When you carry a full glass and watch it too carefully, you spill it, because attention interferes with a prediction that was working fine without you." — Bu genel kural olarak sunuluyor ama kanıtlanmış değil. Mayer ve Krechetnikov (2012) fincana odaklanmanın dökülmeyi azalttığını gözlemledi. Okuyucu yanlış bir 'gerçek' öğrenir. **Öneri:** "Some people feel that when they watch a full glass too carefully, walking with it becomes harder, as if attention gets in the way of a prediction that was working fine."
- "Tonight, let somebody hand you a mug instead of picking it up yourself, and notice how much heavier it feels for a moment. That is your prediction arriving late." — Başkasının verdiği bardağın belirgin şekilde daha ağır hissedildiğine dair bilinen bir bulgu yok. Okuyucuya gözlemlenebilir bir etki olarak uydurulmuş bir olgu sunuluyor. **Öneri:** "Tonight, ask somebody to touch your arm lightly when you are not expecting it, and notice how much stronger it feels than your own touch. That is a prediction that was never made."

### 873 · Why Do Exit Doors Open Out?
- "it is one of the few rules in architecture that exists because of a single afternoon." — Dışa açılan çıkış kapısı ve panik barı fikri İngiltere'de 1883 Victoria Hall faciasından sonra doğdu. Panik sürgüsü 1890'larda patentlendi. Kural yalnızca 1903 yangınından doğmadı. **Öneri:** "it is one of the few rules in architecture that exists because of a few terrible afternoons."
- "it is what happened at those exits that changed building law across the world." — Iroquois yangını özellikle ABD'deki yapı ve yangın yönetmeliklerini değiştirdi. Dünya çapındaki kuralların kaynağı bu olay değildir. **Öneri:** "it is what happened at those exits that changed building law across America."
- "So the rules changed, everywhere, and they are still the rules today." — Kurallar bu yangın yüzünden her yerde değişmedi. Ülkeden ülkeye farklı zamanlarda ve farklı biçimlerde geldi. **Öneri:** "So the rules changed, and they are still the rules today."
- "Any door that people leave a building through must open in the direction they are travelling. Exit doors must be openable by pressure alone" — Yönetmelikler bunu genellikle belirli kişi sayısını aşan kalabalık binalar için ister. Metin de kafe ve dükkân kapısının içeri açıldığını söyleyerek kendisiyle çelişiyor. **Öneri:** "In large public buildings, exit doors must open in the direction people are travelling. They must be openable by pressure alone"
- "keeping weather out, keeping the frame strong against someone shoving it" — Rüzgâr ve yağmura karşı genellikle dışa açılan kapı daha iyi sızdırmaz. Tekmeye karşı da dışa açılan kapı, kasaya dayandığı için daha dayanıklıdır. İçe açılmanın yaygın gerekçeleri menteşelerin içeride kalması ve kapının içeriden desteklenebilmesidir. **Öneri:** "keeping its hinges safely inside, letting you block it from inside"
- "Somebody decided both, and one of them was decided in 1903." — Dışa açılan çıkış kapısı ve panik barı 1903'ten önce, İngiltere'de 1883 sonrası ortaya çıktı. Metin bu kararı yanlış biçimde tek başına 1903'e bağlıyor. **Öneri:** "Somebody decided both, and one of them was decided after a disaster."

### 998 · Cairo Ate a Pyramid
- "Fustat had running water piped to houses and buildings several storeys high, which astonished foreign visitors." — Fustat'ta çok katlı binalar ile gelişmiş gider ve kanalizasyon sistemleri belgelenmiştir. Evlere borularla su verildiği ise belgelenmemiştir. Su Nil'den sakalar ve develerle taşınırdı. **Öneri:** "Fustat had drains for its houses and buildings several storeys high, which astonished foreign visitors."
- "In 970, the new city opened a mosque school, al-Azhar." — El-Ezher'in inşasına 970'te başlandı. Cami 972'de açıldı, düzenli dersler ise 975 civarında başladı. 970'te 'açıldı' demek yanlış. **Öneri:** "In 970, the new city began building a mosque, al-Azhar, which soon became a school."

### 1015 · Xi'an: The Army Under the Field
- "Archaeologists have counted over eight thousand soldiers, plus horses, chariots, officials, and musicians." — 8.000 rakamı bir sayım değil, çukurların büyüklüğüne dayanan bir tahmindir. Şimdiye kadar yalnızca yaklaşık 2.000 figür çıkarılmıştır. 'Counted' fiili okuru yanıltıyor. **Öneri:** "Archaeologists estimate there are over eight thousand soldiers, plus horses, chariots, officials, and musicians."

### 1074 · The Night Dylan Was Booed
- "The tour he began in 1988 has never officially ended" — 'Never Ending Tour' resmî bir ad değildi ve genel olarak 2019 sonunda sona ermiş kabul edilir. 2021'den itibaren turneler 'Rough and Rowdy Ways' gibi ayrı adlarla yapıldı. Metin, 1988 turnesinin hâlâ sürdüğünü öğretiyor. **Öneri:** "He has toured almost without a break since 1988; he has played more than three thousand shows"

### 1058 · The Air Bubble
- "shouted into the radio that the diver should keep calm: the body he was reaching for had just moved" — Kayıtlarda eli tutan dalgıç adamın yaşadığını kendisi fark edip bildiriyor; amir ise dalgıca adamı sakinleştirmesini söylüyor. Metin amiri, dalgıcı uyaran kişi gibi gösteriyor; bu belgelenen olaya ters ve uydurma bir ayrıntı. **Öneri:** "On the surface, the team's supervisor was watching the helmet camera. The diver felt the hand hold his and called out that the man was alive, and the supervisor told him to keep the man calm."
- "The diver later said the moment was like touching something in a dream." — Dalgıca ait böyle belgelenmiş bir söz yok; gerçek bir alıntı gibi sunulmuş uydurma bir ifade. **Öneri:** "The divers had come to find bodies, and they could hardly believe they had found a living man."

### 1012 · Varanasi: Three Thousand Years
- "at Sarnath, six kilometres away" — Sarnath, Varanasi'nin yaklaşık 10 km kuzeydoğusundadır. Altı kilometre yanlış bir sayı. **Öneri:** "at Sarnath, about ten kilometres away"

### 1004 · Jerusalem: The City Everyone Wanted
- "the Church of the Holy Sepulchre rose over the tomb she identified" — Çağdaş kaynak Eusebius, kazıyı ve kilisenin yapımını Konstantin'in emrine bağlıyor. Mezarı Helena'nın belirlediği belgelenmiş değil; bu sonraki bir gelenek. **Öneri:** "In the fourth century, the Roman emperor Constantine ordered a great church, and the Church of the Holy Sepulchre rose over the tomb that Christians honoured."
- "its golden dome has crowned the skyline for thirteen centuries" — Kubbe 1015'te çöktü ve yeniden yapıldı. Yüzyıllarca kurşunla kaplı kaldı. Bugünkü altın görünüm 20. yüzyıldan. **Öneri:** "the building has stood over the city for thirteen centuries"
- "a single stone can carry a Herodian base, a Roman repair, and an Ottoman crown" — Farklı dönemlerin katmanları tek bir taşta değil, aynı duvarda üst üste görülür. Okur yanlış bir fiziksel tablo öğrenir. **Öneri:** "a single wall can carry a Herodian base, a Roman repair, and an Ottoman crown"

### 874 · Why Are Mirrors Slightly Green?
- "Or take two panes of window glass and look through them edge-on. Individually, clear. Together, seen the long way, unmistakably green" — Tek bir cam levha da kenardan bakınca belirgin şekilde yeşil görünür. Metin yüzeyden bakmakla kenardan bakmayı karıştırıyor ve sonraki 'any window pane' paragrafıyla çelişiyor. **Öneri:** "Or take a single pane of window glass. Looked at face-on, it seems clear. Seen edge-on, the long way, it is unmistakably green"

### 878 · Why Do Roads Have Lines Across Them?
- "When countries began building long concrete roads in the 1920s and 1930s, they poured them as continuous slabs, which seemed obviously better — fewer edges, a smoother ride." — Beton yollarda derzler 1900'lerin başından beri kullanılıyordu. 1920-30'larda ülkelerin yolları kesintisiz döktüğü belgelenmiş bir tarih değil. Okur yanlış bir tarih bilgisi öğrenir. **Öneri:** "When people first began building concrete roads, some were poured in very long slabs with few joints, which seemed better — fewer edges, a smoother ride."
- "Some roads destroyed themselves in their first hot week." — Belgelenmemiş, çarpıcı bir ayrıntı. Kabarmalar (blow-up) genellikle yıllar sonra, derzler kirle dolduğunda ve çok sıcak havada görülür. **Öneri:** "Some roads were badly damaged in very hot summers."
- "In winter a wooden door swells against the frame and sticks; in summer it swings freely." — Ahşap kapı sıcaklıktan değil nemden şişer. Ayrıca kışın büyüme örneği, 'sıcakta büyür, soğukta küçülür' kuralıyla çelişir. **Öneri:** "When a metal lid is stuck on a glass jar, you run it under hot water; the lid grows a little and comes off."
- "You know not to fill it to the brim, because the contents change size and the box does not care about your plans." — Su donarken genleşir. Bu bir faz değişimidir ve 'soğukta küçülür' kuralının tersini gösterir, yani ısıl genleşmeye yanıltıcı bir örnektir. **Öneri:** "Or think of an old thermometer: the liquid inside grows when it is warm and climbs up the glass tube."
- "Heat it by twenty degrees and a long slab wants to be about a centimetre longer. A centimetre sounds like nothing. But if the slab cannot get that centimetre" — Betonun genleşme katsayısı yaklaşık 10×10⁻⁶/°C'dir. 100 m × 20 °C için uzama yaklaşık 2 cm olur, 1 cm değil. **Öneri:** "Heat it by twenty degrees and a long slab wants to be about two centimetres longer. Two centimetres sounds like nothing. But if the slab cannot get those two centimetres"
- "concrete is superb at being squeezed and hopeless at being pulled. It will find its weakest line and break there." — Genleşemeyen beton sıkışır, çekilmez. Çekmeden doğan çatlaklar beton soğuyup büzülünce oluşur. Metin bu iki mekanizmayı karıştırıyor. **Öneri:** "concrete is superb at being squeezed and hopeless at being pulled. When it cools and shrinks again, it pulls itself apart at its weakest line and cracks there."
- "a groove cut into the surface while the concrete is still young. When the slab must move, it opens and closes at that groove, and the road stays flat. This is called an expansion joint." — Taze betona kesilen oluk büzülme (kontrol) derzidir. Genleşme derzi ise döşemeyi tamamen ayıran ve esnek dolgu içeren bir boşluktur. **Öneri:** "a groove cut into the surface while the concrete is still young. When the slab must move, it opens and closes at that groove, and the road stays flat. This is called a control joint."

### 1064 · When Sushi Was Street Food
- "a slice of fresh fish from the bay on top, and nothing to cook" — Edo döneminde buzdolabı yoktu. Edomae suşinin üst malzemeleri sık sık tuzlanır, sirkeye ya da soya sosuna yatırılır veya haşlanırdı (kohada, zuke ton balığı, karides, anago). Metin, hepsinin çiğ ve taze olduğu, hiç pişirme olmadığı yanlış izlenimini veriyor. **Öneri:** "a slice of fish from the bay on top, often salted, marinated, or boiled to keep it fresh"

### 879 · Why Do Steel Ships Float?
- "the sea it has shoved aside weighs more than the ship does" — Yüzen bir geminin yerinden ettiği suyun ağırlığı gemi ağırlığına eşittir, daha fazla değildir. Bu, metnin kendi Arşimet tanımıyla da çelişiyor. **Öneri:** "the sea it has shoved aside weighs exactly as much as the ship does"
- "it is the point where displacement runs out. Above the line the ship is a ship. Below it, the ship is a very expensive submarine with the wrong doors." — Plimsoll çizgisi batma noktası değil, yasal güvenli yükleme sınırıdır. Çizginin üstünde hâlâ yedek yüzerlik (fribord) vardır. Okur çizgiyi batma noktası sanar. **Öneri:** "it is the safe limit, not the point where the ship sinks. Above the line, the ship has a safe margin. Below it, that margin gets dangerously small."
- "A canoe holds you and tips over if you stand up, because you moved the shape, not the weight." — Ayağa kalkınca kanonun şekli değişmez. Değişen, ağırlığın yeridir: ağırlık merkezi yükselir ve kano devrilir. **Öneri:** "A canoe holds you and tips over if you stand up, because you moved your weight higher, not because you got heavier."

### 1033 · Words Shakespeare Made Up
- "If you have ever felt *lonely*, waited *breathless*, called something *laughable*, or said a room went *silent* — you were using words that first appear in his plays." — 'Breathless' Orta İngilizceden (yaklaşık 1400), 'silent' ise 16. yüzyıl başından beri kayıtlı. İkisi de Shakespeare'den önce kullanılmış. 'Lonely' (Coriolanus) ve 'laughable' (Venedik Taciri) ise genelde ona atfediliyor. Okur yanlış bilgi öğrenir. **Öneri:** "If you have ever felt *lonely*, called something *laughable*, or talked about your *bedroom* — you were using words that first appear in his plays."

### 1072 · The Year They Bought Nothing
- "and carries about £670 of credit-card debt, two-thirds of a year's wardrobe bought with money that is not there yet" — Son yıllarda İngiltere'de yetişkin başına ortalama kredi kartı borcu yaklaşık £1.100–1.300 düzeyinde. £670 belirgin biçimde düşük olduğu için kıyafet harcamasıyla yapılan oran da yanlış çıkıyor. **Öneri:** "and carries more than £1,000 of credit-card debt, more than a year's wardrobe bought with money that is not there yet"
- "Britain discards roughly 300,000 tonnes of clothing a year. Most of it goes into the ground." — Yaklaşık 300.000 ton, ev çöpüne atılan kıyafet tahminidir (WRAP); toplam atılan kıyafet miktarı bundan fazladır. Ayrıca bu kıyafetlerin bugün önemli bir kısmı gömülmüyor, yakılıyor. 'Çoğu toprağa gömülüyor' ifadesi güncel değil. **Öneri:** "Britain puts roughly 300,000 tonnes of clothing into household bins every year. Almost all of it is burned or buried."
- "It began in Canada in the early 1990s as Buy Nothing Day — a one-day answer to the shopping frenzy of Black Friday" — Buy Nothing Day 1992'de Vancouver'da eylül ayında başladı. Black Friday'e ancak 1997'de taşındı. Bu nedenle 'Black Friday'e cevap olarak başladı' ifadesi yanlış. **Öneri:** "It began in Canada in 1992 as Buy Nothing Day — a one-day protest that later moved to Black Friday and its shopping frenzy"
- "What started as a single day of protest grew into year-round communities built on sharing, repairing, and borrowing instead of buying." — Paylaşım toplulukları (Buy Nothing Project) 2013'te ABD'de ayrı bir girişim olarak kuruldu. Buy Nothing Day'den doğmadı, yani metindeki nedensellik bağı yanlış. **Öneri:** "Later, the same idea appeared in year-round communities built on sharing, repairing, and borrowing instead of buying."

### 1009 · Samarkand: Ulugh Beg's Stars
- "Samarkand, deep in the deserts of Central Asia" — Semerkant çölün içinde değil. Zerefşan Nehri vadisindeki verimli bir vaha şehridir. Okur yanlış bir coğrafi bilgi öğrenir. **Öneri:** "Samarkand, in a green river valley in Central Asia"
- "got closer to the truth than anyone would for two hundred years" — Tycho Brahe 1590'larda, yani yaklaşık 150 yıl sonra, daha hassas bir yıldız kataloğu hazırladı. 'İki yüz yıl' abartılı. **Öneri:** "got closer to the truth than anyone would for more than a hundred years"
- "the observatory was destroyed soon afterwards" — Babür, 1500 civarında rasathaneyi hâlâ ayakta olan bir yapı olarak anlatır. Yapı hemen yıkılmadı; zamanla terk edilip harabeye döndü. **Öneri:** "the observatory was later abandoned and fell into ruin"

### 1048 · The Bell Witch
- "On the morning of December 20, 1820, the family found him deep in a sleep from which he could not be woken" — Yaygın anlatıya göre Bell 19 Aralık sabahı uyandırılamaz halde bulundu ve 20 Aralık'ta öldü. Metin, gerçek gibi verilen belirli bir tarihi yanlış aktarıyor. **Öneri:** "On the morning of December 19, 1820, the family found him deep in a sleep from which he could not be woken"
- "John Bell died that day without waking." — Bell bulunduğu gün değil, ertesi gün (20 Aralık 1820) öldü. **Öneri:** "John Bell died the next day without waking."
- "The last line on the marker does not argue for the witch or against her. It simply records what the neighbours recorded: that John Bell's illness came with the voice, and ended with it." — Tennessee Tarih Komisyonu tabelasında böyle bir son cümle yok. Tabela efsaneyi ve Jackson'ın ziyaretini özetler. Metin, var olmayan bir tabela ifadesini gerçekmiş gibi sunuyor. **Öneri:** "The marker does not argue for the witch or against her. It simply tells the legend. And the legend has always said the same thing: that John Bell's illness came with the voice, and ended with it."

### 1068 · The Village with 45 Bins
- "There is no truck, because there is almost no rubbish." — Kamyonun gelmemesinin nedeni çöp olmaması değil. Kamikatsu'da çöp toplama hizmeti hiç olmadı ve halk atığını merkeze kendisi götürüyor. Atığın yaklaşık beşte biri hâlâ yakılıyor ya da gömülüyor. Metin bu nedeni yanlış veriyor ve kendi sonraki cümlesiyle de çelişiyor. **Öneri:** "There is no truck, because the villagers carry their own rubbish to the waste centre."

### 176 · Henry Ford's Five-Dollar Day
- "Ford kept the idea and dropped the investors" — 1903'te kurulan Ford Motor Company de Malcomson ve Dodge kardeşler gibi yatırımcılarla kuruldu. Ford ortaklarını ancak 1919'da satın aldı. **Öneri:** "Ford kept the idea and found new investors"
- "In 1912, Ford's engineers began moving the work past the workers" — Hareketli montaj hattı Ford'da 1913'te başladı (manyeto hattı Nisan 1913, şasi hattı Ekim 1913). **Öneri:** "In 1913, Ford's engineers began moving the work past the workers"
- "Sixteen Million" — Belgelenen toplam üretim 15 milyonun biraz üzerindedir (yaklaşık 15.007.000). **Öneri:** "Fifteen Million"
- "after nearly sixteen million Model Ts" — Yaygın kabul gören rakam 15 milyonun biraz üzerindedir, 'yaklaşık 16 milyon' değil. **Öneri:** "after more than fifteen million Model Ts"
- "for eighteen years, roughly half the cars on Earth were Fords" — Dünyadaki arabaların yaklaşık yarısının Ford olması yalnızca zirve yıllarında, 1918-1921 dolaylarında geçerliydi, 18 yıl boyunca değil. **Öneri:** "at its peak, roughly half the cars on Earth were Fords"
- "still runs on the line from 1912" — Ford'un hareketli montaj hattı 1913 tarihlidir. **Öneri:** "still runs on the line from 1913"

### 875 · Why Do Photos Turn Orange?
- "the cyan dye used in colour prints for decades was the least stable of the three. It went first. Then magenta. Yellow lasted longest." — 1970'lerin baskılarında karanlıkta en çabuk solan boyanın camgöbeği olması doğrudur. Ancak karanlıkta genellikle en dayanıklı boya magentadır, sarı değil. Işık altında ise çoğu zaman önce magenta solar. Metindeki sabit sıra yanlış bilgi veriyor. **Öneri:** "the cyan dye used in colour prints for decades was often the least stable of the three. In many prints, it went first."
- "Every faded print in every album in the world is walking down the same road, and the colour you are looking at is simply the order in which the three dyes let go." — Bütün solmuş baskılar aynı yöne kaymaz. Kâğıda, işleme ve saklama koşuluna göre bazıları pembe, kırmızı ya da mavimsi olur. Üstelik sarı leke de renge katkıda bulunur. 'Every … in the world' ifadesi yanlış bir genelleme. **Öneri:** "Many faded prints from those years are walking down the same road, and the colour you are looking at comes mostly from the order in which the dyes let go."
- "Something is happening to colour photographs in particular, and always in the same direction." — Renkli baskılar her zaman aynı yöne kaymaz. Turuncu/kırmızı kayma yaygındır ama evrensel değildir. **Öneri:** "Something is happening to colour photographs in particular, and usually in the same direction."
- "light took the strongest colour first" — Işık en güçlü/koyu rengi önce soldurmaz. Hangi rengin önce gideceğini boyanın dayanıklılığı belirler. Bu cümle metnin kendi ana fikriyle de çelişiyor. **Öneri:** "light took the weakest colour first"

### 1005 · Kyoto: On the Target List
- "Its wooden temples, gardens, and workshops survived earthquakes, fires, and civil wars." — Kyoto'nun büyük kısmı Ōnin Savaşı'nda (1467–1477) ve sonraki büyük yangınlarda yandı. Bugünkü tapınakların çoğu sonradan yeniden yapıldı. Metin, özgün yapıların ayakta kaldığı izlenimini veriyor. **Öneri:** "Its wooden temples, gardens, and workshops were damaged by earthquakes, fires, and civil wars, and rebuilt again and again."
- "Every other Japanese capital city was rebuilt from ashes at least once. Kyoto is the one that got to keep its wood." — Kyoto'nun kendisi de defalarca küllerinden yeniden kuruldu. Ayrıca Nara gibi eski başkentler de ahşap yapılarını korudu; Hōryū-ji dünyanın en eski ahşap yapıları arasındadır. İddia yanlış. **Öneri:** "Many Japanese cities were rebuilt from ashes after the war. Kyoto was one of the few that got to keep its wood."

### 1013 · Venice: Standing on a Forest
- "the longest-surviving republic in European history" — Venedik Cumhuriyeti yaklaşık 1100 yıl sürdü (697–1797). San Marino geleneksel olarak 301'de kuruldu ve hâlâ varlığını sürdürüyor; yani daha uzun ömürlü. **Öneri:** "one of the longest-surviving republics in European history"
- "a production line four centuries before factories" — Arsenale'nin zirvesi 15.–16. yüzyıl, fabrikalar ise 18. yüzyıl sonunda ortaya çıktı; aradaki fark yaklaşık iki-üç yüzyıl. Dört yüzyıl ancak modern montaj hattı (1913) için doğru olur. **Öneri:** "a production line centuries before modern factories"

## 67 metin düzeltmesi (11 Ara 2026, hazırlandı; prod'a yazılmadı)

Kalan 67 "hata" metninde her iddia önce gerçek bir kaynakla yeniden kontrol edildi. 59 metin düzeltildi; 8 metinde (153, 995, 997, 999, 1004, 1056, 1059, 1074) değişiklik yok (yanlış alarm, zararsız sadeleştirme ya da Mehmet'e kalan). ElevenLabs kredisi harcanmadı: EL sesli metinlerde yalnızca cümle silindi ya da mevcut klip kırpıldı. Google sesli metinlerde değişen cümleler sunucuyla aynı ayarlarla yeniden seslendirildi.

- Parti A (≥1 okur, 15 metin): `MigrationScripts/DogrulukDuzeltme67A_2026_12_11.sql` + `_REVERT.sql`, 21 ses dosyası.
- Parti B (44 metin): `MigrationScripts/DogrulukDuzeltme67B_2026_12_11.sql` + `_REVERT.sql`, 96 ses dosyası.
- Yükleme listeleri: `~/DailyEnglish-kapak/ses/dogruluk67/upload_A.tsv`, `upload_B.tsv`. SQL'den ÖNCE yüklenmeli.
- Yerel deneme (prod satırlarının salt-okur kopyası): ileri çalışma geçti, ikinci çalışma reddedildi, REVERT birebir geri getirdi (UpdatedAt hariç), 59 metnin hepsinde sunucu bölücüsüyle klip = cümle.
- Metinle birlikte değişenler: 871–879 tam Türkçe çevirisi, 6 metnin özet/açıklama alanları, 23 quiz sorusu/açıklaması, 18 şık metni (doğru şık değişmedi). Etkin olmayan quiz kopyalarına (732, 734, 969) dokunulmadı.
- Mehmet'e kalanlar: 1059 "grew up at Panguana" ve 178 "had died believing the machine would never exist" (EL; kırpmayla düzelmiyor). Kesilmiş EL klipler dinlenmeli: 178_1, 178_18, 1215_9, 1082_22, 1009_3, 161_14. EL metinlerin etkin olmayan ikinci ses setleri eski metni taşıyor (etkin ses değişmedikçe görünmez).


## Canlıda (11 Ara)
Parti A (15 metin) ve parti B (44 metin) canlıya yazıldı; 117 yeni Google klibi yüklendi, hepsi 200. ElevenLabs kredisi harcanmadı.
**Mehmet, 11 Ara:** 1059 (Panguana'da büyüdü) ve 178 ("makinenin hiç var olmayacağına inanarak öldü") "olduğu gibi kalsın".
