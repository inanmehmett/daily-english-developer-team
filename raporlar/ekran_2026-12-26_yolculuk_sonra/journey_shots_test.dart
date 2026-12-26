// Review screenshots only; not committed. Run with
// SHOTS_OUT=<dir> flutter test test/zz_shots/journey_shots_test.dart
import 'dart:io';
import 'dart:ui' as ui;

import 'package:daily_english/core/services/first_experience_flags.dart';
import 'package:daily_english/core/widgets/remote_image.dart';
import 'package:daily_english/features/auth/data/models/user_profile.dart';
import 'package:daily_english/features/avatar/avatar_store.dart';
import 'package:daily_english/features/journey/data/journey_models.dart';
import 'package:daily_english/features/journey/data/journey_service.dart';
import 'package:daily_english/features/journey/presentation/pages/journey_page.dart';
import 'package:daily_english/l10n/generated/app_localizations.dart';
import 'package:flutter/material.dart';
import 'package:flutter/rendering.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';

const _sample =
    '/Users/mehmetinan/Projects/github/daily-english-developer-team/raporlar/2026-12-24_yasayan_yolculuk_ornek';

class _Journeys implements JourneyService {
  _Journeys(JourneyState journey) : state = ValueNotifier(journey);
  @override
  final ValueNotifier<JourneyState?> state;
  @override
  final ValueNotifier<bool> unavailable = ValueNotifier(false);
  @override
  Future<JourneyState?> load() async => state.value;
  @override
  void track(String action, JourneyState? journey, JourneyStop? stop,
      {Map<String, dynamic> extra = const {}}) {}
  @override
  dynamic noSuchMethod(Invocation invocation) => null;
}

const _starter = [
  ('Bread, ketchup and Mum', 'Akşam Ne Yedin?',
      'Annesi telefonda. Leo’nun yemeği ekmek ve ketçap.', 'dinner.jpg', 2),
  ('Dad has ten minutes', 'Bir Masal Daha',
      'Mia bir masal daha istiyor. Baba maça yetişebilecek mi?', 'story.jpg', 2),
  ('A box, a desk, two shoes', 'Bisküvileri Kim Yedi?',
      'Nora bu akşam eve gitmiyor. Masasının altında bekleyecek.',
      'biscuits.jpg', 3),
  ('One minute, Nina', 'Işıklar Söndü',
      'Nina bir şey anlatacaktı. Paul yine “Bir dakika” dedi.', 'lights.jpg', 3),
];

JourneyState _journey(List<String> statuses,
    {String kind = 'starter', int? current, int completedToday = 0}) {
  final stops = [
    for (var i = 0; i < statuses.length; i++)
      {
        'position': i + 1,
        'readingTextId': 100 + i,
        'title': _starter[i % 4].$1,
        'subtitleTr': _starter[i % 4].$2,
        'hookTr': _starter[i % 4].$3,
        'imageUrl': 'https://x/${_starter[i % 4].$4}',
        'estimatedMinutes': _starter[i % 4].$5,
        'level': 'A1',
        'isFree': statuses[i] != 'Premium',
        'status': statuses[i],
      },
  ];
  return JourneyState.fromJson({
    'slug': kind == 'starter' ? 'starter-a1' : 'cafe-a1',
    'titleEn': kind == 'starter' ? 'Getting Started' : 'Cafe Stories',
    'titleTr': kind == 'starter' ? 'Başlangıç' : 'Kafe Hikâyeleri',
    'kind': kind,
    'cefrLevel': 'A1',
    'freeStopCount': 4,
    'completedCount': statuses.where((s) => s == 'Completed').length,
    'completedTodayCount': completedToday,
    'currentPosition': current,
    'isPremium': false,
    'canUnlockToday': true,
    'stops': stops,
  });
}

void main() {
  final out = Platform.environment['SHOTS_OUT'] ?? '/tmp/journey_shots';

  setUpAll(() async {
    for (final (family, file) in [
      ('Inter', 'Inter.ttf'),
      ('Lora', 'Lora.ttf'),
      ('MaterialIcons', '/opt/homebrew/share/flutter/bin/cache/artifacts/material_fonts/MaterialIcons-Regular.otf'),
    ]) {
      final bytes = File(file.startsWith('/') ? file : 'assets/fonts/$file')
          .readAsBytesSync();
      await (FontLoader(family)
            ..addFont(Future.value(ByteData.sublistView(bytes))))
          .load();
    }
    final covers = <String, MemoryImage>{};
    RemoteImage.debugProvider = (url) {
      final name = url.split('/').last;
      return covers[name] ??=
          MemoryImage(File('$_sample/$name').readAsBytesSync());
    };
    Directory(out).createSync(recursive: true);
  });

  Future<void> bindReader(int stage) async {
    AvatarStore.instance.resetForTests();
    await AvatarStore.instance.bind(UserProfile(
      id: 'reader',
      userName: 'u',
      email: 'u@example.com',
      createdAt: DateTime(2026),
      updatedAt: DateTime(2026),
      isActive: true,
      avatarAnimal: 'tilki',
      avatarColor: 'gul',
      avatarSource: 'profil',
      avatarStage: stage,
    ));
  }

  Future<void> shoot(WidgetTester tester, String name, JourneyState journey,
      {required Size size, int stage = 0, bool firstVisit = false}) async {
    SharedPreferences.setMockInitialValues({});
    FirstExperienceFlags.instance.resetForTests();
    if (!firstVisit) {
      await tester.runAsync(
          () => FirstExperienceFlags.instance.markDone(HintIds.journeyWelcome));
    }
    await tester.runAsync(() => bindReader(stage));
    tester.view.physicalSize = size * 3;
    tester.view.devicePixelRatio = 3;
    tester.view.padding = const FakeViewPadding(top: 47 * 3, bottom: 34 * 3);
    addTearDown(tester.view.reset);
    final boundary = GlobalKey();
    await tester.pumpWidget(RepaintBoundary(
      key: boundary,
      child: MaterialApp(
        debugShowCheckedModeBanner: false,
        theme: ThemeData(fontFamily: 'Inter'),
        locale: const Locale('tr'),
        localizationsDelegates: AppLocalizations.localizationsDelegates,
        supportedLocales: AppLocalizations.supportedLocales,
        builder: (context, child) => MediaQuery(
          data: MediaQuery.of(context).copyWith(disableAnimations: true),
          child: child!,
        ),
        home: JourneyPage(
          source: 'onboarding',
          journeys: _Journeys(journey),
          readerName: () async => 'Elif',
        ),
      ),
    ));
    for (var i = 0; i < 3; i++) {
      await tester.runAsync(() => Future<void>.delayed(
          const Duration(milliseconds: 300)));
      await tester.pump(const Duration(milliseconds: 100));
    }
    for (var i = 0; i < 6; i++) {
      await tester.runAsync(() => Future<void>.delayed(
          const Duration(milliseconds: 250)));
      await tester.pump(const Duration(milliseconds: 50));
    }
    await tester.pump(const Duration(milliseconds: 100));
    await tester.pump(const Duration(milliseconds: 100));
    expect(tester.takeException(), isNull);
    await tester.runAsync(() async {
      final render = boundary.currentContext!.findRenderObject()!
          as RenderRepaintBoundary;
      final image = await render.toImage(pixelRatio: 2);
      final png = await image.toByteData(format: ui.ImageByteFormat.png);
      File('$out/$name.png').writeAsBytesSync(png!.buffer.asUint8List());
    });
  }

  testWidgets('full road 1/4', (t) async {
    await shoot(t, '6_tum_yol_1of4',
        _journey(['Completed', 'Available', 'Upcoming', 'Upcoming'],
            current: 2),
        size: const Size(390, 1900));
  });
  testWidgets('full road 10', (t) async {
    await shoot(
        t,
        '7_tum_yol_10_durak',
        _journey([
          'Completed', 'Completed', 'Completed', 'Available', 'Upcoming',
          'Upcoming', 'Upcoming', 'Upcoming', 'Premium', 'Premium',
        ], kind: 'level', current: 4),
        size: const Size(390, 2300),
        stage: 2);
  });

  const sizes = {'390x844': Size(390, 844), '360x640': Size(360, 640)};
  for (final MapEntry(key: label, value: size) in sizes.entries) {
    testWidgets('0/4 $label', (t) async {
      await shoot(t, '1_${label}_0of4',
          _journey(['Available', 'Upcoming', 'Upcoming', 'Upcoming'],
              current: 1),
          size: size,
          firstVisit: true);
    });
    testWidgets('1/4 $label', (t) async {
      await shoot(t, '2_${label}_1of4',
          _journey(['Completed', 'Available', 'Upcoming', 'Upcoming'],
              current: 2),
          size: size);
    });
    testWidgets('2/4 $label', (t) async {
      await shoot(t, '3_${label}_2of4',
          _journey(['Completed', 'Completed', 'Available', 'Upcoming'],
              current: 3),
          size: size,
          stage: 1);
    });
    testWidgets('tomorrow $label', (t) async {
      await shoot(t, '4_${label}_hak_bitti',
          _journey(['Completed', 'Tomorrow', 'Upcoming', 'Upcoming'],
              current: 2, completedToday: 1),
          size: size);
    });
    testWidgets('ten stops $label', (t) async {
      await shoot(
          t,
          '5_${label}_10_durak',
          _journey([
            'Completed',
            'Completed',
            'Completed',
            'Available',
            'Upcoming',
            'Upcoming',
            'Upcoming',
            'Upcoming',
            'Premium',
            'Premium',
          ], kind: 'level', current: 4),
          size: size,
          stage: 2);
    });
  }
}
