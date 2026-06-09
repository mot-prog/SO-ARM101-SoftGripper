import time

from lerobot.motors.feetech import FeetechMotorsBus

from robot_config import MOTEURS_FOLLOWER, PORT_USB

bus = FeetechMotorsBus(port=PORT_USB, motors=MOTEURS_FOLLOWER)
bus.connect()


GRIPPER_OUVERT = 3000
GRIPPER_FERME_SUR_OBJET = 2200

position_repos = {
    "shoulder_pan": bus.read("Present_Position", "shoulder_pan", normalize=False),
    "elbow_flex": bus.read("Present_Position", "elbow_flex", normalize=False),
    "wrist_flex": bus.read("Present_Position", "wrist_flex", normalize=False),
    "gripper": bus.read("Present_Position", "gripper", normalize=False),
}

cible_approche_1 = {"shoulder_pan": 2450, "gripper": GRIPPER_OUVERT}
cible_approche_2 = {"elbow_flex": 30, "wrist_flex": 3500}
cible_prise = {"gripper": GRIPPER_FERME_SUR_OBJET}
cible_deplacement_1 = {"elbow_flex": 200, "wrist_flex": 3800}
cible_deplacement_2 = {"shoulder_pan": 2900}
cible_lacher = {"gripper": GRIPPER_OUVERT}


def mouvement_fluide(bus, cibles, etapes=50, duree=1.5):
    """
    Lit la position RÉELLE instantanée, puis calcule la trajectoire.
    Élimine les à-coups et les chutes de tension.
    """
    depart = {}
    # Lecture en temps réel juste avant le mouvement
    for nom_moteur in cibles.keys():
        depart[nom_moteur] = bus.read("Present_Position", nom_moteur, normalize=False)

    delai = duree / etapes
    # On commence à 1 pour ne pas renvoyer la position exacte actuelle (ce qui ferait du sur-place)
    for etape in range(1, etapes + 1):
        for nom_moteur in cibles.keys():
            valeur_courante = int(
                depart[nom_moteur]
                + (cibles[nom_moteur] - depart[nom_moteur]) * (etape / etapes)
            )
            bus.write("Goal_Position", nom_moteur, valeur_courante, normalize=False)
        time.sleep(delai)


print("On se met au niveau de la cible")
mouvement_fluide(bus, cible_approche_1, etapes=50, duree=1.0)
mouvement_fluide(bus, cible_approche_2, etapes=50, duree=3.0)
time.sleep(0.5)

print("On prend la cible")
mouvement_fluide(bus, cible_prise, etapes=20, duree=0.5)
time.sleep(0.5)

print("On la déplace")
mouvement_fluide(bus, cible_deplacement_1, etapes=50, duree=1.0)
mouvement_fluide(bus, cible_deplacement_2, etapes=50, duree=1.0)
time.sleep(0.5)

print("On la lâche")
mouvement_fluide(bus, cible_lacher, etapes=50, duree=0.5)
time.sleep(0.5)

print("On revient à la position de repos")
mouvement_fluide(bus, position_repos, etapes=50, duree=3.0)
time.sleep(0.5)

bus.disconnect()
print("✅ Séquence terminée en toute sécurité.")
