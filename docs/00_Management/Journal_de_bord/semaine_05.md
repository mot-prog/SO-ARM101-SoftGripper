# Journal — Semaine 05 (du 07/07 au 11/07)

## ✅ Ce que j'ai fait cette semaine

- Assemblage final de la structure mécanique des bras SO-101 (Leader et Follower), adressage des moteurs et calibration complète de l'ensemble.

- Configuration matérielle de la caméra Intel RealSense D405 et intégration de son flux (RGB et Profondeur) via l'interface en ligne de commande de LeRobot.

- Collecte et enregistrement de mon premier jeu de données physique via téléopération (50 démonstrations de la tâche : "saisir et placer un cylindre dans une boîte en bois"), puis publication du dataset sur le Hugging Face Hub.

- Entraînement local de deux politiques d'apprentissage par imitation : _ACT_ (Action Chunking with Transformers) entraînée en 1h30, et _SmolVLA_ (Vision-Language-Action) poussée sur 8 heures (jusqu'à 16 000 itérations).

- Fusion locale de la branche Git principale contenant les travaux de conception 3D de Raphaël et réorganisation structurelle de l'arborescence du projet (fusions des dossiers médias et CAO).

## 🧠 Ce que j'ai appris

- **Comportement des politiques d'apprentissage :** Le modèle ACT nécessite peu de mémoire VRAM mais génère des mouvements directs et parfois brusques. À l'inverse, SmolVLA offre des trajectoires beaucoup plus fluides et réussit mieux la phase de dépose dans la boîte, mais il s'avère extrêmement lourd à entraîner et très lent à l'inférence.

- **Encodage de la profondeur (Depth) :** Le flux de profondeur d'une caméra RealSense nécessite une mise à jour spécifique du framework (LeRobot v0.6.0) pour être traité. Les données brutes (16 bits) doivent subir une quantification logarithmique (`use_log=true`) et être compressées via un codec précis (`vcodec=hevc`) pour être interprétées correctement par les réseaux de neurones.

- **HIL-SERL (Human-in-the-Loop Reinforcement Learning) :** J'ai découvert une méthodologie avancée qui utilise un "Reward Model" (SARM) entraîné sur des succès/échecs pour noter les trajectoires de l'IA en temps réel. Cela permet à un opérateur de corriger la politique de manière dynamique avec le bras Leader pendant le déploiement physique.

## 🚧 Difficultés rencontrées

- **Problème :** Chute drastique de la fréquence d'inférence lors de l'exécution des modèles (10.6 Hz avec ACT et environ 3 Hz avec SmolVLA, contre les 30 Hz natifs de la caméra), ce qui engendre des pertes de trames et une grande instabilité du contrôle robotique.

- **Tentatives :** Diminution du paramètre de _batch size_ (de 64 à 50) pour éviter le dépassement de capacité mémoire de la carte graphique (_CUDA Out of Memory_) qui saturait mes 8 Go de VRAM.

- **Statut :** En cours (nécessite une optimisation logicielle poussée pour l'inférence).

- **Problème :** Incapacité flagrante de l'IA à généraliser spatialement. Si le cylindre est décalé par rapport aux positions d'entraînement ou sort du champ de vision strict, le robot part chercher dans le vide ou entre dans une boucle buggée où il tente de saisir de l'air.

- **Tentatives :** Prolongation du temps d'entraînement de SmolVLA (de 8 000 à 16 000 étapes). Bien que la capacité de saisie se soit améliorée lorsque l'objet est bien positionné, cela n'a pas corrigé la "cécité" hors zone de confort.

- **Statut :** En cours.

- **Problème :** L'interface graphique officielle _LeLab_ plante systématiquement dès que je tente de lui lier la caméra Intel RealSense pour enregistrer le dataset.

- **Tentatives :** Abandon du GUI et bascule totale sur l'outil de terminal natif `lerobot-record`. J'ai dû injecter manuellement la configuration spécifique (`--robot.cameras="{ wrist: {type: intelrealsense...}}"`) pour forcer la reconnaissance du flux.

- **Statut :** Résolu.

## 💡 Idées & observations

- La mécanique du SO-101 est un énorme pas en avant par rapport au SO-100 : la téléopération est d'une grande fidélité, sans latence, et le bras Follower est capable de soulever des objets étonnamment lourds à pleine extension (comme une agrafeuse métallique de plus d'un kilo), quitte à désynchroniser brièvement un moteur de l'épaule avant qu'il ne se recalibre de lui-même.

- La vue exclusive de la caméra "poignet" (_wrist_) est clairement insuffisante pour les tâches de recherche spatiale. Il devient indispensable d'ajouter une seconde caméra avec une vue globale par-dessus (Top) pour que le réseau de neurones ait un contexte de scène complet lorsqu'il doit manipuler plusieurs objets.

## 📋 Plan pour la semaine prochaine

- [x] Mener l'entraînement de la politique SmolVLA à son terme et rédiger un rapport d'expérimentation comparant ses métriques face à ACT.

- [ ] Analyser la documentation sur les "Video Transforms" pour comprendre comment injecter du bruit et des variations visuelles dans l'entraînement afin de forcer l'IA à mieux généraliser sa compréhension spatiale.

- [ ] Étudier les bases techniques de l'implémentation d'un _Reward Model_ dans la perspective d'appliquer la méthode HIL-SERL.

- [x] Optimiser l'encodeur de la caméra RealSense en trouvant les valeurs idéales pour les paramètres `--dataset.depth_encoder.depth_min` et `depth_max`.

- [ ] mettre en place plusieurs mouvements différents pour diversiffiers les tests en rigide et souple (peut s'étaller sur les semaines restantes).

## ❓ Questions pour l'encadrant

- Serait-il possible de récupérer une seconde webcam standard au laboratoire afin de la fixer en vue globale (Top) ? Cela permettrait d'éliminer les erreurs de cécité lorsque le bras perd l'objet du champ de vision de son poignet.
- Face à la lourdeur du modèle SmolVLA qui tombe à 3 Hz sur mon matériel (engendrant des saccades critiques de contrôle), avez-vous des recommandations sur des outils d'optimisation d'inférence (comme TensorRT ou de la quantification) ?
