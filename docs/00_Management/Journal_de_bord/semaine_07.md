# Journal — Semaine 07 (du 20/07 au 24/07)

## ✅ Ce que j'ai fait cette semaine

- Enregistrement d'un nouveau jeu de données ciblant spécifiquement la préhension du cube bleu avec de nombreuses variations d'angles, de positions et de localisations de la boîte de dépose.
- Résolution des conflits de fusion (merge) de datasets créés avec des versions différentes de LeRobot via la modification manuelle des métadonnées (`info.json`) et le réalignement des identifiants (Repo ID).
- Déploiement et tests d'entraînement comparatifs pour comprendre l'impact du _Batch Size_ sur la vitesse d'apprentissage (tests à 8 vs 64 sur ACT, et tests d'OOM sur PI05).
- Configuration avancée et intégration de la seconde caméra (Geek Camera endoscope) pour faire des tests chirurgicaux.
- Lancement de l'entraînement de la politique PI05 sur une machine externe (tour) équipée de 24 Go de VRAM pour surmonter les limites matérielles du PC portable.

## 🧠 Ce que j'ai appris

- **Mathématiques de l'optimisation (Batch Size vs Steps) :** J'ai compris que la vitesse d'apprentissage n'est pas proportionnelle aux itérations (_steps_) mais aux images traitées. Avec un batch size de 64, le modèle traite 64 images par itération, contre 8 avec un batch de 8. L'IA a donc besoin de 8 fois moins de _steps_ pour atteindre la même convergence. La relation n'étant pas parfaitement linéaire, il est plus pertinent de fixer une limite de _steps_ très haute (ex: 200k) et de configurer une sauvegarde régulière (`save_freq=10000`) pour interrompre l'entraînement dès que la courbe de perte (Loss) se stabilise.
- **Architecture SARM (Stage-Aware Reward Modeling) :** Le SARM ne sert pas directement à entraîner la politique d'imitation, mais à filtrer et évaluer dynamiquement les épisodes. En annotant les trajectoires (ex: `dense_only` ou `dual`), SARM attribue une note (Reward) qui permet d'utiliser le Reinforcement Learning (ex: algorithme SAC) pour corriger et "punir" l'IA en temps réel.
- **Optimisation de la mémoire PyTorch :** Pour forcer le chargement du modèle PI05 (Paligemma/SigLIP) sur une machine limitée en VRAM, j'ai découvert l'usage crucial des drapeaux d'allocation dynamique `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` combiné à `--policy.gradient_checkpointing=true` et `--policy.dtype=bfloat16`.
- **Intégration de l'endoscope geek :** Cette caméra est spécial et donc ne se range pas dans `/dev/videoX` comme le reste des caméra openCV. Pour fair fonctionner les scripts de _lerobot_ j'ai utilisé un script open source qui permet de crééer un port virtuel (`/dev/video9`) et en live d'y glisser les informations de la caméra. Pour que cela fonctionne il a fallu commenter des vérifications du code de _lerobot_.

## 🚧 Difficultés rencontrées

- **Problème :** Impossibilité d'entraîner le modèle massif PI05 sur mon PC portable. Crash immédiat (Out of Memory) car le modèle de base occupe 9.35 Go de VRAM avant même de commencer les calculs de gradients.
- **Tentatives :** Réduction du batch size à 1, désactivation de la compilation du modèle (`--policy.compile_model=false`), gel de l'encodeur de vision (`--policy.freeze_vision_encoder=true`).
- **Statut :** Contourné (J'ai migré l'entraînement de PI05 vers une station de travail dotée de 24 Go de VRAM, atteignant 14 Go d'utilisation avec un batch size de 1).
- **Problème :** Conflit de pilotes Linux avec les webcams génériques virtuelles (`v4l2loopback`). Une mise à jour système a désynchronisé le noyau (`6.12.95`) et ses en-têtes (`6.12.96`), empêchant l'activation de la seconde caméra.
- **Tentatives :** Identification du "Kernel Mismatch", mise à jour globale du système (`pacman -Syu`) et redémarrage pour réaligner les versions du module DKMS.
- **Statut :** Résolu.

## 💡 Idées & observations

- **Bilan d'évaluation PI05 (Libero) :** Le modèle fondation PI05 s'est révélé être une immense déception pour notre cas d'usage. Bien qu'il exige des ressources matérielles colossales, il échoue dans 80% des cas en configuration centrale et dans 100% des cas sur les angles morts. Ses mouvements sont erratiques (vibrations très rapides) et il souffre d'un manque d'auto-correction (il heurte violemment la boîte au lieu de l'ouvrir).
- **Le problème de la tâche "Invisible" :** Lorsque PI05 est perturbé, il tente de résoudre la tâche dans le vide (ex: il mime le lâcher du cube au-dessus d'une boîte imaginaire à gauche de la table). Cela prouve que le modèle est en _overfitting_ de trajectoire pure et n'utilise pas réellement la vision pour valider ses actions.
- À l'inverse, **ACT** (qui est beaucoup plus léger) reste notre meilleure option : il apprend vite et gagne en précision de façon impressionnante lorsqu'on réduit l'espace de variance (ex: fixer 4 zones de départ claires).

## 📋 Plan pour la semaine prochaine

- [ ] Après la modification de la pièce 3d de la _wrist_ caméra, record la dataset chirugicale et entraîner SARM dessus en le configurant en _dual_. Ensuite entraîner une policie acceptant SARM. (fait à 50%, il reste à entraîner smolvla dessus).
- [x] Conclure définitivement que la politique ACT (multicaméras) est la plus adaptée pour la suite du stage, et abandonner PI05/SmolVLA compte tenu des contraintes matérielles.
- [x] Concevoir la procédure d'évaluation finale (Rigide vs Souple) avec le modèle ACT entraîné.
- [x] Définir une grille de métriques de succès (ex: temps de complétion, glissement de l'objet, force appliquée) pour la rédaction du rapport de stage.

## ❓ Questions pour l'encadrant

- Maintenant que le workflow de bout-en-bout (de la collecte de données avec deux caméras jusqu'au déploiement d'une politique ACT fonctionnelle) est validé, à quelle date précise prévoyons-nous l'intégration du préhenseur souple imprimé par Raphaël pour entamer la phase de tests finaux de mon stage ?
