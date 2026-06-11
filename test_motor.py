import sys
import time

from lerobot.motors.feetech import FeetechMotorsBus

from robot_config import MOTEURS_FOLLOWER, PORT_USB

id_to_name = {
    1: "shoulder_pan",
    2: "shoulder_lift",
    3: "elbow_flex",
    4: "wrist_flex",
    5: "wrist_roll",
    6: "gripper",
}

# longueur
if len(sys.argv) != 2:
    print("Erreur: Précisez le numéro du moteur.")
    sys.exit(1)

moteur_id = int(sys.argv[1])

if moteur_id not in id_to_name:
    print("Erreur: L'ID doit être entre 1 et 6.")
    sys.exit(1)

nom_moteur = id_to_name[moteur_id]

bus = FeetechMotorsBus(port=PORT_USB, motors={nom_moteur: MOTEURS_FOLLOWER[nom_moteur]})

bus.connect()

time.sleep(1)

position_actuelle = bus.read("Present_Position", nom_moteur, normalize=False)
print(position_actuelle)

# -200 for motor 3
nouvelle_position = position_actuelle + 100

time.sleep(1)
# bus.write("Goal_Position", nom_moteur, nouvelle_position, normalize=False)
# time.sleep(3)

for i in range(5):
    bus.write("Goal_Position", nom_moteur, nouvelle_position, normalize=False)

    time.sleep(0.5)

    bus.write("Goal_Position", nom_moteur, position_actuelle, normalize=False)

    time.sleep(0.5)

bus.write("Goal_Position", nom_moteur, position_actuelle, normalize=False)

# bus.write("Goal_Position", nom_moteur, 2000, normalize=False)
time.sleep(0.5)

bus.disconnect()
