#!/usr/bin/env python3
"""Ajoute les nouvelles annonces d'une veille à data.json (lu par l'appli Veille Fred).

Usage : python3 ajout.py <veille> <fichier.json> "<passage>"
  <veille>     : jouets | pins | bonnet | garages
  <fichier.json> : liste JSON des nouvelles annonces (champs ci-dessous)
  <passage>    : ex. "25/12 19h50"

Champs par veille (d = date "JJ/MM", p = prix en euros, nombre ou null, u = lien) :
  jouets  : d, c (Crack Ups | Police Academy | Karate Kid | Karate Kommandos | Rambo | V Les Visiteurs), t, p, w ("eBay" ou ville Leboncoin), u, star (true si objet prioritaire)
  pins    : d, ref (n° du pin's), lieu, t, p, u, corr ("sûre" ou "à vérifier (...)")
  bonnet  : d, t, p, w (ville ou site), u, corr ("sûre" ou "à vérifier")
  garages : d, w (commune/quartier), t (type + détails ; « LOT ... » pour un lot), surf, p (prix total), u, lot (nombre d'unités si lot, sinon 0), down (true si baisse de prix)
Une annonce dont le lien existe déjà est remplacée (baisse de prix) et remontée en tête.
"""
import json, sys, datetime, zoneinfo
veille, fichier, passage = sys.argv[1], sys.argv[2], sys.argv[3]
assert veille in ('jouets', 'pins', 'bonnet', 'garages'), veille
data = json.load(open('data.json'))
new = json.load(open(fichier))
assert isinstance(new, list)
urls = {x['u'] for x in new}
data[veille] = new + [x for x in data.get(veille, []) if x['u'] not in urls]
data.setdefault('passages', {})[veille] = passage
data['updated'] = datetime.datetime.now(zoneinfo.ZoneInfo('Europe/Paris')).strftime('%Y-%m-%d %H:%M')
json.dump(data, open('data.json', 'w'), ensure_ascii=False, indent=1)
print(f"{len(new)} annonce(s) ajoutée(s) à {veille} ; total {len(data[veille])} ; maj {data['updated']}")
