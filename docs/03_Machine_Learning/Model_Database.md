# Base de données Modèles LeRobot (SO-101)

> 19_06.md

| Nom du Modèle (Repo ID)           | Tâche (Task) | Nbr Caméras | Angles Caméras | Dataset associé           | Remarques                                            |
| :-------------------------------- | :----------- | :---------- | :------------- | :------------------------ | :--------------------------------------------------- |
| `lerobot/smolvla_so100_pickplace` | Pick & Place | 2           | Top, Wrist     | `lerobot/so100_pickplace` | SOTA Vision-Language. Idéal si on a 2 webcams.       |
| `[insérer un autre ID]`           | Grasping     | 1           | Global POV     | `[ID du dataset]`         | Parfait si le tuteur ne fournit qu'une seule caméra. |

TakuyaHiraoka/act_so101_pick_diverse_objects
Sa74ll/smolvla_so101_pickandplace

- Pre-trained models for tests (SO-101) :

> 22_06.md

| Nom du Modèle (Repo ID)                                                                                       | Tâche (Task)                                          | Nbr Caméras | Angles Caméras | Dataset associé                               | Remarques                                            |
| :------------------------------------------------------------------------------------------------------------ | :---------------------------------------------------- | :---------- | :------------- | :-------------------------------------------- | :--------------------------------------------------- |
| `Sa74ll/smolvla_so101_pickandplace`                                                                           | Pick & Place a red lego into a plastic box            | 2           | Top, Wrist     | `lerobot/svla_so101_pickplace`                | SOTA Vision-Language. Idéal si on a 2 webcams.       |
| `TakuyaHiraoka/act_so101_pick_diverse_objects`                                                                | Take multiple objects                                 | 1           | Wrist POV      | `TakuyaHiraoka/so101_pick_diverse_objects`    | Parfait si le tuteur ne fournit qu'une seule caméra. |
| `Jingyi-Z/pi0_so101`                                                                                          | Pick up the red ball and place it in the plastic bowl | 2           | Wrist and top  | `Lnrbhaw/so101-pickplacetest_20260615_113608` |                                                      |
| [`edge-inference/smolvla-so101-pick-orange`](https://huggingface.co/edge-inference/smolvla-so101-pick-orange) | pick up orange and put them in a bowl                 | 2           | Front and top  | `LightwheelAI/leisaac-pick-orange`            | Dataset fait sur simulation                          |
