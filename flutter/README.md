# STARK — espace Flutter

Ce dossier contient le socle Flutter de STARK. Il est volontairement séparé
du site web existant à la racine du dépôt afin de ne pas modifier son
fonctionnement ni son déploiement Vercel.

## Structure

- `lib/main.dart` : point d'entrée Flutter.
- `lib/core/engines/engine.dart` : contrat commun des moteurs.
- `lib/core/engines/engine_registry.dart` : registre pour enregistrer et
  initialiser les moteurs.

## Démarrer

Depuis ce dossier, avec Flutter installé :

```bash
flutter pub get
flutter analyze
flutter run
```

Aucun changement n'a été apporté au logo STARK existant. Les prochains
moteurs (IA, automatisation, médias, etc.) pourront être ajoutés séparément.
