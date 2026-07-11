# HEIL-SERL

https://huggingface.co/docs/lerobot/hilserl

_lerobot_ utilise HIL-SERL, un workflow qui permet d'entraîner une policy en la corrigeant en live avec le leader.
L'odre approprié d'après ce que j'ai pu voir c'est :

1. on record une data set avec 50% de succès et 50% de fail.
2. on entraîne un _reward model_ (SARM) avec cette dataset pour qu'il note les vidéos en fonction du succès.
3. on record une vrai dataset avec 100% de success rate.
4. On met en place le workflow de HIL-SERL sur cette dataset avec ce reward model en //, tout en corrigeant le robot en live. Normalement plus le robot essaye de le mouvmeent moins il sera nécessaire d'avoir une aide humaine. Le but c'est d'arriver proche du 100% de success rate.
