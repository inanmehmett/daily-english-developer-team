# Mac'te yer açma · ölçüm (silme yok) · 17 Ara

Kuyruk T00000000000000 A.1. **Hiçbir şey silinmedi.**

**Durum:** veri bölümü 228 GB, 196 GB dolu, **6,9 GB boş (%97)**.

Kabaca nereye gidiyor: ev klasörü ~95 GB, simülatör çalışma ortamları 33,7 GB (ev klasörünün dışında), Homebrew 16 GB, uygulamalar 10 GB. Kalanı macOS.

## En büyük kalemler

| Kalem | Boyut | Ne | Silinirse | Sınıf |
|---|---|---|---|---|
| Simülatör iOS 18.2 (22C150) | 8,1 GB | Hiç kullanılmamış, cihazı yok | Xcode'dan yeniden indirilir | **Güvenli** |
| Simülatör iOS 18.3.1 (22D8075) | 8,1 GB | Hiç kullanılmamış, cihazı yok | Yeniden indirilir | **Güvenli** |
| Simülatör iOS 26.1 (23B86) | 9,7 GB | Cihazı yok, ama "son kullanım" bugün 12:42 (derleme araçları dokunmuş olabilir) | Yeniden indirilir | Sor |
| Simülatör iOS 26.2 (23C54) | 7,8 GB | 12 cihazın hepsi bunda (SE3 dahil) | — | Dokunma |
| `Flutter/.dart_tool` | 5,4 GB | Derleme ve build_runner ara dosyaları | `flutter pub get` ve ilk derlemede yeniden oluşur (ilk derleme yavaşlar) | **Güvenli** |
| Claude masaüstü `vm_bundles` | 13 GB | Claude uygulamasının sanal makinesi | Uygulama yeniden indirir; açık oturumları etkileyebilir | Sor |
| `~/Desktop/Video-Kurgu` | 13 GB | Ham çekim 6,8, projeler 3,3, arşiv 1,2 GB | Kişisel | Dokunma |
| Android SDK (`/opt/homebrew/share/android-commandlinetools`) | 9,0 GB | system-images 3,8, ndk 2,4, emülatör 1,1 GB | Play ekranları ve Android derlemesi için gerekli | Sor |
| iOS DeviceSupport (iPhone14,5 26.6.1) | 5,5 GB | Mehmet'in telefonu | Silinirse ~10 GB yeniden kopyalanır (bellek kuralı) | **Dokunma** |
| `~/DailyEnglish-kapak` | 5,2 GB | Kapak ve kalite hattı | — | Dokunma |
| `~/Downloads/TESOL` | 2,6 GB | Portfolyo videoları (mükerrerler aşağıda) | Kişisel | Dokunma |
| Flutter SDK (`~/flutter` 4,1 + Homebrew 3,8 GB) | 7,9 GB | İki ayrı Flutter kurulumu | Hangisinin kullanıldığı doğrulanmadan dokunulmaz | Sor |

## İstenen diğer ölçümler

| Kalem | Boyut | Sınıf |
|---|---|---|
| Xcode DerivedData | 1,1 GB | **Güvenli** |
| Xcode Archives | 386 MB: 1.0.5+52 (193 MB) ve 1.0.5+51 (193 MB), ikisi de 12 Ara | Sor (52 kalır; 51 mağazaya hiç çıkmadı) |
| CoreSimulator/Devices | 2,4 GB; `simctl delete unavailable` için 0 cihaz | — |
| `~/Library/Caches` | 989 MB (Google 392, SiriTTS 261, CocoaPods 65 MB) | Sor |
| `~/.gradle` 1,1 GB · `~/.pub-cache` 1,0 GB · `~/.npm` 134 MB · `~/.cocoapods` 16 MB · `~/.android` 4 MB | Yeniden indirilir | Sor |
| `~/.cache` 1,5 GB (tamamı `torch`) | Kimin kullandığı belli değil (whisper ya da rembg olabilir) | Sor |
| `Flutter/build` 295 MB · `DailyEnglish/bin` 280 MB · `DailyEnglish/obj` 154 MB | Derlemede yeniden oluşur | **Güvenli** |
| `~/backups` 5 MB · `~/DailyEnglish-backups` 10 MB · `~/DailyEnglish-quiz-fix` 30 MB | — | Dokunma |
| `~/whisper-models` 1,5 GB · `~/.u2net` 1,1 GB (rembg, avatar kesimi) | — | Dokunma |
| `~/Movies` 557 MB; Downloads'ta 500 MB üstü tek dosya yok | — | Dokunma |

## Çalışma ağaçları
Hepsinde değişiklik yok, push edilmemiş commit yok, dalları uzakta var. `git worktree remove` ile güvenli:

| Klasör | Dal | Boyut |
|---|---|---|
| Flutter-b51 | chore/release-1.0.5-52 | 898 MB |
| DailyEnglish-k51 | feat/lifecycle-radar | 700 MB |
| DailyEnglish-k65 | ayrık HEAD 3eb7cad2 (origin/master'da) | 279 MB |
| DailyEnglish-covers-a1 | feat/a1-starter-covers | 278 MB |
| DailyEnglish-k67 | feat/push-voice-k66-k67 | 277 MB |
| Flutter-k49 / k51 / k54 | (üçü de push edilmiş) | 80'er MB |
| Flutter_clean | feature/reader-improvements (ayrı klon) | 24 MB |
| ~~Flutter-box~~ | editörün açık işi (#33–#36) | **kalır** |

## Mükerrer dosyalar (Downloads, Desktop, Movies, Pictures; 1 MB üstü)
- 47 boyut grubu tarandı. Fazladan kopyaların toplamı ~1,5 GB.
- En büyükleri TESOL'da: aynı ders videosu "1 - YÜKLENECEK", "3 - ARŞİV (dokunma)/Eski portfolyo kopyası" ve "Yedek" klasörlerinde 2–4 kez duruyor (en büyük grup 179 MB × 3).
- Reel çıktıları hem `02_Projeler/.../cikti` hem `04_Yayina-Hazir` klasöründe (15–24 MB).
- Birkaç reel hem Downloads hem `99_Arsiv` klasöründe.
- Tam liste: editörün geçici klasöründe, istenirse dosyaya yazılır.
- **Sınıf: Dokunma.** Yalnız Mehmet tek tek onaylarsa Çöp Kutusu'na taşınır.

## Özet
| Sınıf | Kalemler | Kazanç |
|---|---|---|
| **Güvenli** | iOS 18.2 ve 18.3.1 ortamları, `Flutter/.dart_tool`, DerivedData, build/bin/obj, 9 çalışma ağacı | **~26 GB** (6,9 → ~33 GB boş) |
| Sor | iOS 26.1 ortamı 9,7 · Claude VM 13 · Android SDK parçaları · önbellekler ~5 · Archive 51 0,2 GB | ~10–30 GB |
| Dokunma | DeviceSupport, yedekler, modeller, kapak hattı, kişisel videolar, mükerrerler | — |

Sıradaki adım: Mehmet "güvenli" sınıfı onaylarsa yalnız o sınıf silinir; önce ve sonra boş alan buraya yazılır.

## Silme (17 Ara, Mehmet: "evet, güvenli sınıfı sil")
**Boş alan önce 7,05 GB, sonra 14,8 GB.**

| Kalem | Durum |
|---|---|
| 9 çalışma ağacı (`git worktree remove`, Flutter_clean klonu silindi) | Silindi |
| Xcode DerivedData, `DailyEnglish/bin` ve `obj` | Silindi |
| iOS 18.2 ve 18.3.1 simülatör ortamları | `simctl` listesinden çıktı. **Dosyaları duruyor (16,8 GB):** `/System/Library/AssetsV2/com_apple_MobileAsset_iOSSimulatorRuntime/` altında `3ee34d77…asset` (22C150) ve `fb8de9a3…asset` (22D8075). Silmek root ister; Mehmet `sudo` ile siler. |
| `Flutter/.dart_tool` (5,4 GB) ve `Flutter/build` | **Atlandı:** başka bir oturumun `flutter run` süreci (16 Ara'dan beri) bu klasörde çalışıyor. O süreç kapanınca silinebilir. |

## 18 Ara ek (editör)
- Diğer oturumun `flutter run` süreci Mehmet'in isteğiyle kapatıldı (2 gündür açıktı).
- `Flutter/.dart_tool` (5,5 GB) ve `Flutter/build` (1,1 GB) silindi. İkisi de yeniden oluşur: ilk `flutter pub get` ve derlemede.
- Boş alan 4,3 GB → 11Gi.
