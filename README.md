# Restaurant Éphémère — La Cuisine de Mathiere

Site d'une page, déployé sur Vercel (www.tontonmathiere.online).

## Structure
- `index.html` : **fichier déployé** (bundle généré, ne pas éditer à la main).
- `source/template.html` : le vrai code de la page (textes, prix, date, styles, logique du formulaire).
- `source/assets/` : images, polices, scripts.
- `tools/pack.py` : reconstruit `index.html` depuis `source/`.
- `tools/unpack.py` : fait l'inverse (à n'utiliser que si on modifie `index.html` directement).

## Mettre à jour le site
1. Modifier `source/template.html` (et remplacer les images dans `source/assets/` si besoin).
2. `python3 tools/pack.py`
3. `git add -A && git commit -m "..." && git push`  → Vercel redéploie automatiquement.

## Points sensibles
- Réservations : l'URL du Google Apps Script et les noms de champs (`prenom`, `nom`, `courriel`, `telephone`, `allergies`, `note`, `personnes`, `total`) ne doivent pas changer.
- Prix : `75` apparaît dans le texte et dans deux calculs (`resTotal` et `total`) — tous les changer ensemble.
- Date : `target = new Date(...)` dans le script et le texte `countdownCaption`.
