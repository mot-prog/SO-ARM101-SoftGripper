# Journal — Semaine 03 (du 22/06 au 26/06)

## ✅ Ce que j'ai fait cette semaine

- Recensement et sélection de modèles de fondation pré-entraînés SOTA (SmolVLA, ACT, Pi0) compatibles avec l'architecture SO-101 en vue de la future phase de tests matériels.
- Étude approfondie de l'architecture des datasets LeRobot v3.0 : compréhension de la séparation entre données tabulaires (télémétrie haute fréquence) et données visuelles, et de leur synchronisation temporelle (timestamp).
- Mise en place et configuration réseau d'une interface de téléopération WebXR pour tenter de contrôler le robot Follower via le gyroscope d'un smartphone sur réseau local (gestion des IP et forçage HTTPS).
- Sécurisation logicielle du contrôle robotique par téléopération : modification des fichiers `URDF`, création d'un plancher virtuel (min Z) et instauration de limites de vitesse pour brider les accélérations dangereuses.
- Tests approfondis de calibration (mapping) pour tenter d'aligner les axes gyroscopiques du téléphone avec la cinématique inverse des articulations du SO-101.

## 🧠 Ce que j'ai appris

- **Stratégies d'entraînement :** J'ai cerné la distinction de charge de travail entre le _Zero-Shot Transfer_ (sans ré-entraînement), le _Fine-Tuning_ (adaptation d'un modèle de base type _Physical Intelligence_ avec quelques démonstrations) et l'apprentissage de A à Z. L'utilisation de `meta/subtasks.parquet` permet de découper une action en micro-tâches pour grandement augmenter la précision du modèle.
- **Architecture LeRobot v3 :** Le système de métadonnées de LeRobot (`meta/episodes`) utilise un système de pointeurs pour charger efficacement les séquences en mémoire sans asphyxier le PC. L'outil `Rename Map` est quant à lui indispensable pour faire correspondre le nom de nos flux caméras locaux à ce qu'attend une politique pré-entraînée (ex: `observation.images.base_0_rgb`).
- **Simulation et Sim-to-Real Gap :** Générer des datasets via IsaacLab permet d'automatiser massivement la collecte et de simuler divers environnements. Cependant, le transfert vers le monde réel nécessite de reproduire virtuellement la position millimétrique et la focale exacte de nos futures caméras physiques pour éviter que l'IA ne soit désorientée.

## 🚧 Difficultés rencontrées

- **Problème :** Crash de la pipeline de téléopération WebXR sous Linux (Manjaro) dû à des dépendances C++ bloquantes (`libhebi.so`) et des restrictions de sécurité réseau.
- **Tentatives :** Injection de variables d'environnement (`LD_LIBRARY_PATH`), création de faux liens symboliques, modification du code source (`teleop_phone.py`) pour contourner les appels iOS, et acceptation des certificats auto-signés sur le téléphone.
- **Statut :** Résolu.

- **Problème :** Comportement extrêmement violent du bras lors de l'initialisation IK (écrasement contre la table), causant un effondrement de tension (Brown-out) et une déconnexion USB. Conflit également sur le point d'ancrage (`gripper_frame_link` introuvable sur SO-100).
- **Tentatives :** Remplacement de la cible cinématique par `jaw`, suppression des balises `<collision>` dans le `so100.urdf` pour éviter les forces de répulsion extrêmes générées par le solveur IK, et lancement du bras maintenu manuellement en l'air.
- **Statut :** Résolu.

- **Problème :** Imprécision flagrante du gyroscope du smartphone induisant du bruit dans les commandes, mouvements aléatoires persistants malgré la cartographie des axes, graphe Rerun vide, et grappin qui refuse de s'ouvrir.
- **Tentatives :** Réduction du paramètre `end_effector_step_sizes` pour lisser les commandes, inversion manuelle du mapping des axes XYZ un par un, recalibration globale en position initiale repliée.
- **Statut :** Changements des paramètres du so100 au so101 car ceux-ci ont été mis à jour et donc n'ont plus ce problème : fonctionne correctement, mais les tests ne se comportent pas toujours de la même manière. Cette méthode de téléopération est trop imprécise pour s'en servir comme méthode d'entraînement.

## 💡 Idées & observations

- La téléopération par smartphone est un excellent outil de "stress-test" et de diagnostic de la réactivité matérielle du bus série, mais le bruit des capteurs rend l'outil inexploitable pour enregistrer des démonstrations d'une qualité suffisante pour de l'apprentissage par imitation (qui requiert une fluidité absolue).
- Puisque l'enregistrement physique est bloqué en l'absence du bras "Leader", l'approche la plus pertinente pour optimiser le temps de stage est de basculer immédiatement sur l'environnement de simulation. Cela me permettra de charger des modèles "online" et de vérifier leur comportement virtuellement avant de les tester "IRL" sur la pince de Raphaël.

## 📋 Plan pour la semaine prochaine

- [ ] Mettre en place un environnement de simulation de travail complet (IsaacLab ou l'environnement natif LeRobot) pour reproduire virtuellement la scène physique(isaac beacoup trop couteux en VRAM pour mon pc).
- [ ] Charger et exécuter un des modèles pré-entraînés identifiés (ex: SmolVLA ou ACT) dans la simulation pour observer sa robustesse et valider mon pipeline d'inférence.
- [ ] Préparer l'architecture logicielle et les scripts nécessaires pour effectuer un Fine-Tuning de modèle de base dès la réception du bras Leader matériel.

## ❓ Questions pour l'encadrant

- Étant donné que la téléopération WebXR manque cruellement de précision pour enregistrer un vrai dataset, a-t-on une visibilité sur la date de réception du second bras (Leader) pour commencer les collectes propres ?
- Avez vous choisis et commandé un des deux types de caméras proposés dans le google sheet.
