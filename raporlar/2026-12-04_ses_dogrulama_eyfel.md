# Ses doğrulaması: Eyfel metni ve ElevenLabs klipleri (4 Ara 2026, gece)

**İsteyen:** Mehmet (22:13): "Öncelikle sesin ElevenLabs olduğunu ve sorunu net olarak doğrulayalım."
**Yöntem:** salt okuma.
- Yönetim panelindeki metin sayfası ve uygulamanın kendi ses listesi (`/api/ApiReadingTexts/{id}/manifest`, Mehmet'in oturumuyla).
- Klipler ses deposundan indirildi, tarayıcıda çözüldü (Web Audio).
- 10 ms'lik pencerelerde ses düzeyi ölçüldü. "Sessiz" = klibin en yüksek seviyesinin 45 dB altı.

## 1. Eyfel metninin sesi ElevenLabs değil
- 1037 "The Eiffel Tower They Wanted to Destroy": 17 cümlenin 17'si **Google, Algieba** (`provider: google`). Panelde "Algieba · 17/17 · Google".
- Bu ses 30 Kasım'daki A2 sadeleştirmesinde üretildi (`EiffelRewrite_2026_11_30.sql`). Sonradan değiştiren bir betik yok.
- **Önemli:** Bu metin **A2 başlangıç yolculuğunun 1. durağı**, yani yeni A2 okurunun ilk metni.

## 2. Ölçüm

| | Google · 1037 (17 klip) | ElevenLabs · 1150 Basamaktaki Ekmek (ilk 12 / 48 klip) |
|---|---|---|
| Klip sonundaki sessizlik | 0–50 ms (ortanca ~10 ms) | 40–450 ms |
| Klip başındaki sessizlik | 40–80 ms | 10–360 ms |
| Son 10 ms'nin düzeyi | −16 ile −81 dB | −89 ile −113 dB (tam sessizlik) |
| **Ses sürerken kesilen klip** | **3:** 8 "Before the twenty years…" (−35 dB), **12 "The tower has one more secret: it changes size." (−16 dB)**, **15 (−16 dB)** | **0** |

- **"A tall antenna was useful." (1037, klip 10):** Ses kesilmemiş (son −68 dB), ama söz bittikten sonra yalnız ~10 ms kuyruk var. Tonlama inerken klip hemen bitiyor ve kesik gibi duyuluyor. Ardından gelen "And nobody…"nun başında da 50 ms var.
  - İki cümle arası toplam ≈ 0,3 sn (uygulamanın arası) + 0,06 sn ≈ **0,36 sn**. Mehmet'in "bu örnekten sonra kısa" dediği yer burası.
- **ElevenLabs (1150):** Örnekte kesik klip yok. Cümle arası (kuyruk + sonraki baş + 0,3 sn) ≈ 0,35–1,1 sn.
  - Dialog ve paragraf geçişleri tasarım gereği uzun.
  - **Bir sınır kısa:** klip 8 → 9 ≈ 0,35 sn. 3 Ara standardındaki 0,54 sn alt sınırın altında; editör kendi ölçüsüyle doğrulamalı.

## Sonuç
- Mehmet'in duyduğu erken bitiş **Google sesinde**, ElevenLabs kesicisinde değil. Kuyruk 43'teki "kesim kuralını değiştir" önerisi bu veriyle desteklenmiyor; **askıya alındı**.
- 1037'de 3 Google klibi gerçekten ses sürerken bitiyor; 10. klip kısa kuyruk yüzünden ani bitiyor.
- **Sınırlar:**
  - ElevenLabs tarafında 8 metnin yalnız birinin ilk 12 klibi ölçüldü.
  - Eşik bizim seçimimiz (−45 dB, göreli).
  - Uygulamanın 0,3 sn arası koddan değil, kuyruktaki 3 Ara notundan alındı.
