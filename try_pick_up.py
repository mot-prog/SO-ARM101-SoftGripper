import time

from lerobot.motors.feetech import FeetechMotorsBus

from robot_config import MOTEURS_FOLLOWER, PORT_USB

bus = FeetechMotorsBus(port=PORT_USB, motors=MOTEURS_FOLLOWER)
bus.connect()


GRIPPER_OUVERT = 3000
GRIPPER_FERME_SUR_OBJET = 2200

position_repos = {
    "shoulder_pan": bus.read("Present_Position", "shoulder_pan", normalize=False),
    "shoulder_lift": bus.read("Present_Position", "shoulder_pan", normalize=False),
    "elbow_flex": bus.read("Present_Position", "elbow_flex", normalize=False),
    "wrist_flex": bus.read("Present_Position", "wrist_flex", normalize=False),
    "gripper": bus.read("Present_Position", "gripper", normalize=False),
}

cible_approche_1 = {"shoulder_pan": 2450, "gripper": GRIPPER_OUVERT}
cible_approche_2 = {"elbow_flex": 100, "wrist_flex": 3500}
cible_prise = {"gripper": GRIPPER_FERME_SUR_OBJET}
cible_deplacement_1 = {"elbow_flex": 130, "wrist_flex": 3800}
cible_deplacement_2 = {"shoulder_pan": 2900}
cible_lacher = {"gripper": GRIPPER_OUVERT}


def mouvement_fluide(bus, cibles, duree, frequence_hz=40):
    """
    Trajectoire fluide basée sur une fréquence fixe (ex: 40 Hz).
    Calcule automatiquement le bon nombre de "frames" (étapes).
    """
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
        for nom_moteur in cibles.keys():
            valeur_courante = int(
                depart[nom_moteur]
                + (cibles[nom_moteur] - depart[nom_moteur]) * (etape / etapes)
            )
            bus.write("Goal_Position", nom_moteur, valeur_courante, normalize=False)
        time.sleep(delai)


print("On se met au niveau de la cible")
mouvement_fluide(bus, cible_approche_1, duree=1.0)
mouvement_fluide(bus, cible_approche_2, duree=3.0)
time.sleep(0.5)

print("On prend la cible")
mouvement_fluide(bus, cible_prise, duree=0.5)
time.sleep(0.5)

print("On la déplace")
mouvement_fluide(bus, cible_deplacement_1, duree=1.5)
mouvement_fluide(bus, cible_deplacement_2, duree=2.0)
time.sleep(0.5)

print("On la lâche")
mouvement_fluide(bus, cible_lacher, duree=1.5)
time.sleep(0.5)

print("On revient à la position de repos")
mouvement_fluide(bus, position_repos, duree=3.0)
time.sleep(3)

bus.disconnect()
print("✅ Séquence terminée en toute sécurité.")
