# LEARNING

Ce dossier à pour objectif de regrouper les commandes de téléopération, recording ... Et de stocker l'entraînement d'un policy ou d'un modèle.

## `quickstart.ipynb`

Il faut rentrer ses informations dans ce document et executer `Run All`. Ensuite il suffit de copier coller les commandes dans un terminal en fonction de ce qu'on veut faire.

## `outputs/`

Dossier de sortie configuré dans `quickstart.ipynb` ou on a les étapes d'entraînements de l'IA. Cela permet de tester l'IA à plusieurs étapes différentes et aussi offline.

> nettoyer le dossier une fois le modèle push sur le hub si on veut limiter la consommation du stockage.

## `geek_relay.py`

Permet de crééer un lien entre l'endoscope _geek_ et un port virtuel /dev/videox. Automatiquement utilisé dans `quickstart.ipynb` si `geek_camera` est sur `True`.
