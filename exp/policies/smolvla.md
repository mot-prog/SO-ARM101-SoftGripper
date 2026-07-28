# Smovla

## Dataset red cylinder rgb

# Smolvla

### pickup cylinder rgb

### Test de smolvla à 8000 essais (4h training):

Résultats très intéréssants.

- **Négatif :** Il n'arrive absolument jamais à l'attraper. Il se dirige toujours trop à gauche par rapport à l'objet. Comme ACT, si il ne trouve pas l'objet directement, il se met à attrapper de l'aire en boucle en allant de plus en plus à gauche. Déjà qu'avec la position initiale du cylindre il n'y arrive pas, alors si on bouge en plus un peut l'angle, il est complètement perdu. L'erreur de fréquence qu'on avait avec ACT est encore pire ici. Je suis à ~3Hz au lieu des 30Hz de la caméra.
- **Positif :** Comme obesrvé dans une vidéo youtube, les mouvements sont plus fluides qu'avec ACT. Si je lui donne moi même l'objet il arrive parfaitement à le prendre. Et plus de 50% du temps à le mettre dans la boîte, ce qui est meilleurs qu'ACT déjà ! Il a même réussi une fois à s'adapter à la position de la boîte !
  Contrairement à l'ACT, si il n'a pas l'objet dans les mains il va preque automatiquement essayer de le reprendre plutot que de transporter du vide dans la boîte. Gros points positif -> j'ai fait les même tests avec le tournevis et il fait les mêmes mouvements.
  > ACT y arrivait parfois si je lui donnais mais n'allait jamais aller le chercher de lui même.

**CCL :** smovla à 8000 essais semble déjà plus fluide et précis dans ses mouvements qu'ACT à 30k essais. Mais le temps d'entraînement est largement supérieur à celui d'ACT.

### Test de smolvla à 16000 essais (8h training):

- **Pick up:**
  Toujours presque impossible d'attrapper le cylindre. Elle va presque toujours chercher dans la même zone vers la gauche. Si le cylindre est trop près il essaye de l'attraper sur l'extremitée top et quand il est trop loin sur l'extrémitée bottom.
  Mais contrairement à 8000 essais maintenant quand le sylindre est dans la bonne zone, elle arrive à l'attrapper de temps en temps.
  La plus part tu temps elle voit le cylindre mais n'arrive pas à se mettre à son niveau pour l'attrapper.
- **grappin :**
  Ici smovla est bien plus performante qu'ACT. La saisie est fluide et elle ne fait pas de gros mouvement qui ferait rouler le cylindre. Mais souvent elle l'ouvre à côté de celui-ci et ne "comprend" pas comment se repositionner dessus et donc à tendance à le pousser.
  Si je le met à son niveau (donc en dessous du grappin ou directment dans le grappin) dans ce cas elle arrive bien à juger la hauteur et à prendre correctement le cylindre.
- **box :**
  Une fois le cylindre attrapé, le dépo dans la boîte se fait pratiquement sans problèmes. Parfois il le dépose trop proche, mais globalement il le dépose correctement du moment que je laisse la boîte dans sa zone de confort.

**CCL**: J'espère qu'à 30 000 essais il arrivera à pick up dans une zone bien plus grande. Je pense que globalement il sera meilleurs qu'ACT mais sincèrement je ne pense pas arriver au 70% de succès.

### Test de smolvla à 30 000 essais :

Les résultats sont vraiments décevants. On a excatement les même avantages et inconvénients qu'à 16000 essais. Impossible d'attrapper le cylindre. Un fois attrapé il arrive à le déposer dans la boîte si et seulement si celle-ci est dans sa zone de confort.

**ccl :** Je ne sais pas si j'ai fait une erreure quelque part mais par rapport à cette procédure ACT est bien plus intéressant et moins coûteux.

> ce test est à refaire sous des conditions lumineuses différentes.

## Dataset cube 2 cam

**Observations :**

**Task:** Pick up a cube from a random position and place it into a box.
**Variable:** Position of the target box.

| Box Position        | Trials | Successes | Success Rate | Observations                                                                                                                                                                 |
| :------------------ | :----- | :-------- | :----------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Right**           | 10     | 5         | 50%          | Unable to rotate when the cube isn't facing the camera. Sometimes hit the box whan placement but good success.                                                               |
| **Top Right**       | 10     | 3         | 30%          | Same rotation issue. Try to catch it to far away. It is often to low o place it so it moves the box.                                                                         |
| **Top Left**        | 10     | 4         | 40%          | Much more able to catch the cube. But struggle to place it with the distance. Often tries to place it on the left.                                                           |
| **Left**            | 10     | 2         | 20%          | Handle way better the rotation. But unpresize when it comes to take it. Too low to place it in the box, it pushes it on the side.                                            |
| **Middle (Center)** | 10     | 2         | 20%          | Most of the time tries to take the box. It tries first to take the cube to far away and then takes the box. If he manage to take the cube, it places it perfectly in the box |

**Conculsion :** Smolvla hardly handle the rotation of the wrist. It often mises the cube, the grippre is too close or to far away from the cube.
It places it well in the wooden box and change in live direction if the box moves; But it is often too low and pushes away the box.
