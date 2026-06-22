# Journal — Semaine 01 (du 08/06 au 12/06)

## ✅ Ce que j'ai fait cette semaine

- Installation réussie du framework open-source LeRobot dans un environnement virtuel Python 3.12 isolé via `uv`, contournant ainsi les sécurités PEP 668 de Manjaro.

- Configuration matérielle du bus série en Daisy-chain et attribution d'un identifiant (ID) unique dans la mémoire EEPROM de chaque servomoteur Feetech du bras Follower.

- Calibration logicielle du bras robotique via l'interface de LeRobot et enregistrement des offsets de sécurité dans le fichier `None.json`.

- Développement de scripts bas niveau personnalisés en Python (`try_pick_up.py`, `move.py`, `test_motor.py`...) pour comprendre l'état mécanique et les limites des moteurs.

- Découverte et commencement utilisation des fonctions '''lerobot'''.

## 🧠 Ce que j'ai appris

- **Architecture de données LeRobot :** J'ai compris l'organisation des datasets optimisés pour le Machine Learning. Les données tabulaires à haute fréquence (positions des moteurs) sont stockées en fichiers `Parquet` pour la performance, les flux visuels sont concaténés en vidéos `MP4`, et les métadonnées (`json`) font le lien relationnel entre les deux.

- **Mécanique des servomoteurs (Wrap-around) :** Les capteurs magnétiques (encodeurs) des moteurs STS3215 comptent sur 12 bits (de 0 à 4095). Une légère descente physique sous le zéro absolu entraîne un Integer Underflow (le capteur lit 4091), ce qui génère des mouvements d'une grande violence si le code n'est pas sécurisé avec une marge (ex: limite basse à 150).

- **Dynamique des fluides et interpolation :** Les commandes d'angles brutales génèrent des pics d'inertie. Il est indispensable de lisser les trajectoires via l'interpolation linéaire (LERP) à fréquence fixe (ex: 40 Hz) pour imiter les bras industriels.

- **Couche d'abstraction :** Les commandes bas niveau (comme `bus.write`) contournent totalement les barrières de sécurité du fichier de calibration `None.json`, ce qui est dangereux pour les pièces imprimées en 3D.

## 🚧 Difficultés rencontrées

- **Problème :** Collisions de requêtes sur le bus série (Daisy-chain) lors de l'attribution des ID des moteurs, provoquant le plantage de la configuration.

- **Tentatives :** Réalisation d'un "Hard-Reset" matériel en isolant physiquement chaque moteur cible (branchement direct à la carte, sans intermédiaire) pour flasher l'EEPROM indépendamment.

- **Statut :** Résolu.

- **Problème :** Multiples erreurs matérielles (`Overload error!` et `Input voltage error!`) provoquant la désactivation subite de la force du bras, en particulier lors des phases de préhension (moteur n°6) ou d'extension maximale sur l'axe Z.

- **Tentatives :** Ajout de scripts LERP pour adoucir le mouvement et vérification matérielle des engrenages. Diagnostic identifié : le bloc d'alimentation 5V est incapable de fournir la puissance (Ampérage/Voltage) requise lorsque les servomoteurs (conçus pour 7.4V / 12V) nécessitent leur couple de maintien.

- **Statut :** En cours.

## 💡 Idées & observations

- Les sécurités matérielles des servomoteurs Feetech sont très robustes. Le microcontrôleur coupe physiquement son alimentation via l'ampèremètre interne avant la surchauffe pour se sauver, prouvant la fiabilité du matériel.

- Au lieu de réinventer la roue en codant les cinématiques de A à Z avec `bus.write`, il devient stratégique et plus sécurisé de basculer sur l'API haut niveau de Hugging Face (`Robot`, `get_observation()`, `send_action()`) qui inclut déjà ces limites de sécurité logicielle.

## 📋 Plan pour la semaine prochaine

- [ ] Réception, montage et configuration des IDs du bras "Leader" pour finaliser le setup complet SO-ARM100.

- [ ] Lancer le script de joint limit `lerobot-find-joint-limits --robot.type=so100_follower --robot.port=/dev/ttyACM0` à la récéption du leader

- [x] revoir `Objectifs.md` et commencer les recherches sur des IA capables de simple gestes comme du pickup d'objets.

## ❓ Questions pour l'encadrant

- Avons-nous reçu les colis contenant le bras Leader manquant et les autres composants (caméra) ?.

- Disposons-nous au laboratoire d'une alimentation stabilisée plus puissante (7.4V à 12V avec un ampérage > 5A) pour remplacer l'actuelle source 5V et corriger les "Voltage drops" qui font planter la pince ?.
