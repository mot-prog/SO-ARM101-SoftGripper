import time

from lerobot.motors.feetech import FeetechMotorsBus

from robot_config import LIMITES_MOTEURS, MOTEURS_FOLLOWER, PORT_USB

bus = FeetechMotorsBus(port=PORT_USB, motors=MOTEURS_FOLLOWER)
bus.connect()


GRIPPER_OUVERT = 2800
GRIPPER_FERME_SUR_OBJET = 1650

position_repos = {
    "shoulder_pan": bus.read("Present_Position", "shoulder_pan", normalize=False),
    "shoulder_lift": bus.read("Present_Position", "shoulder_pan", normalize=False),
    "elbow_flex": bus.read("Present_Position", "elbow_flex", normalize=False),
    "wrist_flex": bus.read("Present_Position", "wrist_flex", normalize=False),
    "gripper": bus.read("Present_Position", "gripper", normalize=False),
}

cible_approche_1 = {"wrist_flex": 1690, "gripper": GRIPPER_OUVERT}
cible_approche_2 = {"elbow_flex": 1560, "shoulder_lift": 2880}
cible_prise = {"gripper": GRIPPER_FERME_SUR_OBJET}
cible_deplacement_1 = {"elbow_flex": 1200, "wrist_flex": 1800}
cible_deplacement_2 = {"shoulder_pan": 2500, "wrist_flex": 1690}
cible_lacher = {"gripper": GRIPPER_OUVERT}
home1 = {
    "elbow_flex": 1542,
    "shoulder_lift": position_repos["shoulder_lift"],
    "shoulder_pan": position_repos["shoulder_pan"],
}
home2 = {
    "wrist_flex": position_repos["wrist_flex"],
    "gripper": position_repos["gripper"],
}


def mouvement_fluide(bus, cibles, duree, frequence_hz=40):
    """
    Trajectoire fluide basée sur une fréquence fixe (ex: 40 Hz).
    Calcule automatiquement le bon nombre de "frames" (étapes).
    """
    cibles_securisees = {}
    for nom_moteur, cible in cibles.items():
        mini, maxi = LIMITES_MOTEURS[nom_moteur]

        if cible < mini:
            print(
                f"⚠️ DANGER : La cible {cible} pour {nom_moteur} est sous le minimum ({mini}). Blocage à {mini}."
            )
            cibles_securisees[nom_moteur] = mini
        elif cible > maxi:
            print(
                f"⚠️ DANGER : La cible {cible} pour {nom_moteur} dépasse le maximum ({maxi}). Blocage à {maxi}."
            )
            cibles_securisees[nom_moteur] = maxi
        else:
            cibles_securisees[nom_moteur] = cible

    depart = {}
    for nom_moteur in cibles.keys():
        depart[nom_moteur] = bus.read("Present_Position", nom_moteur, normalize=False)

    # Calcul mathématique : Si je veux 40 Hz pendant 2s, il me faut 80 étapes.
    etapes = int(duree * frequence_hz)
    delai = 1.0 / frequence_hz

    # Si la durée est très courte, on fait au moins 1 étape
    if etapes == 0:
        etapes = 1

    for etape in range(1, etapes + 1):
        for nom_moteur in cibles_securisees.keys():
            valeur_courante = int(
                depart[nom_moteur]
                + (cibles_securisees[nom_moteur] - depart[nom_moteur])
                * (etape / etapes)
            )
            bus.write("Goal_Position", nom_moteur, valeur_courante, normalize=False)
        time.sleep(delai)


print("On se met au niveau de la cible")
mouvement_fluide(bus, cible_approche_1, duree=2.0)
mouvement_fluide(bus, cible_approche_2, duree=3.0)
time.sleep(0.5)

print("On prend la cible")
mouvement_fluide(bus, cible_prise, duree=0.5)
time.sleep(1.5)

print("On la déplace")
mouvement_fluide(bus, cible_deplacement_1, duree=1.5)
mouvement_fluide(bus, cible_deplacement_2, duree=2.0)
time.sleep(0.5)

print("On la lâche")
mouvement_fluide(bus, cible_lacher, duree=1.5)
time.sleep(0.5)

print("On revient à la position de repos")
mouvement_fluide(bus, home1, duree=4.0)
mouvement_fluide(bus, home2, duree=2.0)
time.sleep(3)

bus.disconnect()
print("✅ Séquence terminée en toute sécurité.")
