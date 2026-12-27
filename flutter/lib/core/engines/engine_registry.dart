import 'engine.dart';

/// Registre central des moteurs STARK.
class EngineRegistry {
  EngineRegistry({List<StarkEngine> engines = const []})
      : _engines = {for (final engine in engines) engine.id: engine};

  final Map<String, StarkEngine> _engines;

  Iterable<StarkEngine> get all => _engines.values;

  StarkEngine? getById(String id) => _engines[id];

  void register(StarkEngine engine) {
    _engines[engine.id] = engine;
  }

  Future<void> initializeAll() async {
    for (final engine in _engines.values) {
      await engine.initialize();
    }
  }

  Future<void> disposeAll() async {
    for (final engine in _engines.values.toList().reversed) {
      await engine.dispose();
    }
  }
}
