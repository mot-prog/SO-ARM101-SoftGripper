import sys
import time

from lerobot.motors.feetech import FeetechMotorsBus
from robot_config import LIMITES_MOTEURS, MOTEURS_FOLLOWER, PORT_USB

# Dictionnaire de correspondance ID -> Nom du moteur
id_to_name = {
    1: "shoulder_pan",
    2: "shoulder_lift",
    3: "elbow_flex",
    4: "wrist_flex",
    5: "wrist_roll",
    6: "gripper",
}

# Vérification des arguments
if len(sys.argv) != 3:
    print("Usage: python move.py <id_moteur> <valeur_cible>")
    sys.exit(1)

try:
    moteur_id = int(sys.argv[1])
    valeur_cible = int(sys.argv[2])
except ValueError:
    print("❌ Erreur : L'ID et la valeur cible doivent être des nombres entiers.")
    sys.exit(1)

if moteur_id not in id_to_name:
    print("❌ Erreur : L'ID du moteur doit être compris entre 1 et 6.")
    sys.exit(1)

nom_moteur = id_to_name[moteur_id]

mini, maxi = LIMITES_MOTEURS[nom_moteur]
if valeur_cible < mini or valeur_cible > maxi:
    print(
        f"❌ OPÉRATION ANNULÉE : Le moteur {nom_moteur} est limité entre {mini} et {maxi}."
    )

    sys.exit(1)


# Initialisation du bus uniquement pour le moteur ciblé
bus = FeetechMotorsBus(port=PORT_USB, motors={nom_moteur: MOTEURS_FOLLOWER[nom_moteur]})
bus.connect()

position_actuelle = bus.read("Present_Position", nom_moteur, normalize=False)
print(f"📍 Position actuelle de {nom_moteur} (ID {moteur_id}) : {position_actuelle}")


def mouvement_fluide_solo(bus, nom_moteur, depart, arrivee, duree=1.0, frequence_hz=40):
    """Génère une trajectoire fluide pour un seul moteur avec un FPS fixe."""
    etapes = int(duree * frequence_hz)
    delai = 1.0 / frequence_hz

    if etapes == 0:
        etapes = 1

    for etape in range(1, etapes + 1):
        valeur_courante = int(depart + (arrivee - depart) * (etape / etapes))
        bus.write("Goal_Position", nom_moteur, valeur_courante, normalize=False)
        time.sleep(delai)


print(f"🚀 Déplacement fluide vers {valeur_cible} en ~2.0s...")
mouvement_fluide_solo(bus, nom_moteur, position_actuelle, valeur_cible)

bus.disconnect(disable_torque=False)
print("✅ Mouvement terminé. Le moteur reste sous tension (rigide).")
