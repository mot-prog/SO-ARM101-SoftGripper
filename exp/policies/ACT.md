# ACT

## Dataset red cylinder rgb

**Observation :**

- Cylindre droit, boite droite sur le côté (situation la plus récurente dans la dataset) :

On a logiquement ici le plus de succès. Chaque sessions de 60s offre une situation différente. Je dirais que 50% du temps il l'attrappe parfaitement et 30% de ces cas il le dépose correctmeent dans la boîte.

- Cylindre perpendiculaire, boite droite sue le côté :

Le taux de succès pour attraper l'objet ici est bien inférieur (pas assez d'essai pour faire un %), une fois qu'il réussi à l'attraper sont taux de succès pour le déposer dans la boîte reste le même que la situation précédente.

- Cylindre quelconque, boîte centrée :

Qaund le cylindre est trop sur le côté il ne le voit pas et donc il rentre dans une session buggée (voir plus bas).
Si il arrive à prendre le cylindre le taux de succès pour qu'il le dépose dans la boîte chute drastiquement ici. Il le dépose 4/5 fois à la postiiton initiale de la boîte. Ceci me semble logique car je n'ai pas record beacuoup d'épisodes ou la boîte change de position.

- Observation grappin :

La prise se fait la plus part du temps de manière fluide, mais assez souvent il s'arrête au dessus de l'objet et essaye de le prendre sauvagement (voir si je n'ai pas fait de mouvmeent brusques lors de mes record). La plus part du temps il le relâche correctement mais c'est arrivé quelques fois ou il ne le relâche pas complètement et le garde.

- Problèmes récurrents rencontrés :
  - la prise se fait globalement très souvent dans le vide très proche de l'objet, si celui-ci n'est pas proche du centre. Je suppose que si je parviens à récupérer une autre caméra le modèle pourrais voir le cylindre qui donc serait hors du champ de vu de la caméra du wrist. Cela permettrais d'augmenter le nombre de cas différents.
  - tout le long du rollout j'ai un warning qui indique : `WARNING 2026-07-08 11:49:42 gies/base.py:75 Record loop is running slower (10.6 Hz) than the target FPS (30.0 Hz). Dataset frames might be dropped and robot control might be unstable. Common causes are: 1) Camera FPS not keeping up 2) Policy inference taking too long 3) CPU starvation`. Cela peut causer des imprécisions, donc voir comment régler cela.
  - Si le bras ne trouve pas le cylindre la première fois et qu'il regarde trop loins, alors il rentre dans une session buggée ou il essaye en permanence d'attrapper le cylindre dans le vide. Donc il se bloque dans ce cycle et je dois l'arrêter.
