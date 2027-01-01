#!/usr/bin/env python3
"""Ajoute les nouvelles annonces d'une veille à data.json (lu par l'appli Veille Fred).

Usage : python3 ajout.py <veille> <fichier.json> "<passage>"
  <veille>     : jouets | pins | bonnet | garages | chevelle | ratatouille
  <fichier.json> : liste JSON des nouvelles annonces (champs ci-dessous)
  <passage>    : ex. "25/12 19h50"

Champs par veille (d = date "JJ/MM", p = prix en euros, nombre ou null, u = lien) :
  jouets  : d, c (Crack Ups | Police Academy | Karate Kid | Karate Kommandos | Rambo | V Les Visiteurs), t, p, w ("eBay" ou ville Leboncoin), u, star (true si objet prioritaire)
  pins    : d, ref (n° du pin's), lieu, t, p, u, corr ("sûre" ou "à vérifier (...)")
  bonnet  : d, t, p, w (ville ou site), u, corr ("sûre" ou "à vérifier")
  garages : d, w (commune/quartier), t (type + détails ; « LOT ... » pour un lot), surf, p (prix total), u, lot (nombre d'unités si lot, sinon 0), down (true si baisse de prix)
  chevelle : d, t ("Catalogue ..." ou "Pub N ..." + pays et port), p, w ("eBay", "Vinted" ou ville Leboncoin), u, star (true si meilleure offre)
             -> rangées dans la liste « jouets » avec la catégorie "Chevelle 1970" (onglet à part dans l'appli HTML)
  ratatouille : d, t (édition, état, port), p, w ("eBay", "Vinted" ou ville Leboncoin), u, corr ("sûre" ou "à vérifier"), star (true si sous le prix repère)
Champ facultatif pour toutes les veilles : img (adresse de la photo principale de l'annonce, https://...), affichée par la page Recherche.
Une annonce dont le lien existe déjà est remplacée (baisse de prix) et remontée en tête.
"""
import json, sys, datetime, zoneinfo
veille, fichier, passage = sys.argv[1], sys.argv[2], sys.argv[3]
assert veille in ('jouets', 'pins', 'bonnet', 'garages', 'chevelle', 'ratatouille'), veille
data = json.load(open('data.json'))
new = json.load(open(fichier))
assert isinstance(new, list)
liste = 'jouets' if veille == 'chevelle' else veille
if veille == 'chevelle':
    new = [{**x, 'c': 'Chevelle 1970', 'star': bool(x.get('star'))} for x in new]
urls = {x['u'] for x in new}
data[liste] = new + [x for x in data.get(liste, []) if x['u'] not in urls]
data.setdefault('passages', {})[veille] = passage
data['updated'] = datetime.datetime.now(zoneinfo.ZoneInfo('Europe/Paris')).strftime('%Y-%m-%d %H:%M')
json.dump(data, open('data.json', 'w'), ensure_ascii=False, indent=1)
print(f"{len(new)} annonce(s) ajoutée(s) à {veille} ; total {len(data[liste])} ; maj {data['updated']}")
