# İçerik sürümü 2026-12-24: duraklar arası kopuş ve A2/B1 başlangıç yolculukları (kuyruk T-İÇERİK 9)

**Ne zaman ve neyle çekildi:** 24 Ara 08:17 TR, salt okuma. Sunucu `master` 4eff2211.
**Kimler sayıldı:** müşteri hesapları, test hesapları hariç. Canlıda hiçbir şey değişmedi.

## Kural (koddan doğrulandı, ekip haklı)
- **Durak açmak günlük hak harcar.** `FreeUnlockService.UnlockJourneyStopAsync` her ücretsiz durağı bugünün hakkıyla açar.
- **Günlük hak:** kayıt günü (okurun yerel günü) 2, sonraki günlerde 1.
- **1. durak istisna:** 13 Ara'dan beri hak harcamaz (`OpenJourneyFirstStopAsync`).
- Hakkı bitmiş okur sıradaki durağı "yarın açılır" olarak görür (`JourneyStopStatus.Tomorrow`).
- Başlangıç veri dosyasındaki "kayıp sınırdan gelmiyor" cümlesi yanlıştı; düzeltildi.

## (a) Sıradaki durağı başlatmayanlar, nedene göre
- **Başlatmayanın grupları birbirini dışlar:**
  - **48 saat dolmamış:** bitireli 48 saat olmamış okur.
  - **Premium:** bitirdiği an aboneliği (deneme dahil) açık olan.
  - **Hak vardı:** bitirdiği an sıradaki durak zaten açıktı ya da günlük hakkı kalmıştı.
  - **Hak bitmişti:** sıradaki durak "yarın"dı.
- **"Sonra döndü":** bitirdiği günden sonraki bir gün uygulamada herhangi bir olay üretmiş okur.
- **Dönem:** bitirdiği an 13 Ara 00:00 TR'den önce ya da sonra.

| Geçiş | Dönem | Bitiren | Geçen | Geçmeyen | 48 s dolmamış | Premium | Hak vardı (sonra döndü) | Hak bitmişti (sonra döndü) |
|---|---|---|---|---|---|---|---|---|
| A1 1275→1276 | 13 Ara sonrası | 38 | 27 | 11 | 1 | 0 | 6 (1) | 4 (1) |
| A1 1275→1276 | 13 Ara öncesi | 14 | 7 | 7 | 0 | 0 | 2 (2) | 5 (0) |
| **A1 1276→1278** | **13 Ara sonrası** | **34** | **12** | **22** | 1 | 2 | **7 (4)** | **12 (3)** |
| A1 1276→1278 | 13 Ara öncesi | 3 | 2 | 1 | 0 | 0 | 0 | 1 (0) |
| A1 1278→1277 | 13 Ara sonrası | 14 | 9 | 5 | 1 | 0 | 2 (1) | 2 (2) |
| A1 1278→1277 | 13 Ara öncesi | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| A2 1070→1077 | 13 Ara sonrası | 32 | 13 | 19 | 5 | 1 | 10 (0) | 3 (0) |
| **A2 1070→1077** | **13 Ara öncesi** | **37** | **11** | **26** | 0 | 1 | 3 (2) | **22 (14)** |
| A2 1077→1045 | 13 Ara sonrası | 13 | 5 | 8 | 2 | 1 | 1 (1) | 4 (1) |
| A2 1077→1045 | 13 Ara öncesi | 7 | 6 | 1 | 0 | 0 | 0 | 1 (0) |
| A2 1045→1023 | 13 Ara sonrası | 10 | 6 | 4 | 1 | 0 | 1 (1) | 2 (1) |
| A2 1045→1023 | 13 Ara öncesi | 28 | 21 | 7 | 0 | 0 | 5 (5) | 2 (2) |
| B1 960→962 | 13 Ara sonrası | 16 | 8 | 8 | 0 | 0 | 8 (2) | 0 |
| B1 960→962 | 13 Ara öncesi | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| B1 962→961 | 13 Ara sonrası | 10 | 6 | 4 | 1 | 0 | 0 | 3 (1) |
| B1 962→961 | 13 Ara öncesi | 1 | 0 | 1 | 0 | 0 | 0 | 1 (0) |
| B1 961→148 | 13 Ara sonrası | 7 | 4 | 3 | 0 | 1 | 1 (1) | 1 (0) |

**Okuma** (veri noktası sayısı yanlarında; hepsi **hipotez**):
- **A1 2. duraktan sonra (13 Ara sonrası):** hakkı olmayan ya da yeni olmayan 19 okurun 12'sinde hak bitmişti, 7'sinde vardı. Kaybın yarıdan fazlası sınırla örtüşüyor; ama hakkı olan 7 okur da geçmedi.
  - Hakkı biten 12 okurun yalnız 3'ü sonradan uygulamaya döndü. "Yarın" gören okurun çoğu ertesi gün gelmiyor.
- **A2 1070→1077 (13 Ara öncesi):** geçmeyen 26 okurun 22'sinde hak bitmişti. O dönemde 1. durak da hak harcıyordu.
  - Bu 22 okurun 14'ü sonra döndü ama 1077'yi yine de başlatmadı. Bu kayıp sınırdan çok sıradaki metne ya da kartına benziyor.
  - 13 Ara sonrasında aynı geçişte hakkı olan 10 okur da geçmemiş.
- **B1 960→962 (13 Ara sonrası):** geçmeyen 8 okurun hepsinin hakkı vardı. Bu kayıp sınırdan gelmiyor.
- "Sonra döndü" kayıtları bir uygulama olayına bakıyor; o gün başka bir metin okumuş olabilirler.

## (b) A2 ve B1 başlangıç yolculukları
`starter-a2` (1070 > 1077 > 1045 > 1023) 201 müşteriye atanmış, 17'si son 7 günde. `starter-b1` (960 > 962 > 961 > 148) 136 müşteriye, 15'i son 7 günde.

| ID | Başlık | Başlatan | Bitiren | Oran | 7 gün (başlatan/bitiren) | Bitirenin ortanca süresi | Kelime dokunuşu | Cümle dokunuşu | Ses dinleyen | İlk okunan metin olduğu okur |
|---|---|---|---|---|---|---|---|---|---|---|
| 1070 | Saati Bilen Kedi | 93 | 69 | %74 | 18/17 | 5 dk 9 sn | 12,0 | 2,3 | %56 | 30 |
| 1077 | Dokuz Yıl Sonra | 26 | 20 | %77 | 11/8 | 3 dk 47 sn | 8,6 | 2,3 | %55 | 0 |
| 1045 | Baba Yaga | 46 | 38 | %83 | 5/3 | 8 dk 53 sn | 15,6 | 5,2 | %62 | 6 |
| 1023 | Tavşan Adası | 145 | 109 | %75 | 2/1 | 6 dk 20 sn | 21,0 | 2,5 | %69 | 100 |
| 960 | Misafir Tabakları | 41 | 22 | **%54** | 12/5 | 8 dk 12 sn | 18,4 | 3,4 | %53 | 22 |
| 962 | Çöp mü, Kutu mu? | 16 | 11 | %69 (az veri) | 5/3 | 8 dk 2 sn | 18,8 | 3,8 | %61 | 0 |
| 961 | Kırk Yıllık Çerçeve | 12 | 7 | %58 (az veri) | 9/6 | 7 dk 17 sn | 13,7 | 4,6 | %43 | 3 |
| 148 | İtalyanların Konuşma Aşkı | 10 | 6 | %60 (az veri) | 5/3 | 5 dk 6 sn | 9,3 | 1,5 | %33 | 1 |

- 1023'ün 145 okurunun çoğu, metin eskiden bağımsız olarak önerildiği için gelmiş. 100 okurun ilk okuduğu metin bu. Bu yüzden yolculuk durağı olarak okunmamalı.
- 960'ın bitirme oranı (%54) bütün başlangıç metinlerinin en düşüğü; B1'in 1. durağı. 1 veri noktası, hipotez.
- Bırakılan yer tablosu A1'deki gibi: bitirmeyenlerin hepsi %0–25'te. Ölçüm şüphesi burada da geçerli.

**Quiz** (çözen / ortalama / geçen):
- 1070: 53 / %79 / %81
- 1077: 11 / %77 / %82
- 1045: 28 / %73 / %72
- 1023: 84 / %81 / %78
- 960: 10 / %65 / %50
- 962: 5 / %60 / %40
- 961: 6 / %62 / %33
- 148: 6 / %71 / %67

Düşük çıkan sorular (az veri, hipotez):
- 1077 S2 "What does Marco remember about the old argument?": 11 cevapta %45.
- 960 S1 (rahibe neden gündelik tabaklar) ve S2 (cenazede dolap neden kilitli): 10 cevapta %50.
- 961 S2 (pazarcı çerçeveyi neden tutmak istedi) ve S4 (D/Y): 6 cevapta %33.
- 962 S4 (D/Y): 5 cevapta %40.

## (c) Canlıda nasıl görünüyor
- **1077 süresi:** `EstimatedReadingTimeInMinutes = 0`; 242 kelime. Uygulama süreyi bu alandan gösteriyorsa kartta "0 dk" ya da boş görünür.
  - Bildirimde süre yalnız sıfırdan büyükse yazılır. #86'nın metinlerinde 0 olunca süre parçası düşer.
  - Gerçek ortanca okuma süresi 3 dk 47 sn. Alanın düzeltilmesi canlı yazma ister; Mehmet'in "yap"ı gerekir.
- **960 SAMPLE:** son cümle "…was a single word: SAMPLE." Bu cümle için hiç elle balon yok (`ContextGlosses` boş).
  - Uygulama genel çözümleyiciye düşüyor. Ekranda tam ne çıktığını sunucudan güvenilir okuyamadım; telefonda tek dokunuşla görülür.
  - Ekibin önerdiği balon (numune) için canlı yazma ve "yap" gerekir.
- 960'ın son cümlesi ses kayıtlarında iki kez geçiyor: iki klip, aynı cümle numarası. Okura iki kez okunup okunmadığı bilinmiyor; telefonda dinlenip kontrol edilmeli.

## Toplanamayanlar
- Okurun "yarın açılır" kartını gerçekten gördüğü kaydedilmiyor; hak durumu bitirme anından hesaplandı.
- Durak kartına dokunma olayı bu çekimde ayrıca sayılmadı.
