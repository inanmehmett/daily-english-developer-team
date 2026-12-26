# Ertesi gün dönüş 14 Aralık'tan sonra düştü (26 Ara 2026, salt okuma)

Kaynak: canlı panel, `retention/kpis` gün gün, `retention/cohorts`, `users` (891 hesap, varsayılan kapsam). Kişi bilgisi yok.

| Kayıt | Ertesi gün dönen | Oran |
|---|---|---|
| 5–13 Ara | 56 / 189 | %30 |
| 14–24 Ara | 14 / 113 | %12 |

Gün gün (dönen/kayıt): 5: 7/26 · 6: 8/37 · 7: 11/32 · 8: 3/10 · 9: 2/9 · 10: 9/23 · 11: 6/19 · 12: 4/10 · 13: 6/23 · **14: 2/19** · 15: 0/9 · 16: 3/19 · 17: 0/6 · 18: 2/8 · 19: 1/9 · 20: 2/10 · 21: 1/7 · 22: 1/7 · 23: 1/7 · 24: 1/12.
4 Ara da düşük (2/32); öncesindeki haftalar %22–27.

- **Doğrulandı:** düşüş 11 günün hepsinde sürüyor, iki platformda da görülüyor (2+ gün etkin: iOS 66/128 → 15/55, Android 36/61 → 17/58; yeni gelenin süresi daha kısa olduğu için bu satır yalnız destek).
- **Doğrulandı:** ilk okuma daha az değişti: 5+ dakika okuyan 86/189 → 43/113. Okur okuyor, ertesi gün gelmiyor.
- **Bilinmiyor:** neden. Aynı günlerde değişenler: 1.0.5 (52) yayını (12 Ara'da hazırdı, 16 Ara'da yayında; kesin gün yazılmamış), onunla gelen yeni bildirim kuralları (#58/#65), 16–17 Ara yolculuk ve bildirim saati düzeltmeleri, 18 Ara 1.0.6. Ölçüm hatası da dışlanmadı.
- 11 Kas – 24 Ara kayıtlılarında okuma süresi ve 5+ gün etkin olma: hiç okumayan 0/244 · 1–4 dk 9/181 · 5+ dk 71/307. (İlişki; neden değil.)

---

## 33: neden düştü (editör, 26 Ara, salt okuma; kod ve veri değişikliği yok)

**Kapsam:** 20 Kas – 24 Ara arasında kaydolup uygulamayı en az bir kez açan 544 hesap. Tanım panelinkiyle aynı: kayıttan sonraki TR gününde olay, okuma ya da ödeme ekranı izi. 5–13 Ara panelle birebir (56/189). 14–24 Ara bugün 16/118; ilk rapordaki 14/113 daha önce alınmıştı, sonradan gelen kayıtlar eklendi. Kimlik yok; hesaplar özetle sayıldı.

### Sonuç
**En olası neden: gelen kitle değişti, uygulama değil.** 3–7 Ara'daki Instagram dalgası (hikâye ve bio) ertesi gün dönen okurları getiriyordu; dalga 8 Ara'dan sonra söndü. Kalan kayıtların büyük kısmı mağaza aramasından geliyor ve bu grup baştan beri az dönüyor. 1.0.5 (52) aynı günlerde yayına girdi, bu yüzden sürüm suçlu gibi görünüyor; ama aşağıdaki üç kanıt sürümü dışarıda bırakıyor. **Güven: orta.** Android'de doğrudan ölçüldü (4 kırılım aynı yönde). iOS'ta kurulum kaynağı ölçülmüyor; orada kanıt dolaylı (tıklama ve kayıt aynı oranda düştü).

5–13 Ara'nın kendisi de olağan dışıydı: 20 Kas – 4 Ara tabanı %22 (52/237). 14–24 Ara (%14) bu tabanın da altında.

### 1. Sürüm ve platform (kayıt günü kullanılan en yüksek sürüm)
| | 20 Kas–4 Ara | 5–13 Ara | 14–24 Ara |
|---|---|---|---|
| iOS | 39/151 (%26) | 42/127 (%33) | 8/58 (%14) |
| Android | 13/86 (%15) | 14/61 (%23) | 8/59 (%14) |
| 1.0.4+50 | 35/133 (%26) | 50/148 (%34) | 1/5 |
| 1.0.5+52 | – | 4/9 | 7/49 (%14) |
| 1.0.6+53 | – | – | 7/40 (%18) |
| sürüm yok (olay göndermemiş) | 2/44 | 2/32 | 1/24 |

Sürümün olaylarda ilk görüldüğü gün: **1.0.5+52 iki platformda 13 Ara**, 1.0.6+53 iki platformda 19 Ara. Düşüş 14 Ara'da başlıyor; sürüm ve kitle aynı günlerde değiştiği için tek başına bu tablo ayırt etmiyor.

### 2. İlk gün akışı (iki dönem neredeyse aynı)
| İlk gün | 5–13 Ara (189) | 14–24 Ara (118) |
|---|---|---|
| Onboarding başladı / bitti | %79 / %76 | %79 / %71 |
| İlk hikâyeyi açtı / bitirdi | %67 / %40 | %67 / %35 |
| 2+ / 3+ hikâye bitirdi | %22 / %13 | %28 / %16 |
| 5+ dk okudu | %35 | %29 |
| Sınıra takıldı | %6 | %9 |
| Ödeme ekranı gördü | %96 | %88 |

iOS'ta ilk gün daha bile iyi: 3+ hikâye %12 → %21. Okur ilk gün aynı şekilde okuyor ama ertesi gün gelmiyor.

### 3. İkinci gün bildirimi (açıklamıyor)
| | 5–13 Ara | 14–24 Ara |
|---|---|---|
| iOS: ertesi gün bildirim giden | 110/127 (%87) | 50/58 (%86) |
| Android: ertesi gün bildirim giden | 8/61 (%13) | 4/59 (%7) |
| Ertesi gün bildirim gidenlerde dönüş | 35/119 (%29) | 6/54 (%11) |
| Gitmeyenlerde dönüş | 21/70 (%30) | 10/64 (%16) |
| Ertesi gün bildirime dokunan | 6 | 1 |
| Giden türler | StreakStart 64, Activation 49, diğer 7 | StreakStart 29, Activation 24, DailyReminder 2 |

- Düşüş bildirim gidende de gitmeyende de var. Bildirim kayıt kayıp-kazanç farkı yaratmıyor.
- **#58 canlıya 24 Ara 01:58'de çıktı** (dönemin son günü), #65 hiç çıkmadı. 14–23 Ara kayıtlarını etkilemedi.
- Not: iOS'ta ilk gün izin sorulan %3 → %48 (52 ile gelen istek). Bugün izni açık iOS okuru %67 → %59. Etkisi küçük; bildirim zaten dönüşü taşımıyor.
- Android'de ertesi gün bildirimi neredeyse hiç gitmiyor (izin %20 / %12). Ayrı bir sorun, düşüşün nedeni değil.

### 4. Kaynak (asıl fark)
**Android, kurulum kaynağına göre (utm):**
| Kaynak | 5–13 Ara | 14–24 Ara |
|---|---|---|
| Instagram bio | 6/32 (%19) | 2/17 (%12) |
| Instagram hikâye | 6/10 (%60) | 1/3 |
| Play araması | 1/14 (%7) | 4/31 (%13) |
| Facebook | 1/4 | 0/4 |
| **Instagram payı** | **48/61 (%79)** | **24/59 (%41)** |

5–13 Ara'nın kaynak bazındaki oranları 14–24 Ara'nın kaynak karışımıyla hesaplanınca beklenen ~%14 çıkıyor; gerçekleşen %14 (8/59). **Android'deki düşüşün tamamı karışımdan.** Aynı kaynak içinde sürüm farkı görünmüyor (Play %7 → %13, bio %19 → %12; sayılar küçük).

**iOS:** kurulum kaynağı ölçülmüyor. `/indir` tıklaması (Instagram'dan mağazaya):
| | 5–13 Ara | 14–24 Ara |
|---|---|---|
| iOS tıklama / gün | 23,7 | 7,4 (-%69) |
| iOS kayıt / gün | 14,1 | 5,3 (-%63) |
| Android tıklama / gün | 20,2 | 7,7 |
| Android kayıt / gün | 6,8 | 5,4 (-%21; Play araması arttı) |

`/indir` gün gün: 3–7 Ara 80, 138, 93, 78, 55 → 8–13 Ara 21–46 → 14–24 Ara 1–39. iOS'ta tıklama ve kayıt birlikte düştü; iOS kayıtlarının 5–13 Ara'da çoğunlukla Instagram'dan geldiği ve sonra azaldığı **çıkarım** (doğrudan ölçülmedi).

### 5. Ölçüm denetimi (temiz)
- **Sunucu istekleriyle** (`RequestMetrics`, istemci olaylarından bağımsız) ertesi gün dönüş: 5–13 Ara 58/189 (%31), 14–24 Ara 16/118 (%14). Olaya göre sayımla en fazla 1–2 kişi fark var. Olay kaybı yok.
- Ertesi gün isteği olup olayı olmayan: 2 ve 1 kişi. İlk gün isteği olan: iki dönemde %100.
- **Aynı telefonda ikinci hesap:** cihaz kimliği 5–13 Ara %99, 14–24 Ara %99. 3 gün içinde aynı telefonda yeni hesap: 1 ve 0. Ertesi gün olayı diğer hesapta olan: 2 ve 1. Cihaz bazında sayınca da %30 → %14.
- **Eski okurlar** (20 Kas'tan önce kaydolan müşteriler), bugün geldi → yarın da geldi: 22 Kas–4 Ara %37 (59/160), 5–13 Ara %21 (12/58), 14–24 Ara %34 (16/47). **1.0.5+52 kullanırken %40 (10/25).** Sürüm mevcut okurun dönüşünü düşürmedi (sayılar küçük).

### Neyi yanlışlar
- **Instagram'dan gelen trafik yeniden artar ama iOS ertesi gün dönüş %20'nin altında kalırsa** (örn. iOS `/indir` günde 20+ olan bir haftada, kayıt edenlerde) kitle açıklaması zayıflar; o zaman 52'nin ilk gün akışına (seri kutlaması, ilk gün izin isteği) yeniden bakılmalı.
- **Android'de aynı kaynak içinde 52+ ile dönüş, 50'den belirgin düşük çıkarsa** (en az 30 kişilik gruplarda) sürüm etkisi var demektir. Bugünkü küçük sayılar böyle bir fark göstermiyor.

### Ölçülemeyenler
- iOS kurulum kaynağı (App Store Connect'te kaynak verisi var; bu rapor için çekilmedi).
- Instagram'ın kendi erişim sayıları (Metricool) çekilmedi; trafik `/indir` tıklamasından okundu.
- 13–18 Ara'da 1.0.4+50 ile kaydolan yalnız 5 kişi var; aynı günlerde sürüm karşılaştırması yapılamıyor.

### Turlarda elenenler
| Aday | Neden elendi |
|---|---|
| Ölçüm hatası (52 olay göndermiyor) | Sunucu istekleriyle aynı sonuç (%31 → %14) |
| Aynı telefonda yeni hesap | 3 gün içinde 0–1 vaka |
| İkinci gün bildirimi (#58/#65) | #58 24 Ara'da çıktı, #65 hiç çıkmadı; bildirim gidende ve gitmeyende aynı düşüş |
| İlk gün deneyiminin kötüleşmesi | İlk gün akışı aynı ya da daha iyi |
| Sürüm 52 genel olarak | Eski okurlarda düşüş yok; Android'de karışım düzeltmesinden sonra fark kalmıyor |

---

## 37: ikinci bakış (editör, 26 Ara, salt okuma)

**Sonuç tek cümle: 14–24 Ara iOS'ta beklenen ertesi gün dönüş ~%31 (App Store kaynaklarıyla; tıklama tahmini %26–34), gerçekleşen %14 (8/58). 33'teki "kitle değişti" sonucu iOS için GERİ ALINDI; 52'nin ilk gün akışı şüpheli.** Ekibin itirazı doğru çıktı.

Düşüşün yeri daha da netleşti: **iOS'ta ilk gün hikâye bitiren okur.**

| İlk gün ≥1 hikâye bitiren | 5–13 Ara | 14–24 Ara |
|---|---|---|
| iOS ertesi gün dönüş | 21/51 (%41) | **2/22 (%9)** |
| Android ertesi gün dönüş | 7/25 (%28) | 6/19 (%32) |
| iOS, hiç bitirmeyen | 21/76 (%28) | 6/36 (%17) |

Android'de aynı grupta düşüş yok. Bu, ilk günü iyi geçen iOS okuruna 52 ile gelen bir şeye işaret ediyor.

### (a) Tıklama karışımı ve beklenen iOS oranı
| iOS | 4–7 Ara | 8–13 Ara | 14–24 Ara |
|---|---|---|---|
| `/indir` tıklaması (bio / hikâye / organik) | 133 (55/55/23) | 102 (41/51/10) | 81 (32/46/3) |
| Tıklama / gün | 33 | 17 | 7,4 |
| Kayıt | 81 | 62 | 58 |
| Ertesi gün dönüş | 22/81 (%27) | 22/62 (%35) | 8/58 (%14) |

- Instagram içinde karışım kötüleşmedi: hikâyenin payı %50'den %57'ye çıktı. Android'de hikâyeden gelenler en çok dönen grup (%32).
- Android kaynak oranları (20 Kas – 24 Ara, toplu): Instagram hikâye 12/38 (%32), bio 12/79 (%15), Play araması 9/70 (%13), diğer 2/19. Instagram %21, Instagram dışı %12.
- Tıklamadan kayda dönüşüm iki dönemde aynı sayılınca 14–24 Ara'da Instagram payı en az %64–77 kalıyor. Android oranlarıyla beklenen %18–19; 4–7 ve 8–13 Ara'nın iOS düzeyine ölçekleyince **%26–34**. Gerçekleşen %14.

### (b) App Store Connect kurulum kaynağı (ilk kez indirme, gün sınırı UTC)
| Kaynak | 5–13 Ara | 14–24 Ara |
|---|---|---|
| Uygulama (App Referrer; Instagram buraya düşer) | 70 (%48) | 23 (%36) |
| App Store araması | 68 (%47) | 40 (%63) |
| App Store gezinme | 7 | 1 |
| Web | 1 | 0 |
| Toplam | 146 | 64 |

- **iOS'ta Instagram payı hiçbir zaman %75–90 değildi:** 5–13 Ara'da en çok %48 (uygulama kaynağının hepsi Instagram sayılsa bile). 14–24 Ara'da %36. Karışım 12 puan kaydı.
- Android kaynak oranlarıyla (Instagram %21, Instagram dışı %12) bu kayma iOS'ta beklenen dönüşü yalnız ~1 puan düşürüyor (%16,3 → %15,2). 5–13 Ara'nın iOS düzeyine ölçekleyince **beklenen ~%31, gerçekleşen %14.**
- Bu, (a)'daki tıklama tabanlı tahminden (%26–34) daha sağlam; iOS için kitle açıklaması pratikte kalmıyor.

### (c) 14–24 Ara iOS, ilk gün olaylarına göre
| | Ertesi gün | 1–7. gün içinde |
|---|---|---|
| İlk gün izin soruldu (onboarding) | 2/28 (%7) | 8/28 (%29) |
| Sorulmadı | 6/30 (%20) | 7/30 (%23) |
| Soruldu ve verdi | 2/27 (%7) | – |
| Soruldu ve reddetti | 0/1 | – |
| Bugün iOS izni açık | 3/34 (%9) (5–13 Ara: 33/85, %39) | – |
| Bugün iOS izni kapalı | 5/24 (%21) (5–13 Ara: 9/42, %21) | – |
| **İlk gün seri kutlamasını gördü** | **0/17 (%0)** | 6/17 (%35) |
| Görmedi | 8/41 (%20) | 9/41 (%22) |

- İzni açık okur 5–13 Ara'da en çok dönen gruptu (%39). 14–24 Ara'da en az dönen grup (%9). İzni kapalı olanlarda değişiklik yok (%21 ve %21).
- Kutlamayı gören okurlar ertesi gün hiç gelmiyor ama 1–7. günlerde %35'i geliyor. Yani terk değil, **ertesi günün atlanması**.
- Kutlamayı görenlere ertesi gün giden ilk bildirim çoğunlukla 19:05'te (17 kişiden 11'i).
- Sayılar küçük; tek başına ders değil, hipotez. Ama üç kırılım (izin, kutlama, bitirme) aynı yönü gösteriyor ve hepsi iOS'a özgü.

### (d) 12–15 Ara iOS kayıtları, sürüm ve saat
| | Ertesi gün dönüş |
|---|---|
| 1.0.4+50 (12 Ara 10:00 – 14 Ara 15:00) | 6/19 |
| 1.0.5+52 (13 Ara 20:00'den itibaren) | 4/12 |
| Sürüm yok | 0/8 |

52'nin ilk gecesi (13 Ara 20–22) 4 kişiden 3'ü döndü, sonra 14–15 Ara'da 8 kişiden 1'i döndü. Aynı saatlerde iki sürüm yan yana karşılaştırılamıyor; 13 Ara akşamından sonra 50 ile kaydolan iOS okuru 2.

### Ölçüm denetimi ek
- Gece yarısından sonra süren okuma "ertesi gün dönüş" sayılmış olabilir mi? Ertesi günün ilk isteği 05:00'ten önce ve son istekten en fazla 2 saat sonra olan okurlar ayrıldı. iOS 5–13 Ara 4, 14–24 Ara 1 kişi. Ayıklayınca da %31 → %14; ilk gün bitirenlerde %41 → %9 (bu grupta gece devamı 0).
- Geç kayıt payı değişmedi: iOS'ta 22:00–04:00 arası kayıt %38 ve %40.
- Sunucudaki çökme tablosunda Aralık'ta sürüm başına 1–2 kayıt var; çökme izi yok. Crashlytics'e bakılmadı.

### 52'de iOS'ta ilk günle ilgili değişenler (sürüm notu + veri)
- Seri ilk gün başlıyor; ilk hikâye bitince tam ekran kutlama.
- Onboarding'de bildirim izni isteniyor (ilk gün sorulan iOS okuru %3 → %48).
- Bunların ertesi günü (seri, bildirim saati, ilk açılış) nasıl değiştirdiğini kod üzerinden incelemedim; bu rapor kod değişikliği önermiyor.

### Ekip kararına
Kuyruktaki kurala göre beklenen %20'nin üstünde: **1.0.7 mağazaya gitmeden ekip karar verir.** Önerilen sıradaki salt okuma: 52 ile ilk gün hikâye bitiren iOS okurunun ertesi gün telefonda ne gördüğü (bildirim metni ve saati, açılışta ilk ekran, seri durumu) ve Crashlytics'te 52/53 iOS başlangıç çökmesi.

### 33'teki sonucun düzeltmesi
33 "en olası neden kitle" diyordu. Android için karışım hesabı hâlâ geçerli (ama fark rastlantı olabilecek kadar küçük). **iOS için geçersiz:** dalga 8 Ara'da söndüğü hâlde 8–13 Ara %35'ti; düşüş 14 Ara'da ve ilk günü iyi geçen iOS okurunda.
