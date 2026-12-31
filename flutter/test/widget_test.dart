import 'package:flutter_test/flutter_test.dart';
import 'package:stark_flutter/main.dart';

void main() {
  testWidgets('STARK home page displays the app name', (tester) async {
    await tester.pumpWidget(const StarkApp());

    expect(find.text('STARK'), findsOneWidget);
  });
}
