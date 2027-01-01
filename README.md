# veille-annonces

Liste des annonces repérées par les veilles de Fred (jouets vintage, pin's Mc Do, bonnet sapin, garages Pays d'Aix, Chevrolet Chevelle 1970).
L'appli Android « Veille Fred » lit `data.json` à chaque ouverture :
https://raw.githubusercontent.com/Iyk13/veille-annonces/main/data.json

Pour ajouter les nouveautés d'un passage : `python3 ajout.py <veille> nouvelles.json "<passage>"`, puis commit et push sur `main` (voir l'aide en tête de `ajout.py`).

## Page « Recherche »
`index.html` est la page web de l'appli (style streaming, favoris, « déjà vue », photos).
Publiée par GitHub Pages : https://iyk13.github.io/veille-annonces/ — elle lit `data.json` dans ce dépôt, donc chaque synchro la met à jour.
