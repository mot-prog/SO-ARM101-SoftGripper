# Journal — Semaine 04 (du 29/06 au 03/07)

## ✅ Ce que j'ai fait cette semaine

- Impression 3D de la structure mécanique du bras SO-101 (Follower et Leader) ainsi que de différents supports de caméras de dimension $32\times32$ mm.
- Déploiement d'un environnement de calcul hybride sous Manjaro associant un gestionnaire d'environnements virtualisés Conda (Python 3.11) à la boîte à outils CUDA 12.8 pour la prise en charge des dépendances d'Isaac Sim.
- Résolution des échecs de téléchargement des paquets lourds de NVIDIA (`isaacsim`, `nvidia-cufile-cu12`) causés par les coupures de réseau, et installation manuelle pas-à-pas des briques logicielles (`isaaclab`, `isaaclab_assets`, `isaaclab_tasks`).
- Réception des servomoteurs, tri rigoureux des composants selon leur couple de friction, et assemblage mécanique complet du bras Leader.
- Câblage et configuration des bus série des deux bras robotiques en adaptant l'ordre logique des identifiants (ID) requis par l'API (adressage décroissant de 6 à 1).

## 🧠 Ce que j'ai appris

- **Optimisation logicielle réseau :** La commande `uv pip install` intègre par défaut un mécanisme de temporisation (_timeout_) strict agissant comme un garde-fou (_watchdog_). Face à des paquets massifs et une connectivité instable, il est impératif d'injecter la variable d'environnement `UV_HTTP_TIMEOUT=1000` pour stabiliser l'installation.
- **Gestion des dépendances Python :** Des paquets obsolètes comme `flatdict` s'appuient sur `pkg_resources` (retiré des versions récentes de `setuptools`). Forcer une version antérieure (`setuptools<70.0.0`) et désactiver l'isolation de compilation (`--no-build-isolation`) permet de compiler ces bibliothèques avec succès.
- **Différenciation matérielle Leader/Follower :** Les motorisations du bras Leader possèdent une démultiplication interne réversible facilitant la manipulation passive fluide (faible couple de maintien), tandis que les moteurs du Follower présentent une résistance mécanique brute élevée pour maximiser le couple de maintien actif.
- **Limites du Sim-to-Real matériel :** Les moteurs physiques de grade industriel comme Isaac Sim allouent dynamiquement de larges blocs de mémoire vidéo (VRAM) pour gérer le raytracing en temps réel (_Scene Database_). Une configuration à 8 Go de VRAM sature immédiatement face à ces exigences, rendant le calcul trop lourd pour des machines portables standards.

## 🚧 Difficultés rencontrées

- **Problème :** Échecs critiques de compilation du paquet C++ `egl_probe` lors du déploiement d'IsaacLab sous architecture Linux.
- **Tentatives :** Forçage d'une ancienne politique de configuration CMake via `export CMAKE_ARGS="-DCMAKE_POLICY_VERSION_MINIMUM=3.5"` et bascule vers les binaires précompilés du canal `conda-forge`.
- **Statut :** Résolu.
- **Problème :** Erreur de violation d'accès mémoire (_Segmentation fault_) au lancement du moteur d'Isaac Sim à cause de l'incompatibilité avec le serveur d'affichage moderne Wayland et du manque de mémoire GPU (VRAM).
- **Tentatives :** Installation d'un serveur d'affichage X11 (`plasma-workspace-x11`), bascule de la session utilisateur, exécution en mode invisible (_Headless_), désactivation du rendu des caméras virtuelles et limitation forcée de l'allocation via `--kit_args="--/rtx/scenedb/maxMemoryMB=2048"`.
- **Statut :** Bloqué (Décision stratégique d'abandonner l'usage du simulateur suite aux limitations physiques de la machine : 8 Go de VRAM insuffisants).
- **Problème :** Tolérances dimensionnelles défaillantes sur les pièces en PLA imprimées en laboratoire (ajustements trop serrés autour des moteurs, pas de vis bouchés) et inversion initiale du câblage de la Daisy-chain.
- **Tentatives :** Alésage manuel au cutter, utilisation de méthodes de force (marteau, étau) pour insérer les servomoteurs, et réorganisation complète de l'ordre de câblage pour correspondre au sens de communication natif (ID 6 à 1).
- **Statut :** Résolu.

## 💡 Idées & observations

- Bien que l'impression 3D locale en PLA soit extrêmement avantageuse économiquement, les variations thermiques lors de l'impression sur des machines volumineuses altèrent légèrement les cotes par rapport aux kits officiels injectés. Il est conseillé de prévoir une marge de tolérance de +0.1mm sur les futurs designs de préhenseurs.
- L'abandon forcé de la simulation n'est pas un frein au projet : l'arrivée conjointe du bras Leader et des moteurs permet de basculer à 100 % sur l'environnement réel, éliminant d'office le problème complexe du transfert de la simulation à la réalité (_Sim-to-Real gap_).
  Mais il sera en revanche intéréssant de garder à l'idée la simulation. En effet la simulation Isaac est très puissante et permet de record des dataset virtuelles qui se rapprochent de la réalitée. L'avantage du virtuel c'est qu'on peut crééer beacoup d'environements différents (objets/background) et donc récord beacoup de datasets différentes dans à avoir une contrainte matérielle.

## 📋 Plan pour la semaine prochaine

- [x] Réaliser l'adressage électronique et le flashage des IDs (6 à 1) de la mémoire EEPROM de chaque moteur du bras Leader.
- [x] Procéder à la calibration cinématique globale du duo Leader/Follower via le script natif `lerobot-calibrate`.
- [x] Enregistrer les premières démonstrations physiques propres (50+ épisodes) sur une tâche de saisie rigide simple pour valider la pipeline d'imitation learning
- [ ] mettre en place plusieurs mouvements différents pour diversiffiers les tests en rigide et souple (peut s'étaller sur les semaines restantes).

## ❓ Questions pour l'encadrant

- Recevra-t-on d'autres caméras ? Si une commande à été faite autant l'utiliser. Plus de caméras = plus de précisions.
