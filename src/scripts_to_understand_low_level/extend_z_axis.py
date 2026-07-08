import time

from lerobot.motors.feetech import FeetechMotorsBus

from robot_config import MOTEURS_FOLLOWER, PORT_USB

bus = FeetechMotorsBus(port=PORT_USB, motors=MOTEURS_FOLLOWER)
bus.connect()

positions_actuelles = {
    "shoulder_lift": bus.read("Present_Position", "shoulder_lift", normalize=False),
    "elbow_flex": bus.read("Present_Position", "elbow_flex", normalize=False),
    "wrist_flex": bus.read("Present_Position", "wrist_flex", normalize=False),
}

shoulder_init = bus.read("Present_Position", "shoulder_pan", normalize=False)

cibles = {"shoulder_lift": 3000, "elbow_flex": 370, "wrist_flex": 3070}


def mouvement_fluide(bus, depart, arrivee, etapes=40, duree=1.5):
    """
    Découpe le mouvement en un nombre défini d'étapes pour une transition douce. Afin de minimiser le poids sur les moteurs.
    """
    delai = duree / etapes
    for etape in range(etapes + 1):
        for nom_moteur in depart.keys():
            # Formule d'interpolation linéaire (LERP)
            valeur_courante = int(
                depart[nom_moteur]
                + (arrivee[nom_moteur] - depart[nom_moteur]) * (etape / etapes)
            )
            bus.write("Goal_Position", nom_moteur, valeur_courante, normalize=False)
        time.sleep(delai)


print("🦾 Extension fluide et synchronisée...")
mouvement_fluide(bus, positions_actuelles, cibles, etapes=50, duree=1.0)

# On ne reste pas tendu pour éviter de déclencher l'Overload thermique
time.sleep(0.5)
bus.write(
    "Goal_Position",
    "shoulder_pan",
    shoulder_init,
    normalize=False,
)
time.sleep(0.5)
print("↩️ Retour souple à la position de repos...")
mouvement_fluide(bus, cibles, positions_actuelles, etapes=50, duree=2.0)
bus.write(
    "Goal_Position",
    "shoulder_pan",
    shoulder_init,
    normalize=False,
)

time.sleep(0.5)
bus.disconnect()
print("✅ Séquence terminée en toute sécurité.")
