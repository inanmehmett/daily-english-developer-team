import 'dart:io';
import 'dart:ui' as ui;
import 'package:daily_english/features/auth/data/models/user_profile.dart';
import 'package:daily_english/features/avatar/avatar_store.dart';
import 'package:daily_english/features/journey/data/journey_models.dart';
import 'package:daily_english/features/journey/presentation/widgets/journey_finish_panel.dart';
import 'package:daily_english/l10n/generated/app_localizations.dart';
import 'package:flutter/material.dart';
import 'package:flutter/rendering.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';

void main() {
  testWidgets('panel', (tester) async {
    final bytes = File('assets/fonts/Inter.ttf').readAsBytesSync();
    await (FontLoader('Inter')..addFont(Future.value(ByteData.sublistView(bytes)))).load();
    SharedPreferences.setMockInitialValues({});
    await tester.runAsync(() async {
      AvatarStore.instance.resetForTests();
      await AvatarStore.instance.bind(UserProfile(id: 'r', userName: 'u', email: 'u@e.com',
          createdAt: DateTime(2026), updatedAt: DateTime(2026), isActive: true,
          avatarAnimal: 'tilki', avatarColor: 'gul', avatarSource: 'profil', avatarStage: 0));
    });
    final j = JourneyState.fromJson({'slug': 's', 'titleEn': 'G', 'titleTr': 'B', 'kind': 'starter',
      'cefrLevel': 'A1', 'freeStopCount': 4, 'completedCount': 0, 'currentPosition': 1,
      'isPremium': false, 'canUnlockToday': true, 'stops': [
        for (var i = 1; i <= 4; i++) {'position': i, 'readingTextId': 100 + i, 'title': 'Story $i',
          'subtitleTr': 'Hikâye $i', 'isFree': true, 'status': i == 1 ? 'Open' : 'Upcoming', 'nextHook': 'Baba maça yetişebilecek mi?'}]});
    tester.view.physicalSize = const Size(360, 640) * 2;
    tester.view.devicePixelRatio = 2;
    addTearDown(tester.view.reset);
    final key = GlobalKey();
    await tester.pumpWidget(RepaintBoundary(key: key, child: MaterialApp(
      theme: ThemeData(fontFamily: 'Inter'),
      locale: const Locale('tr'), localizationsDelegates: AppLocalizations.localizationsDelegates,
      supportedLocales: AppLocalizations.supportedLocales,
      home: Scaffold(backgroundColor: const Color(0xFF3A2A20), body: Padding(padding: const EdgeInsets.all(20),
        child: Align(alignment: Alignment.topCenter, child: JourneyFinishPanel(next: j.nextAfter(101)!)))))));
    for (var i = 0; i < 4; i++) {
      await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 250)));
      await tester.pump(const Duration(milliseconds: 400));
    }
    await tester.runAsync(() async {
      final img = await (key.currentContext!.findRenderObject()! as RenderRepaintBoundary).toImage(pixelRatio: 2);
      final png = await img.toByteData(format: ui.ImageByteFormat.png);
      File('/private/tmp/claude-501/s/303410686282/scratchpad/k18/sonra/8_360x640_bitis_paneli.png').writeAsBytesSync(png!.buffer.asUint8List());
    });
  });
}
