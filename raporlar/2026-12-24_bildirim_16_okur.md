# Ertesi gün bildirim almayan 16 kısa okur, nedenine göre (24 Ara 2026)

**Soru:** taban raporu soru 2 (`raporlar/2026-12-24_bildirim_taban.md`).
**Kimler:** son 30 günde kayıt olan müşteri hesapları. Okuma süresi toplam 20–119 sn, bitirdiği hikâye yok, ilk okuma gününün ertesi günü hiç bildirim almamış.
**Ne zaman:** 24 Ara 02:40 TR, salt okuma. Sayılan kod #86'dan önceki koddur; o günlerde hepsine eski kural uygulanıyordu.

| Neden | Okur | Not |
|---|---|---|
| Cihazda bildirim izni kapalı | 10 | Hepsi misafir. 9'u kayıt günü okudu, 1'i kayıttan 4 gün sonra. |
| Bildirim adresi (token) yok | 2 | İkisi de misafir; izin açık görünüyor ama token yazılmamış. |
| İzin ve token var, uygunluk kuralı yüzünden gitmedi | 4 | Hepsi kayıt günü akşam okudu (20:52–23:08). |
| **Toplam** | **16** | |

## İzni ve tokeni olan 4 okur
- **Neden gitmedi:** aktivasyon kuralı yeni okuru "hiç okumamış" sayıyordu (`LastActivityDate < CreatedAt`). Bu dördü kayıt günü okuduğu için 1. gün aktivasyon adayı olmadılar.
- **Ne zaman ilk bildirim aldılar:** dördüne de ilk bildirim 2. gün gitti, seri başlatma bildirimi (StreakStart). Neden 1. gün değil de 2. gün gittiği kesin değil; **hipotez:** seri sayımı ilk günün okumasını ertesi gün görüyor.
- **#86'dan sonra:** dördünün de yarım bir hikâyesi var. Yeni kuralla bu okura ilk 72 saatte "kaldığın yer" gider.
- Bu dört okurun hepsi sonradan 4–8 bildirim aldı. Hiçbiri kısa okumadan sonra hikâye bitirmedi.

## Sonuç
- 16 okurun 12'sine kodla ulaşılamaz: izin kapalı ya da token yok. Hepsi misafir.
- Taban raporunda Android'de 190 hesapta izin kapalı kayıtlı. Bu, uygulamada izin isteğinin hangi anda sorulduğu sorusuna bağlanıyor; mobil sürüm planındaki "misafirde bildirim izni" sayımı bu soruyu cevaplar.
- Kalan 4 okurun boşluğu #86 ile kapandı. Doğrulama, yeni kayıt olanlarda ilk 72 saatte gidecek bildirimle yapılacak (bildirim V2 ölçüm takvimi).
