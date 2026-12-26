# STARK

STARK est une plateforme web en évolution. Le dépôt conserve les fonctionnalités existantes et ajoute progressivement une recherche Internet.

## Recherche Internet (Python)

- Endpoint : `GET /api/search?q=ta+recherche`
- Runtime : fonction Python native de Vercel dans `api/search.py`.
- Aucun compte OpenAI ni clé API n'est requis pour cette recherche.
- Le service transmet la requête au moteur externe DuckDuckGo et renvoie les titres, liens et extraits disponibles.
- Le moteur externe peut limiter ou bloquer les requêtes automatisées ; dans ce cas STARK affiche une erreur temporaire. Cette première version est un prototype à tester après déploiement, pas un index de recherche propriétaire comparable à Google.

## Déploiement

Le projet est hébergé sur Vercel. Les modifications sont d'abord réalisées sur la branche de développement `feature/google-platform-foundation`.

## Sécurité

- Ne place jamais de clé API, mot de passe ou jeton dans le code public.
- La recherche de cette version n'utilise pas de clé API.
- Les données financières historiques enregistrées dans le navigateur ne sont pas migrées ni supprimées par ces changements.
