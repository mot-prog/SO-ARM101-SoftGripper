# Journal — Semaine 02 (du 15/06 au 19/06)

## ✅ Ce que j'ai fait cette semaine

- Étude de la documentation technique de LeRobot concernant les spécifications et la structure des jeux de données v3 (`lerobot-dataset-v3`).
- Configuration et authentification locale de l'environnement de développement via la création d'un token Hugging Face (`huggingface_hub[cli]`) pour automatiser et accélérer le téléchargement des modèles et des datasets.
- Analyse comparative approfondie entre l'architecture matérielle et électrique des bras robotiques SO-ARM100 et SO-ARM101 afin d'évaluer la portabilité des modèles inter-plateformes.
- Initialisation d'une base de données de modèles pré-entraînés SOTA (notamment ACT et SmolVLA) indexés sur le Hugging Face Hub et compatibles avec nos objectifs de manipulation.
- Analyse de scripts d'augmentation de données visuelles basés sur les transformations d'images ("Image transform") pour optimiser la robustesse des politiques de vision.

## 🧠 Ce que j'ai appris

- **Différences architecturales SO-100 vs SO-101 :** Le SO-101 présente une optimisation mécanique et électrique supérieure au SO-100. Contrairement au SO-100 qui utilise des moteurs identiques partout, le SO-101 intègre une motorisation hétérogène (puissance adaptée à la charge de chaque articulation). Il offre une meilleure gestion de l'alimentation, une plus grande précision cinématique et une différenciation technologique optimisée entre le bras Leader et le bras Follower.
- **Gestion du cache Hugging Face :** Identification de l'arborescence locale de stockage des modèles (`~/.cache/huggingface/hub/`) et maîtrise de l'outil CLI pour la gestion des dépôts privés et publics de robotique.
- **Robustesse par augmentation visuelle :** L'application de transformations géométriques et colorimétriques sur les flux vidéo (Image Transforms) est une technique essentielle pour réduire le fossé entre la simulation (ou le dataset d'origine) et les conditions réelles d'exécution sur le robot Follower.
- **Disponibilité des ressources :** L'écosystème LeRobot pour le SO-101 est beaucoup plus mature et documenté, offrant l'accès à près de 90 modèles pré-entraînés contre seulement une dizaine pour le SO-100.

## 🚧 Difficultés rencontrées

- **Problème :** Indexation et nomenclature hétérogènes des modèles sur le Hugging Face Hub. L'architecture cible (SO-100 ou SO-101) n'est pas toujours explicitée dans le titre des dépôts, ce qui impose une vérification manuelle fastidieuse des fichiers `README.md` et `config.json` pour identifier la configuration des caméras et la nature du dataset associé.
- **Tentatives :** Analyse systématique et au cas par cas des fichiers de configuration des modèles tendances afin de cartographier les correspondances entre les tâches (Grasping, Pick & Place) et les configurations physiques (nombre de caméras, angles de vue).
- **Statut :** Résolu (le changement de direction vers le SO-101 simplifie grandement la donne en ouvrant l'accès à des modèles communautaires mieux documentés). Il reste néenmoins à voir pour le nombre et le placement des caméras.

## 💡 Idées & observations

- La décision d'utiliser le bras SO-101 à la place du SO-100 est un pivot majeur et très positif pour le stage. Cela permet d'exploiter des architectures de type Vision-Language-Action (VLA) comme _SmolVLA_, qui facilitent le Pick & Place multi-objets.
- L'utilisation de modèles pré-entraînés SOTA existants (ex: `TakuyaHiraoka/act_so101_pick_diverse_objects`) pourrait nous éviter de devoir enregistrer intégralement une cinquantaine de démonstrations par tâche, à condition que notre future configuration de caméras soit alignée sur celle du dataset d'entraînement.

## 📋 Plan pour la semaine prochaine

- [ ] Finaliser l'inventaire et la sélection des modèles pré-entraînés SOTA (ACT, SmolVLA) les plus adaptés pour notre application sur le SO-101.
- [ ] Configurer un environnement de simulation local sous LeRobot pour tester virtuellement le comportement d'une politique d'action avant son déploiement matériel.
- [ ] Développer un script de test appliquant des filtres et transformations d'images en temps réel sur le flux d'une webcam pour préparer la phase de généralisation visuelle.

## ❓ Questions pour l'encadrant

- Quelle sera notre configuration matérielle exacte pour les caméras sur le bras SO-101 (combien de caméras exploiterons-nous et à quels emplacements fixes : vue globale du dessus, caméra embarquée sur le poignet/wrist, ou une combinaison des deux) ?
