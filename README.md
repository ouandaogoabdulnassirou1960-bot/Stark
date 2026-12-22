# STARK — sauvegarde partielle depuis Vercel

Cette sauvegarde contient les fichiers complets récupérés du déploiement Vercel consulté :
- `src/manifest.webmanifest`
- `src/sw.js`

Les fichiers `src/index.html` et `src/api/chat.js` sont bien présents dans le déploiement Vercel, mais leur contenu n'a pas pu être extrait intégralement par l'outil de récupération. Ils ne sont donc pas copiés ici pour éviter de sauvegarder du code tronqué.

Le fichier d'icône PNG est également présent dans le déploiement, mais n'a pas été importé dans ce dépôt.

**Statut : sauvegarde partielle, non prête à redéployer.** Le site Vercel existant n'a pas été modifié.
