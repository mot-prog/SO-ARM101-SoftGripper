# Journal — Semaine 06 (du 13/07 au 17/07)

## ✅ Ce que j'ai fait cette semaine

- Évaluation prolongée du modèle SmolVLA (30 000 étapes d'entraînement) pour observer l'évolution de la généralisation spatiale par rapport au palier des 16 000 étapes.
- Analyse approfondie de la gestion du canal de profondeur (_Depth_) dans l'encodeur de la caméra RealSense (compréhension des limites d'affichage via Rerun par rapport à la conversion logarithmique interne de LeRobot).
- Création d'un nouveau jeu de données étendu intégrant deux objets distincts (1 cylindre rouge et 1 cube bleu).
- Normalisation du processus de collecte de données : standardisation stricte du point de préhension pour les 100 épisodes enregistrés afin de réduire le bruit dans les démonstrations.
- Entraînement de la politique ACT (Action Chunking with Transformers) sur ce nouveau dataset étendu de 100 vidéos (jusqu'à 100 000 itérations).
- Étude de faisabilité sur l'utilisation du _Gray Scale_ (nuances de gris) via l'outil de ré-encodage vidéo (`lerobot-edit-dataset`) pour tenter de forcer ACT à accepter une matrice de dimension 1 (_Channel = 1_) simulant de la profondeur.

## 🧠 Ce que j'ai appris

- **Plafonnement de l'apprentissage (Overfitting / Capacité du modèle) :** Prolonger l'entraînement du modèle SmolVLA de 16 000 à 30 000 essais n'a apporté aucune amélioration notable sur le taux de succès. Le modèle est toujours incapable d'attraper le cylindre s'il est hors de sa zone d'entraînement initiale. L'augmentation du temps de calcul ne compense pas le manque de diversité visuelle dans le dataset d'origine.
- **Incompatibilité structurelle (RGB vs Depth sur ACT) :** La politique ACT standard est strictement conçue pour traiter des tenseurs d'images avec 3 canaux de couleurs ($[H, W, 3]$). Essayer d'entraîner ce modèle avec un canal de profondeur ($[H, W, 1]$) échoue à la compilation. Tenter de convertir le codec vidéo en `h264` ou d'utiliser le format pixel `yuv420p` ne contourne pas ce problème fondamental d'architecture tensorielle.
- **Volume vs Qualité de la donnée :** Un dataset de 100 épisodes (1 Go) offre de bien meilleures capacités d'auto-correction à l'IA qu'un dataset de 50 épisodes, mais cette amélioration n'est pas linéaire. Bien que l'IA tente parfois de se corriger en cas d'échec, elle reste très dépendante de la condition initiale (si l'objet est invisible à la frame 0, la tâche a de fortes chances d'échouer).
- **Temps d'entraînement (ACT vs VLA) :** Bien que le dataset soit deux fois plus lourd (100 vidéos vs 50), la politique ACT a réussi à atteindre 100 000 itérations en seulement 5,5 heures, prouvant sa grande légèreté computationnelle face aux modèles massifs de type VLA.

## 🚧 Difficultés rencontrées

- **Problème :** Incompatibilité du flux _Depth_ (profondeur) de la caméra RealSense avec la politique ACT qui exige 3 canaux RGB.
- **Tentatives :** Utilisation de l'outil en ligne de commande `lerobot-edit-dataset` pour modifier les métadonnées (`pix_fmt`, `vcodec=h264`), tentative de conversion en niveaux de gris (`gray12le`), et recherche d'astuces pour "dupliquer" le canal de profondeur sur 3 canaux artificiels.
- **Statut :** Bloqué (Les modifications de bas niveau dans le code source de LeRobot engendrent des dépendances circulaires complexes. Sans refonte du réseau de neurones convolutif d'ACT, l'intégration de la profondeur reste impossible).
- **Problème :** Effet "Tunnel" de l'IA (manque de généralisation). Lors du test avec 2 objets, si le modèle ne voit pas le cube bleu à l'initialisation, il refuse d'aller chercher le cylindre rouge, ou tente d'attraper le cube dans la boîte alors qu'il devrait chercher le cylindre.
- **Tentatives :** Augmentation massive des données d'entraînement (100 vidéos) et limitation stricte des points de préhension initiaux (réduits à 4 zones) pour faciliter la mémorisation spatiale.
- **Statut :** En cours (L'ajout d'une seconde caméra globale devient critique pour pallier ce manque de contexte spatial).

## 💡 Idées & observations

- Le comportement d'erreur de l'IA est fascinant : l'IA ne "comprend" pas physiquement qu'elle a lâché le cube. Elle reproduit une séquence d'images. Si elle rate sa cible, elle continue son mouvement dans le vide comme si elle l'avait. C'est pourquoi elle tente ensuite d'attraper le cube dans la boîte d'arrivée (car visuellement, la séquence s'y prête) plutôt que de retourner chercher le cylindre.
- L'affichage aberrant des distances de profondeur dans Rerun (ex: la table vue à 1.7m au lieu de 20cm) est très probablement un artefact de conversion de la méthode `use_log` pour la compression vidéo. La politique d'apprentissage n'a pas besoin de la vraie valeur métrique, elle a juste besoin de la _différence relative_ entre les pixels, ce qui explique pourquoi l'entraînement VLA fonctionnait malgré cet affichage.

## 📋 Plan pour la semaine prochaine

- [x] Enregistrer un nouveau jeu de données de 100 vidéos en fusionnant les objets (cylindre rouge + cube bleu) afin de comparer l'efficacité de la nouvelle politique ACT face à la précédente.
- [x] Effectuer des tests de robustesse sous différentes conditions lumineuses pour évaluer la capacité de généralisation de la politique sur le jeu de données actuel.
- [ ] Analyser la documentation théorique et les dépôts liés au _Reward Modeling_ (SARM) mentionnés dans la méthode HIL-SERL.
- [ ] Évaluer si ACT est capable d'exploiter un dataset optimisé par une fonction de récompense (Reward) ou si cette approche est exclusive aux algorithmes de type Reinforcement Learning (SAC).
- [x] mettre en place plusieurs mouvements différents pour diversiffiers les tests en rigide et souple (peut s'étaller sur les semaines restantes).

## ❓ Questions pour l'encadrant

- Maintenant qu'il est techniquement confirmé qu'ACT ne peut pas absorber de données de profondeur sans une modification lourde de son architecture (contrairement aux modèles VLA), préférez-vous que je me concentre sur la pure performance RGB avec 2 caméras, ou que je persiste à trouver un hack d'encodage (ex: dupliquer la Depth sur 3 canaux RGB) pour intégrer la RealSense ?
