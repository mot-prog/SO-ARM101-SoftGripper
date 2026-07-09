# Journal — Semaine XX (du JJ/MM au JJ/MM)

## ✅ Ce que j'ai fait cette semaine
- Étude comparative de la pince à effet *Fin Ray* pour le robot SO-ARM100 (basée sur l'article scientifique de *ScienceDirect*) visant à éliminer le besoin d'une bride de fixation physique externe.
- Conception d'une nouvelle version de la pince utilisant le principe des **matériaux à gradient fonctionnel (FGM)**, en faisant varier la densité de remplissage du matériau au sein d'une seule et même pièce monobloc.
- Prise en main avancée du logiciel de tranchage **IceSL** et développement d'un script d'automatisation en langage **Lua** pour gérer finement l'impression 3D.
- Implémentation d'opérations booléennes de découpage géométrique (`difference` et `intersection`) directement dans le script Lua afin de séparer proprement le doigt de préhension en deux zones distinctes.
- Configuration de la zone interne (surface de contact) avec un remplissage très souple à 15% pour maximiser l'effet d'enroulement (*wrap-around effect*).
- Configuration de la zone externe (colonne vertébrale) avec un motif dense de type `polyfoam` à 80% pour bloquer l'extension extérieure et remplacer mécaniquement la bride de fixation.
- Suppression complète des couches supérieures et inférieures (*cover thickness*) sur l'ensemble de la pièce pour libérer la flexibilité du filament élastomère (TPU) et exposer les motifs de remplissage.

<p align="center">
  <img src="../Images/Journal/IceSl_1.png" alt="Image du slicer" width="40%" style="border-radius: 15px;"><br><br>
  <em>Figure 1 :Visualisation de la structure interne sous IceSL.</em>
</p>

<p align="center">
  <img src="../Images/Journal/IceSl_2.png" alt="Image du slicer" width="40%" style="border-radius: 15px;"><br><br>
  <em>Figure 2 :Zoom sur le gradient de remplissage et le motif polyfoam.</em>
</p>

## 🧠 Ce que j'ai appris
- Le concept mécanique et l'intérêt des structures à gradient fonctionnel (FGM) en robotique souple (*soft robotics*).
- La programmation de scripts de tranchage en langage **Lua** appliqué au logiciel IceSL (fonctions `load_centered_on_plate`, `emit`, `set_setting_value`).
- La manipulation des primitives 3D par des arbres de construction booléens directs au sein d'un slicer.
- L'impact des paramètres d'impression (absence de parois pleines hautes/basses) sur la modification globale du module de Young d'une pièce en polymère flexible.

## 🚧 Difficultés rencontrées
- **Problème :** Erreur de compilation du script (écran rouge sous IceSL) lors des tentatives d'application directe d'un paramètre de pinceau (*brush*) sur une géométrie standard, suivie d'une persistance des couches pleines (planchers et plafonds) sur la zone modifiée à cause d'une mauvaise nomenclature de variables dans l'API (`top_cover_thickness` au lieu de `cover_thickness_top_mm_1`).
- **Tentatives :** Essais infructueux via l'interface graphique de droite, puis réécriture complète du script en isolant les volumes par des fonctions `difference()` et `intersection()`, et application rigoureuse de la syntaxe officielle d'IceSL avec suffixe d'unité et d'index (`cover_thickness_mm_1`).
- **Statut :** Résolu.

## 💡 Idées & observations
- L'absence de couches supérieures/inférieures empêche la formation d'une membrane rigide en surface, ce qui permet aux motifs géométriques internes de travailler de manière optimale en traction/compression lors de la flexion.
- La paroi périmétrique générée automatiquement par le slicer à la frontière des deux zones booléennes crée une cloison verticale interne très intéressante. Elle agit comme une colonne vertébrale secondaire qui améliore la transmission des efforts entre la zone souple et la zone rigide.

## 📋 Plan pour la semaine prochaine
- [ ] Lancer les premières impressions physiques de la pince en filament flexible (TPU) sur l'imprimante du laboratoire.
- [ ] Mettre en place un banc d'essai de préhension pour mesurer l'efficacité de cette version monobloc à gradient.
- [ ] Comparer quantitativement les résultats avec la version de la semaine dernière qui intégrait la bride de fixation imprimée séparément.

## ❓ Questions pour l'encadrant
- Serait-il intéressant de tester et comparer d'autres motifs pour la zone souple (comme le *Gyroid* ou le *Cubic*) pour évaluer leur comportement à la fatigue mécanique lors de cycles de préhension répétés ?
- Le laboratoire dispose-t-il d'un dynamomètre (ou de capteurs de force) que je pourrais utiliser pour concevoir un banc de test quantitatif mesurant la force de préhension des différentes pinces ?