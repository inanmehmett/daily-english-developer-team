# Kalite kontrolü, parti 3 (B1–C1, 56 tekil metin) · 4 Ara 2026

**Durum: canlıya yazıldı (4 Ara ~16:00).** Metinler kapalı kalıyor.

- **Okuma:** 56 metin, hafif kontrol (kör okur → uzman → bağımsız göz). 17 metin olduğu gibi geçti, 38'inde küçük düzeltme, 1'inde karar yazılmamış (önerileri tek tek değerlendirildi). 74 öneriden 44'ü uygulandı, 30'u reddedildi.
- **Olgu:** 38 metinde web doğrulaması, 90 iddia. 16 cümle düzeltildi; editör ikisini yeniden yazdı:
  - 1167 (saat dilimleri): Curtis v March davası tersine anlatılmıştı; yeni cümle "duruşma demiryolu saatiyle başladı, üst mahkeme yerel saat dedi ve yeniden yargılama istedi".
  - Alkmaar peynir pazarı ziyaretçisi: "yaklaşık yüz bin" → "iki yüz bine yakın" (kaynak 180.000).
  - Diğer örnekler: nostalgia Latince değil Yunanca; Altamira ziyareti "birkaç dakika" değil ~40 dakika; Hollanda'da pompa istasyonu 3.000 değil 5.000'den fazla; Rorschach'ın lakabı Zürih'te değil Schaffhausen'de.
  - 21 "yaklaşık" bulgu öneri olmadan bırakıldı (yön doğru, okuru yanıltmıyor).
- **Quiz:** 10 açıklama yeni cümleye uyduruldu; 7161'in sorusu "Latin word nostalgia" → "word nostalgia" (cevap değişmedi).
- **Balonlar:** değişen cümlelerin 62 balonu yeni anahtara taşındı (`Source = eylul-parti3-1204`), 17'si eşleşmediği için düştü.
- **Betik:** `MigrationScripts/EylulParti3Metin_2026_12_04.sql`: 36 metin, 10 soru, 62 balon. Geri alma `_REVERT`, yedek `_Backup_EylulParti3Metin_*_2026_12_04`. Doğrulama: 1167'nin md5'i yerel son hâliyle aynı, 7161 güncel, 62 balon var, metinler kapalı.
- **Veri:** `~/DailyEnglish-kapak/kalite/parti3/` (`son/`, `olgu/`, `olgu_uygulanan.tsv`, `olgu_elle.tsv`, `expl_final.json`, `tasinan.json`).
- **Açık:** düşen 17 balon ve yeni cümleler için gloss partisi (tur07), metinler açılmadan önce yapılmalı.
