# STARK — site web

Site web responsive STARK, repris à partir de l'interface et des contenus du projet Floot.

## Contenu
- Accueil responsive pour ordinateur et téléphone
- Catalogue de 8 cours et vues de leçons
- Interface de chat STARK
- Espace profil et progression locale
- Manifest et service worker pour préparer l'installation comme site web
- Route serveur `/api/chat` qui garde la clé OpenAI côté serveur

## Déploiement
Hébergement : Vercel. Le dépôt GitHub contient les sources du site.

## Activer le chat IA
Dans Vercel → Settings → Environment Variables, définir `OPENAI_API_KEY` pour Production, puis redéployer. Ne jamais mettre cette clé dans le navigateur ou dans GitHub.

## Connexion
Le bouton de connexion est actuellement un emplacement d'interface. La connexion Google de Floot n'est pas automatiquement portable vers Vercel : elle doit être configurée séparément avec un fournisseur OAuth et ses URL de rappel.