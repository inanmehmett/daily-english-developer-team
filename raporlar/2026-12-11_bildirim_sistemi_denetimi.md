# Bildirim sistemi denetimi: metinlerden önce sistem doğru mu? (11 Ara 2026 gece)
**İsteyen:** Mehmet, 22:11: "Bildirim sistemi çok iyi planlandı mı, ondan emin olalım, sonra uygulama."
**Kaynak:** `NotificationDispatchService.cs`, `NotificationCandidate.cs`, `PushText.cs`, `PushEffectivenessReport.cs` (Mehmet'in bilgisayarı, 11 Ara); panel `/api/AdminAnalytics/retention/push` (son 30 gün); `raporlar/2026-12-10_bildirim_tutma_grubu_tasarim.md`. **Kadro:** Nate (ölçüm), BJ (davranış), Kent (kod), Paul (metin), Nassim (itiraz).

## 1. Sağlam olanlar (dokunulmaz)
| Kural | Kodda | Dayanak |
|---|---|---|
| Günde en çok 1 bildirim, kullanıcının yerel gününe göre | ✅ | Apple: aynı şey için çoklu bildirim kapattırır |
| Sessiz saat: yerel 09–23 dışında hiçbir şey | ✅ | |
| Saat kişiye göre: seri akşam (seçilen ya da 20:00), diğerleri seçtiği çalışma saati, yoksa en çok okuduğu saat; seçilmemiş saatte en geç 21:00 | ✅ | Leanplum: kullanıcının açma eğilimli saatinde gönderim %5,3 vs saat dilimine göre toplu %1,7 |
| Öncelik: deneme uyarısı > seri onarımı > geri kazanımın 3/7. günü > seri > … > günlük hatırlatma | ✅ | |
| Üst üste 3 cevapsız bildirimden sonra susma; uygulamayı açınca sayaç sıfırlanır | ✅ | Ölçümle konmuş (72 kişi 5+ gün üst üste almıştı) |
| "Son hatırlatma"dan sonra gerçekten susma | ✅ | Söz tutulur |
| Telefon izni kapalıysa gönderilmez, kategori tercihine uyulur, gitmeyen bildirim sayılmaz | ✅ | |
| Her gönderimde tür ve metin anahtarı kaydı | ✅ | Ölçümün temeli |

## 2. Eksikler (metinlerle birlikte ya da önce düzelmeli)
| # | Eksik | Veri | Karar |
|---|---|---|---|
| E1 | **Şablon dönüşümü yok.** Her tür her gün aynı metni gönderiyor (yalnız günlük hatırlatmada a/b/c var). | Duolingo KDD 2020: tekrar eden şablon etkisini kaybediyor, yeni şablon daha etkili | Yeni metinlerle birlikte: tür başına 2 hâl, son gönderilen tekrar edilmez, anahtar hâl başına kaydedilir |
| E2 | **Bildirimin etkisini bilmiyoruz.** Rakamlar "bildirim alanın kaçı döndü"yü söylüyor, "bildirim olmasa kaçı dönerdi"yi söylemiyor. | Seri bildirimi alanların %39'u döndü; ama bunlar zaten her gün gelen insanlar | **Tutma grubu** (10 Ara tasarımı): kişilerin %20'sine 4 hafta hatırlatma bildirimi gitmez (deneme ve seri onarımı hep gider); 24 saat ve 7 gün dönüşü karşılaştırılır. Yeni metinlerle aynı gün başlar |
| E3 | **Ulaşma ölçümü güvenilmez.** 30 günde 2.766 gönderimin yalnız ~300'ü "cihaza ulaştı" kaydı almış (%11). | Ulaşma kaydı istemci 46+ sürümde; iOS'ta uygulama kapalıyken kayıt düşmüyor olabilir | Editör ayırır: platform ve sürüme göre ulaşma kaydı; ulaşmayanların ne kadarı gerçekten ulaşmadı (FCM hata/teslim raporu). Açılma oranı paydası buna göre düzelir |
| E4 | **Geri kazanım en çok giden, en az işe yarayan tür.** | 821 gönderim, %1,7 dokunma, 24 saatte %2 okuma | Kodda 3/7/14. gün; 10 Ara kararı 3. ve 7. gün, sonra son not. 14. gün kalkar, 7. gün "son hatırlatma" olur |
| E5 | **Günlük hatırlatma zayıf.** | 234 gönderim, %1,3 dokunma | Yalnız hatırlatma saatini **kendisi seçmiş** kişiye gider; seçmemişe öğrenilen saatte gitmez (o saatte zaten başka türler aday). Hipotez: 4 hafta sonra bakılır |
| E6 | **İlk adım (hiç okumamış yeni hesap) zayıf.** | 402 gönderim, %1 dokunma, %2,7 okuma | Günler (1/3/7) kalır; metin değişiyor (E7, E9, E10). Asıl kaldıraç bildirim değil ilk açılış (ayrı iş) |
| E7 | **Ulaşabildiğimiz kişi az.** | Android'de deneme kullanıcılarının %56'sında bildirim izni yok (kuyruk 53.4 verisi); tüm kullanıcılar için oran bilinmiyor | Editör sayar: platforma göre izin oranı. İzin isteme anı: ilk okumayı bitirip seri başladığında ("Serin başladı" kutlamasında "Yarın hatırlatayım mı?"). Onboarding'e ekran eklenmez. Uygulama sürümü 52 |
| E8 | **Kararlaştırılmış ama yazılmamış:** dizi devamı türü, haftalık rapor bildirimi, "tek bildirim, iki bilgi" | 10 Ara kararı | Yeni metinlerle aynı iş |
| E9 | **En iyi aday saati gelmeden alttakiler bekliyor.** Seçim saatten önce yapılıyor: serisi olan kişiye gün içinde kelime ya da quiz bildirimi hiç gitmiyor, akşam seri gidiyor. | Bilerek böyle (günde 1) | Değişmez; "iki bilgi" kuralı alttaki işi seri bildiriminin gövdesine taşır |

## 3. Turlar
- **Nate:** Metin değişikliği, dönüşüm ve tutma grubu aynı gün başlarsa ölçülebilir mi? Evet: tutma grubu "bildirim var/yok"u ölçer (metinden bağımsız); hâller kendi içinde karşılaştırılır. Taban: yeni metinden önceki 14 gün, tür başına. Olay kaybı düzeltmesi (kuyruk 48) yayına çıkmadıysa tabanın olay bazlı kısmı karşılaştırılmaz; sunucu kayıtları (okuma etkinliği) esas.
- **BJ:** İzin isteği için en doğru an, insanın kendi isteğini dile getirdiği an: seri başladığında yarına bir istek doğuyor. Uygulama açılışında istenen izin reddediliyor.
- **Kent:** Sunucu tarafı (dönüşüm, tutma grubu, geri kazanım günleri, günlük hatırlatma kuralı, yeni türler, metinler) tek iş, 1,5–2 gün. İzin anı uygulama tarafı, sürüm 52.
- **Nassim (şerh):** %20 tutma grubu, 4 hafta boyunca bu kişilere seri bildirimi de gitmeyecek mi? **Kabul:** seri (E2) ve seri onarımı (E3) tutma grubunda da gider; seriyi kaybettirmek etik değil ve Mehmet'in seri kararıyla çelişir. Ölçülen: diğer bütün hatırlatmalar. Bu, gücü biraz düşürür; süre 5 hafta.
- **Nassim (şerh 2):** Bu kadar değişiklik bir kerede. **Kısmen kabul:** sunucu işleri tek yayın; izin anı ayrı sürümde.

## 4. Sonuç
Sistemin iskeleti sağlam: tavan, saat, öncelik, susma kuralları doğru kurulmuş. Eksik olan **ölçüm** (etkisini ve ulaşmayı bilmiyoruz), **çeşitlilik** (aynı metin) ve **erişim** (izin). Metinler bu üçüyle birlikte yayına çıkar.

## 5. Editöre iş (kuyruk 67; 66 ile tek yayın)
1. Şablon dönüşümü ve hâl anahtarları (`raporlar/2026-12-11_bildirim_sesi_yeniden.md` §8).
2. Tutma grubu: `hash(UserId) % 100 < 20`, 5 hafta; E2, E3, deneme ve son hatırlatmalar hariç her tür gitmez; `PushNotificationLogs`'a "tutuldu" kaydı (gönderilmeyen aday), rapor sorgusu.
3. Ulaşma ölçümü: platform/sürüm dökümü; FCM teslim sonucu; panelde açılma oranı ulaşana göre.
4. Geri kazanım: 14. gün kalkar; 7. gün son hatırlatma.
5. Günlük hatırlatma: yalnız saatini seçmiş kişiye.
6. Dizi devamı, haftalık rapor, "iki bilgi" (≤45 karakter).
7. İzin oranı sayımı (platforma göre). İzin anı ayrı iş, sürüm 52 (kuyruğa ekip ekleyecek, tasarımı Don ve Dieter).
8. Yayın Mehmet'in "yap"ıyla; yayından önce 14 günlük taban kaydı alınır.


## 6. Karar (Mehmet 22:14): "Hatırlatma gönderilsin. Test için kullanıcı kaybı riski almayalım."
- **Tutma grubu iptal.** Herkes bildirimini alır. E2 satırı ve §5 madde 2 uygulanmaz.
- Etki yine de kabaca okunur (Nate), kesin değil:
  1. Önce/sonra: yeni sistemden önceki 14 günle sonraki 4 hafta, tür başına 24 saatte okuma oranı (sunucu kayıtları).
  2. Hâller kendi içinde: aynı türün iki hâli aynı kitleye dönüşümlü gittiği için birbirine karşı adil karşılaştırılır.
  3. Kendiliğinden oluşan karşılaştırma: bildirim izni kapalı olanlar zaten bildirim almıyor. Onlarla izni açık olanların dönüşü karşılaştırılır; iki grup aynı insanlar değil (izin veren daha istekli), o yüzden yalnız yön gösterir.
