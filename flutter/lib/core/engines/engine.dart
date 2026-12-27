/// Contrat commun pour les moteurs fonctionnels de STARK.
///
/// Chaque moteur (IA, automatisation, médias, etc.) pourra implémenter
/// cette interface sans mélanger sa logique avec l'interface utilisateur.
abstract interface class StarkEngine {
  String get id;
  Future<void> initialize();
  Future<void> dispose();
}
