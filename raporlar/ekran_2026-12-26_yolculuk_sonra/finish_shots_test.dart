// Review screenshots only; not committed.
import 'dart:io';
import 'dart:ui' as ui;

import 'package:daily_english/core/widgets/remote_image.dart';
import 'package:daily_english/features/auth/data/models/user_profile.dart';
import 'package:daily_english/features/avatar/avatar_store.dart';
import 'package:daily_english/features/journey/data/journey_models.dart';
import 'package:daily_english/features/journey/presentation/widgets/journey_finish_panel.dart';
import 'package:daily_english/features/reader/data/models/book_model.dart';
import 'package:daily_english/features/reader/presentation/widgets/chapter_finish_view.dart';
import 'package:daily_english/features/reader/presentation/widgets/finish_scene_variant.dart';
import 'package:daily_english/l10n/generated/app_localizations.dart';
import 'package:flutter/material.dart';
import 'package:flutter/rendering.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';

const _sample =
    '/Users/mehmetinan/Projects/github/daily-english-developer-team/raporlar/2026-12-24_yasayan_yolculuk_ornek';

JourneyState _journey() => JourneyState.fromJson({
      'slug': 'starter-a1', 'titleEn': 'Getting Started', 'titleTr': 'Başlangıç',
      'kind': 'starter', 'cefrLevel': 'A1', 'freeStopCount': 4,
      'completedCount': 1, 'currentPosition': 2, 'isPremium': false,
      'canUnlockToday': true,
      'stops': [
        {'position': 1, 'readingTextId': 101, 'title': 'Bread, ketchup and Mum', 'subtitleTr': 'Akşam Ne Yedin?', 'isFree': true, 'status': 'Completed',
         'nextHook': 'Mia bir masal daha istiyor. Baba maça yetişebilecek mi?'},
        {'position': 2, 'readingTextId': 102, 'title': 'Dad has ten minutes', 'subtitleTr': 'Bir Masal Daha', 'isFree': true, 'status': 'Open', 'imageUrl': 'https://x/story.jpg'},
        {'position': 3, 'readingTextId': 103, 'title': 'A box, a desk, two shoes', 'subtitleTr': 'Bisküvileri Kim Yedi?', 'isFree': true, 'status': 'Upcoming'},
        {'position': 4, 'readingTextId': 104, 'title': 'One minute, Nina', 'subtitleTr': 'Işıklar Söndü', 'isFree': true, 'status': 'Upcoming'},
      ],
    });

BookModel _book() => BookModel(
      id: '102', title: 'Dad has ten minutes', author: 'a', content: '',
      textLevel: 'A1', textLanguage: 'EN', translationLanguage: 'TR',
      estimatedReadingTimeInMinutes: 2, isActive: true,
      imageUrl: 'https://x/story.jpg',
      createdAt: DateTime(2026), updatedAt: DateTime(2026));

void main() {
  final out = Platform.environment['SHOTS_OUT'] ?? '/tmp/journey_shots';
  setUpAll(() async {
    for (final (family, file) in [
      ('Inter', 'assets/fonts/Inter.ttf'),
      ('Lora', 'assets/fonts/Lora.ttf'),
      ('MaterialIcons', '/opt/homebrew/share/flutter/bin/cache/artifacts/material_fonts/MaterialIcons-Regular.otf'),
    ]) {
      await (FontLoader(family)..addFont(Future.value(ByteData.sublistView(File(file).readAsBytesSync())))).load();
    }
    final covers = <String, MemoryImage>{};
    RemoteImage.debugProvider = (url) {
      final name = url.split('/').last;
      return covers[name] ??= MemoryImage(File('$_sample/$name').readAsBytesSync());
    };
    Directory(out).createSync(recursive: true);
  });

  for (final (label, size, top) in const [('360x640', Size(360, 640), 24.0), ('375x667', Size(375, 667), 20.0)]) {
    testWidgets('finish $label', (tester) async {
      SharedPreferences.setMockInitialValues({});
      await tester.runAsync(() async {
        AvatarStore.instance.resetForTests();
        await AvatarStore.instance.bind(UserProfile(id: 'r', userName: 'u', email: 'u@e.com',
            createdAt: DateTime(2026), updatedAt: DateTime(2026), isActive: true,
            avatarAnimal: 'tilki', avatarColor: 'gul', avatarSource: 'profil', avatarStage: 0));
      });
      tester.view.physicalSize = size * 3;
      tester.view.devicePixelRatio = 3;
      addTearDown(tester.view.reset);
      final key = GlobalKey();
      await tester.pumpWidget(RepaintBoundary(key: key, child: MaterialApp(
        debugShowCheckedModeBanner: false,
        theme: ThemeData(fontFamily: 'Inter'),
        locale: const Locale('tr'),
        localizationsDelegates: AppLocalizations.localizationsDelegates,
        supportedLocales: AppLocalizations.supportedLocales,
        home: Scaffold(body: Column(children: [
          SizedBox(height: top),
          Expanded(child: SingleChildScrollView(child: ChapterFinishView(
            variant: FinishSceneVariant.ceremony,
            label: 'HİKÂYEYİ BİTİRDİN',
            title: '“Akşam Ne Yedin?” bitti.',
            subtitle: null,
            emphasis: '“Akşam Ne Yedin?”',
            stat: '+10 XP · Çaylak olmana az',
            shareLabel: 'Paylaş',
            onShare: () {},
            streakDays: 1,
            storyWordTotal: 2,
            primaryLabel: 'Sıradaki hikâye',
            secondaryLabel: 'Şimdilik bu kadar',
            quizLabel: 'Bu hikâyenin quizini çöz',
            onQuiz: () {},
            onPrimary: () {},
            onOpenNotebook: () {},
            onSecondary: () {},
            nextReading: JourneyFinishPanel(next: _journey().nextAfter(101)!, book: _book()),
          ))),
        ])),
      )));
      for (var i = 0; i < 8; i++) {
        await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 250)));
        await tester.pump(const Duration(milliseconds: 400));
      }
      await tester.runAsync(() async {
        final img = await (key.currentContext!.findRenderObject()! as RenderRepaintBoundary).toImage(pixelRatio: 2);
        final png = await img.toByteData(format: ui.ImageByteFormat.png);
        File('$out/9_${label}_bitis_sahnesi.png').writeAsBytesSync(png!.buffer.asUint8List());
      });
    });
  }
}
