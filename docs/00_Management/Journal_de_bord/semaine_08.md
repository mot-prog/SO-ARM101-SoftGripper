# Journal — Semaine 08 (du 27/07 au 31/07)

## ✅ Ce que j'ai fait cette semaine

- Installation et configuration des préhenseurs souples (Soft Grippers) pour la phase finale de comparaison expérimentale avec le préhenseur rigide.

- Création d'un nouvel adaptateur de caméra (modélisé sous Blender) pour corriger l'orientation inversée induite par le montage des préhenseurs souples, et collecte d'un nouveau dataset adapté.

- Réalisation d'une campagne de collecte de données massive pour la tâche du mannequin (insertion d'endoscope), passant de 70 à 250 épisodes au total pour maximiser la variance spatiale.

- Résolution des problèmes de synchronisation du cache Hugging Face (`keyword-only argument: 'response'`) via le téléchargement manuel des datasets et la copie locale profonde (`cp -rL`).

- Mise en place du pipeline d'annotation SARM (Stage-Aware Reward Modeling) en utilisant le modèle de vision `Qwen2.5-VL-3B-Instruct` pour générer automatiquement les sous-tâches textuelles (`dense_subtasks`).

- Exécution des tests expérimentaux finaux comparant les performances d'ACT sur le préhenseur rigide face aux préhenseurs souples, avec documentation détaillée des résultats.

## 🧠 Ce que j'ai appris

- **Loi de l'échelle des données (Scaling Law) :** Le passage de 70 à 250 épisodes sur la tâche du mannequin a radicalement transformé les performances de la politique ACT. Avec suffisamment de variance dans les données, l'IA devient capable de s'accommoder de marges d'erreur plus grandes et, surtout, apprend à s'arrêter proprement une fois la tâche accomplie au lieu d'osciller indéfiniment.

- **Filtrage des données par récompense (RA-BC) :** J'ai compris le rôle crucial du paramètre `kappa` lors de l'entraînement d'une politique post-SARM. Il détermine le seuil de sélectivité : un `kappa` trop bas donne un poids maximal à trop d'échantillons médiocres, rendant l'étape de Reinforcement Learning inutile. Il doit être ajusté en fonction de la déviation standard des annotations.

- **Mécanique du cache LeRobot :** Les scripts d'annotation nécessitent une présence physique des données dans l'arborescence locale (`~/.cache/huggingface/lerobot/...`). Un simple pointeur vers le Hub provoque des erreurs d'arguments lors de l'exécution des scripts de traitement.

## 🚧 Difficultés rencontrées

- **Problème :** Incompatibilité cinématique avec le préhenseur souple. Son montage imposait une rotation de 90° de la caméra, ce qui inversait l'ouverture de la pince. L'IA se plaçait donc systématiquement du mauvais côté de l'objet.

- **Tentatives :** Abandon de l'ancienne politique, conception d'un support de caméra spécifique imprimable pour les têtes souples, et enregistrement d'un tout nouveau jeu de données de 100 épisodes ciblant un cube bleu.

- **Statut :** Résolu.

- **Problème :** Dépassement de la capacité mémoire (VRAM) lors de l'annotation automatique du dataset SARM. Le modèle de vision par défaut pesait 90 Go.

- **Tentatives :** Modification du script Python pour faire appel à une version quantifiée et optimisée du modèle (`Qwen/Qwen2.5-VL-3B-Instruct`), ne nécessitant qu'environ 12 Go de VRAM.

- **Statut :** Résolu.

## 💡 Idées & observations

- Les IA d'imitation motrice ne comprennent pas la géométrie de leur propre corps. Si l'on tourne la caméra ou que l'on inverse l'ouverture de la pince, le modèle est totalement incapable de transposer sa logique spatiale. Le couplage Vision-Action est strictement lié au point de vue de l'entraînement.

- Bien que le pipeline SARM (Reward Modeling) soit technologiquement fascinant pour filtrer les erreurs humaines, son coût en temps de calcul est exorbitant comparé à un modèle ACT. Dans le cadre d'une tâche d'insertion simple (comme le mannequin), il est souvent bien plus rentable d'appliquer la "force brute" (ajouter 200 vidéos manuellement) que de tenter d'optimiser mathématiquement un petit dataset de 70 vidéos.

## 📋 Plan pour la semaine prochaine

- [x] Peaufiner le rapport/dossier de stage : relire, structurer et mettre en page les données expérimentales pour rendre le rendu final parfaitement propre, professionnel et lisible.
