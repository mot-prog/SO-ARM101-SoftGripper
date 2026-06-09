# 📖 Guide du Stagiaire — SO-ARM100 / Préhenseur Souple

> Ce document est ton compagnon de route pour les 2 mois de stage. Il n'est pas là pour te contraindre, mais pour t'aider à travailler de manière rigoureuse, à progresser efficacement, et à tirer le maximum de cette première expérience en laboratoire de recherche.

---

## 🧭 Bienvenue dans la recherche

Faire de la recherche, c'est différent d'un TP ou d'un projet scolaire. Il n'y a pas de corrigé, pas de bonne réponse garantie au fond du manuel. Tu vas explorer un territoire en partie inconnu, tomber sur des obstacles imprévus, et parfois passer une semaine entière sur un problème qui se résoudra en une ligne de code ou un ajustement mécanique.

C'est **normal**. C'est même la définition du travail scientifique.

Ce guide te donne les outils pour ne pas te perdre dans cette exploration, documenter ce que tu apprends, et produire un travail dont tu pourras être fier(e) à la fin.

---

## 📅 Feuille de route — 8 semaines

| Semaine | Objectif principal | Livrable attendu |
|---------|-------------------|-----------------|
| 1 | Prise en main : montage SO-ARM100, installation LeRobot, premier mouvement | Premier commit + `journal/semaine_01.md` |
| 2 | Bibliographie préhenseurs souples + IceSL ; imprimer les pièces CAO | Fiche de lecture dans le journal |
| 3 | Télécharger et tester les modèles pré-entraînés sur préhenseur rigide | Données de test dans `experiments/` |
| 4 | **Point mi-stage** — Collecte de démonstrations téléopérées sur objets fragiles | Jeu de données dans `learning/data/` |
| 5 | Conception du préhenseur souple sous IceSL, première impression | Fichiers CAO dans `cad/soft_gripper/` |
| 6 | Entraînement du modèle sur le préhenseur souple | Script + logs dans `learning/` |
| 7 | Évaluation comparative rigide vs souple, analyse des résultats | Tableaux de résultats dans `results/` |
| 8 | Rédaction rapport, nettoyage repo, présentation | Rapport final + repo propre |

---

## 📓 Journal de Bord

> **Le journal de bord est l'outil le plus important de ce stage. Tiens-le religieusement.**

En recherche, ce qui n'est pas écrit n'existe pas. Tu vas avoir des idées, faire des observations, rencontrer des erreurs — si tu ne les consignes pas immédiatement, tu les oublieras. Le journal te permet aussi de retracer ton raisonnement, montrer ton évolution à ton encadrant, et constituer la matière première de ton rapport.

### Structure de ton journal

```
journal/
├── semaine_01.md
├── semaine_02.md
├── ...
└── semaine_08.md
```

**Modèle d'entrée hebdomadaire :**

```markdown
# Journal — Semaine XX (du JJ/MM au JJ/MM)

## ✅ Ce que j'ai fait cette semaine
-

## 🧠 Ce que j'ai appris
-

## 🚧 Difficultés rencontrées
- Problème :
- Tentatives :
- Statut : résolu / en cours / bloqué

## 💡 Idées & observations
-

## 📋 Plan pour la semaine prochaine
- [ ]
- [ ]

## ❓ Questions pour l'encadrant
-
```

### Règles du journal
- **Une entrée par semaine minimum**, idéalement mise à jour chaque soir (5 minutes)
- **Sois précis** : "le modèle ne préhende pas bien" ➜ "taux de succès 3/10 sur les œufs, doigts glissent sur la surface lisse"
- **Note les paramètres** : nombre d'épisodes d'entraînement, taux de succès, type d'objet, conditions

---

## 🗂️ Utilisation de GitHub

Chaque commit est une trace horodatée de ton travail. Minimum **3 commits par semaine**.

| Préfixe | Usage | Exemple |
|---------|-------|---------|
| `feat:` | Nouvelle fonctionnalité | `feat: add soft gripper CAD v1` |
| `exp:` | Données / résultats expérimentaux | `exp: add grasping test results week 3` |
| `docs:` | Journal, documentation | `docs: journal semaine 02` |
| `fix:` | Correction | `fix: correct IceSL infill parameter` |
| `wip:` | Travail en cours | `wip: training ACT policy on soft gripper` |

---

## 🔬 Section Spécifique — SO-ARM100 & Préhenseurs

### 🛠️ Environnement de travail à maîtriser

**Semaine 1 — Checklist d'installation**
- [x] Cloner le repo SO-ARM100 : `git clone https://github.com/TheRobotStudio/SO-ARM100`
- [x] Installer LeRobot : `pip install lerobot`
- [ ] Vérifier la communication avec les servomoteurs (port série, IDs)
- [ ] Effectuer un premier mouvement téléopéré
- [ ] Installer IceSL : https://icesl.loria.fr/

### 🧪 Protocole expérimental — Collecte de démonstrations

Pour chaque session de collecte de données, noter dans le journal :
```
Date :
Objet testé :
Matériau / masse / dimensions :
Nombre d'épisodes collectés :
Taux de succès observé :
Anomalies notées :
```

### 📊 Métriques de comparaison rigide vs souple

Pour l'étude comparative, mesurer systématiquement :

| Métrique | Unité | Comment mesurer |
|----------|-------|----------------|
| Taux de succès de saisie | % | Nb succès / nb essais (min. 20 essais) |
| Force de saisie estimée | N | Capteur de force si disponible |
| Déformation de l'objet | mm | Règle / pied à coulisse avant/après |
| Temps de saisie | s | Chronomètre / timestamp vidéo |

### 💡 Questions de recherche à garder en tête

Durant tout le stage, garde ces questions en tête et note tes observations dans le journal :

1. Le préhenseur souple adapte-t-il mieux sa forme à l'objet que le rigide ?
2. Quels types d'objets bénéficient le plus du préhenseur souple ?
3. La politique apprise sur le rigide se transfère-t-elle sans ré-entraînement ?

### 📚 Références clés à lire en priorité

1. Documentation LeRobot — https://huggingface.co/lerobot
2. Documentation IceSL — https://icesl.loria.fr/
3. *Soft Grippers in Robotics: Progress of Last 10 Years*, MDPI Machines, 2024

---

## 🤝 Suivi avec l'encadrant

- **Réunion de lancement** : semaine 1
- **Point hebdomadaire** : basé sur `journal/semaine_XX.md` — prépare tes questions à l'avance
- **Point mi-stage** : semaine 4, bilan et réorientation si besoin
- **Réunion de clôture** : semaine 8

> Règle d'or : si tu es bloqué depuis plus de **2 heures**, envoie un message à l'encadrant avec une description précise du problème et ce que tu as déjà essayé.

---

## 📝 Rapport de Stage — Structure recommandée

```
1. Introduction & contexte (robotique souple, préhension d'objets fragiles)
2. État de l'art (préhenseurs souples, apprentissage par imitation)
3. Plateforme expérimentale (SO-ARM100, LeRobot, IceSL)
4. Conception du préhenseur souple
5. Résultats — comparaison rigide vs souple
6. Discussion & limites
7. Conclusion & perspectives
Annexes (code, données brutes, fichiers CAO)
```

---

*Document maintenu par l'équipe DEFROST – Inria Lille | research-Polytech-Internships*
