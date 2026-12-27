import 'package:flutter/material.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  runApp(const StarkApp());
}

class StarkApp extends StatelessWidget {
  const StarkApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'STARK',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        brightness: Brightness.dark,
        scaffoldBackgroundColor: const Color(0xFF000000),
        colorScheme: const ColorScheme.dark(
          primary: Colors.white,
          surface: Color(0xFF000000),
        ),
        useMaterial3: true,
      ),
      home: const StarkHomePage(),
    );
  }
}

class StarkHomePage extends StatelessWidget {
  const StarkHomePage({super.key});

  @override
  Widget build(BuildContext context) {
    return const Scaffold(
      body: SafeArea(
        child: Center(
          child: Text(
            'STARK',
            style: TextStyle(
              color: Colors.white,
              fontSize: 24,
              fontWeight: FontWeight.w700,
              letterSpacing: 4,
            ),
          ),
        ),
      ),
    );
  }
}
