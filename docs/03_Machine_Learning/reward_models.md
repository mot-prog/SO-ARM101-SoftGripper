# Reward models

**_a completer_**
intro ...

## [SARM](https://huggingface.co/docs/lerobot/main/en/sarm)

### Train une policie avec [RA-BC](https://huggingface.co/docs/lerobot/main/en/sarm?annotation_mode=dual&verify_mode=single_stage&mode_explanation=single_stage#step-5-optional-train-policy-with-ra-bc) après l'entraînement :

Une fois que SARM s'est entraîné sur la dataset, on utilise ra-bc weight pour dire à notre SARM de noter chaque frames de chaque épisodes le progrès réalisé entre 0 et 1. A la fin de sa notation SARM cré un `sarm_progress.parquet`.
Ensuite on entraîne une policy (PI0, PI05, SMOLVLA) sur cette dataset avec ra-bc, il ira chercher par défaut ce .parquet pour s'entraîner (ou on explicite le nom).

Le [**kappa**](https://huggingface.co/docs/lerobot/main/en/sarm?annotation_mode=dual&verify_mode=single_stage&mode_explanation=single_stage#step-5b-train-policy-with-ra-bc) est le seuil quel échantillons on le poids total (w=1). Ce paramètre va rendre notre entraînement via ra-bc plus ou moins efficace.

> [!tip] On wanDB
> Si il y a trop d'échantillons à 1 c'est que notre kappa est trop bas. Dans ce cas entraîner avec ra-bc est presque inutile donc il faut bien paramétrer ce paramètre.
>
> ```python
>
> # Option 1: Set kappa = delta_mean (medium selectivity)
> --sample_weighting.kappa=0.03
>
> # Option 2: Set kappa = delta_mean + delta_std (high selectivity)
> --sample_weighting.kappa=0.05
>
> # Option 3: Set kappa = delta_mean + 2*delta_std (very selective)
> --sample_weighting.kappa=0.07
> ```
