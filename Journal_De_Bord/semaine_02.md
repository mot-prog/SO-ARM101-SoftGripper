# Journal — Semaine 2 (du 08/06 au 12/06)

## ✅ Ce que j'ai fait cette semaine

<p align="center">
  <img src="../Images/Journal/gripper_first_test.jpg" alt="Test du préhenseur" width="40%" style="border-radius: 15px;"><br><br>
  <em>Figure 1 : Premier test d'intégration du préhenseur à effet Fin Ray (FRE).</em>
</p>

<p align="center">
  <img src="../Images/Journal/Parallel_gripper.png" alt="Préhenseur à mâchoires parallèles" width="40%" style="border-radius: 15px;"><br><br>
  <em>Figure 2 : Modélisation du préhenseur souple à mâchoires parallèles.</em>
</p>

<p align="center">
  <img src="../Images/Journal/Parallel_gripper_real.jpg" alt="Préhenseur à mâchoires parallèles" width="40%" style="border-radius: 15px;"><br><br>
  <em>Figure 3 : Photo du préhenseur souple à mâchoires parallèles.</em>
</p>

<br>

- **Validation logicielle :** Collaboration avec Moïse pour finaliser la calibration des servomoteurs. Le bras robotique est désormais fonctionnel et réagit correctement aux commandes.
- **Fabrication additive :** Impression 3D des pièces modélisées lors de la semaine 1, en combinant des matériaux adaptés aux contraintes mécaniques : du TPU pour les structures souples (nageoire) et du PLA pour les éléments rigides.
- **Assemblage et intégration :** Montage de la nouvelle pince sur l'effecteur terminal du bras robotique et réalisation des premiers tests d'actionnement avec les servomoteurs (tests concluants).
- **Conception CAO :** Modélisation d'une variante de préhenseur souple à mâchoires parallèles, intégrant des brides de fixation rigides (*Fixed Clamps*).

## 🧠 Ce que j'ai appris
- **Biomécanique & Conception :** Approfondissement du rôle des brides de fixation rigides sur des structures souples. En m'appuyant sur l'étude de Mohammad Sheikhsofla et al., j'ai compris comment optimiser la transmission de l'effort et limiter la déformation parasite de la base du préhenseur pour augmenter sa force de maintien (*grip*).

## 🚧 Difficultés rencontrées
- **Problème :** Modélisation structurelle complexe de la géométrie Fin Ray (épaisseurs, angles des nervures) afin qu'elle reproduise fidèlement le comportement observé dans les résultats de simulation de l'équipe de Mohammad Sheikhsofla.
- **Tentatives :** Réalisation de plusieurs itérations de modélisation pour trouver le bon équilibre entre la flexibilité nécessaire à l'adaptation de forme (matériau TPU), la rigidité requise pour la préhension.
- **Statut :** **Résolu**. Modèle fonctionnel validé et imprimé.

## 💡 Idées & observations
- **Axe d'amélioration pour les tests :** Il serait pertinent de concevoir un design de pince reprenant la cinématique angulaire (mâchoires en ciseaux/pivot) plutôt qu'une cinématique strictement parallèle. Cela permettrait une comparaison beaucoup plus directe et rigoureuse avec la pince d'origine du bras robotique, qui fonctionne sur ce même principe angulaire.

## 📋 Plan pour la semaine prochaine
- [ ] Élaborer le protocole et commencer les tests comparatifs de préhension entre la pince d'origine et la nouvelle pince FRE avec brides de fixation.
- [ ] Modéliser la variante "angulaire" de la pince FRE pour préparer une comparaison optimale.
- [ ] Programmer avec Moïse des routines Python basiques avec LeRobot pour automatiser les tests de saisie d'objets.

## ❓ Questions pour l'encadrant
- Le laboratoire dispose-t-il d'un dynamomètre (ou de capteurs de force) que je pourrais utiliser pour concevoir un banc de test quantitatif mesurant la force de préhension des différentes pinces ?
- Avez-vous des informations concernant la date de réception des nouveaux bras robotiques ?