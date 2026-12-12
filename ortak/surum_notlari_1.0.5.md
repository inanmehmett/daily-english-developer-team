# Sürüm notları: 1.0.5 (derleme 51), iki mağazanın "Yenilikler" metni

**Hazırlayan:** editör, 11 Ara 2026. Taslak; Mehmet'in "yap"ını bekliyor.

**Neden 1.0.5:** iOS'ta 1.0.4 (50) App Store'da yayında. Apple, yayındaki bir sürüm numarasına yeni derleme kabul etmez. Bu yüzden numara 1.0.4+51 değil, 1.0.5+51.

**Dil:** `ortak/uygulamanin_sesi.md`.

## Türkçe (App Store ve Google Play)
```
Okuma serin artık daha görünür.

• Serin ilk gün başlar; her uzadığında seni bir kutlama karşılar.
• Haftan tek sayfada: 7 günlük şeridin ve bu hafta bitirdiğin hikâyeler.
• Profiline altı hayvandan birini ve bir arka plan rengi seç; yolculuk bitirdikçe ona yeni eşyalar eklenir.
• Günün Quizi'nin bitiş ekranı yenilendi: skorun ve sıradaki quizin ne zaman açılacağı bir bakışta.
• Sesli okurken uzun basıp bir cümleyi çevirirsen okuma o cümleden sürer.
• Okuyucuda ve yolculukta birçok düzeltme.

İyi okumalar!
```

## İngilizce (mağazanın İngilizce sayfası varsa)
```
Your reading streak is easier to spot now.

• Your streak starts on day one, and each time it grows, a celebration greets you.
• Your week on one page: your 7-day strip and the stories you finished this week.
• Pick one of six animals and a background color for your profile; finishing journeys adds new items to it.
• A fresh Daily Quiz done screen: your score and when the next quiz opens, at a glance.
• Long-press to translate a sentence during read-aloud, and playback carries on from it.
• Many fixes in the reader and on your journey.

Happy reading!
```

## Turlarda elenenler (bağımsız eleştirmen, 11 Ara)

| Taslaktaki ifade | Sebep | Sonuç |
|---|---|---|
| "Serin artık her yerde görünüyor" | "Serin" cümle başında "serin hava" gibi okunabiliyor. "Her yerde" de doğru değil, seri belli ekranlarda görünüyor (kural 8). | "Okuma serin artık daha görünür" |
| "Okuduğun ilk gün … her yeni günde küçük bir kutlama" | Seri quizle de başlayabiliyor. Kutlama yalnız seri uzadığında ve tam ekran açılıyor. | "ilk gün başlar; her uzadığında" |
| "hangi gün okuduğunu" | Şeritte quiz günleri de görünüyor olabilir. | "7 günlük şeridin" |
| "sonucun hemen önünde" | Doğal bir Türkçe değil. | "skorun … bir bakışta" |
| "Sesli okuma, çevirdiğin cümleden devam ediyor" | Bu davranış yalnız sesli okurken uzun basıp çevirince oluyor. | Koşul eklendi |

## Avatar maddesi: turlarda elenenler (ekip + bağımsız eleştirmen, 12 Ara)
| Taslaktaki ifade | Sebep | Sonuç |
|---|---|---|
| "Okuma arkadaşını seç" | Avatar okumaya katılmıyor; olmayan bir arkadaş özelliğini ve henüz gelmeyen eşyaları çağrıştırır (kural 8). Ekrandaki başlık kalır, mağaza notu sade. | Çıkarıldı |
| "rengini seç" | Hayvanın rengi sanılır; seçilen arka plan rengi. | "bir arka plan rengi" |
| "İstersen kendi fotoğrafını koyabilirsin" | Galeriden fotoğraf yeni değil; seçicide fotoğraf seçeneği yok. | Çıkarıldı |
| İlk madde olarak | Başlık seriyle ilgili; bağı koparır. | Seri maddelerinden sonra |
| (eksik) | Sıralamada da görünmesi doğru ve değerli. | Eklendi → **12 Ara 23:40 geri alındı:** sıralama uygulamada kapalı (`AppConfig.leaderboardEnabled = false`, sürüm dalı 1.0.5-52'de de). Yerine 52'de gelen eşyalar yazıldı. |

## Maddelerin koddaki karşılığı (derleme 51, `chore/release-1.0.5-51`)

| Madde | Kod |
|---|---|
| Seri ilk gün başlar, kutlama | Flutter #11, #12, #16, #17, #18 |
| Haftalık sayfa | #11 (`80de67c5`) |
| Günün Quizi | #11 (`0f3441f8`), #16, #19 |
| Sesli okuma devamı | #16 |
| Okuyucu ve yolculuk düzeltmeleri | #9, #16 |
| Avatar (hayvan + arka plan, sıralamada görünür) | Flutter #22, sunucu DailyEnglish#66 |

**Nota girmeyen ama sürümde olanlar:**
- 3. metin bitişinde ödeme kartı;
- deneme iptal ve bitiş kartları;
- "Neden bıraktın?" sorusu;
- e-posta kod ekranı (#20).
