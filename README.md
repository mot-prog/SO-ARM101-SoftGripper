# 🦾 SO-ARM100 — Préhenseur Souple / Soft Gripper

> **FR** — Développement d'un préhenseur souple anisotrope pour le robot SO-ARM100 (LeRobot / Hugging Face) et évaluation comparée avec un préhenseur rigide pour la manipulation d'objets fragiles.
>
> **EN** — Development of an anisotropic soft gripper for the SO-ARM100 robot (LeRobot / Hugging Face) and comparative evaluation with a rigid gripper for fragile object manipulation.

![Stage](https://img.shields.io/badge/Stage-2026-blue) ![Durée](https://img.shields.io/badge/Durée-2%20mois-green) ![Niveau](https://img.shields.io/badge/Niveau-Bac%2B4%2F5-orange) ![Domaine](https://img.shields.io/badge/Domaine-Robotique%20%7C%20ML%20%7C%20Fabrication%20additive-purple)

---

## 🎯 Objectif / Objective

**FR** — Ce stage vise à concevoir, imprimer et évaluer un préhenseur souple à structure anisotrope pour le bras robotique open-source SO-ARM100. Les modèles d'apprentissage par imitation entraînés sur le préhenseur rigide seront transférés sur le préhenseur souple, et une étude comparative quantitative sera conduite.

**EN** — This internship aims to design, print and evaluate an anisotropic soft gripper for the open-source SO-ARM100 robotic arm. Imitation learning models trained on the rigid gripper will be transferred to the soft gripper, and a quantitative comparative study will be conducted.

---

## 🔬 Verrous scientifiques / Scientific Challenges

- **FR** Transfert de politique sans ré-entraînement (*zero-shot transfer*) entre préhenseurs de compliance différente
- **FR** Impression de structures souples anisotropes via [IceSL](https://icesl.loria.fr/) (LORIA/Inria)
- **EN** Policy transfer without retraining (*zero-shot transfer*) between grippers of different compliance
- **EN** Printing anisotropic soft structures via [IceSL](https://icesl.loria.fr/) (LORIA/Inria)

---

## 🗂️ Structure du dépôt / Repository Structure

```
SO-ARM100-SoftGripper/
├── docs/                  # Sujet de stage complet / Full internship description
│   └── sujet_stage.md
├── cad/                   # Fichiers CAO / CAD files
│   ├── rigid_gripper/
│   └── soft_gripper/
├── firmware/              # Code embarqué / Embedded code
├── learning/              # Scripts LeRobot (entraînement, évaluation)
│   ├── train.py
│   └── evaluate.py
├── results/               # Données expérimentales / Experimental data
└── README.md
```

---

## 🛠️ Stack technique / Tech Stack

| Outil | Rôle |
|-------|------|
| [SO-ARM100](https://github.com/TheRobotStudio/SO-ARM100) | Bras robotique open-source |
| [LeRobot – Hugging Face](https://huggingface.co/lerobot) | Framework d'apprentissage |
| [IceSL](https://icesl.loria.fr/) | Impression structures souples anisotropes |
| Python / PyTorch | Entraînement et évaluation des modèles |

---

## 📚 Références / References

- Hugging Face LeRobot — https://github.com/huggingface/lerobot
- SO-ARM100 GitHub — https://github.com/TheRobotStudio/SO-ARM100
- IceSL LORIA — https://icesl.loria.fr/

---

## 📬 Contact

📧 [firstname.name@inria.fr] — `Candidature Stage SO-ARM100-SoftGripper – [Votre Nom]`

*Voir l'[organisation](https://github.com/research-Polytech-Internships) pour tous les sujets disponibles.*
