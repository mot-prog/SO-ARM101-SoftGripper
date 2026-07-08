import sys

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

if len(sys.argv) != 2:
    print("Usage: python fix_motor.py <motor_id_number>")
    sys.exit(1)

target_id = int(sys.argv[1])

if target_id not in id_to_name:
    print("Error: Target ID must be between 1 and 6.")
    sys.exit(1)

nom_moteur = id_to_name[target_id]

bus = FeetechMotorsBus(port=PORT_USB, motors=MOTEURS_FOLLOWER)

print(
    f"Scanning for the connected motor to configure it as '{nom_moteur}' (Expected ID: {target_id})..."
)

try:
    bus.setup_motor(nom_moteur)
    print(
        f"Success! The connected motor is now configured as ID {target_id} ({nom_moteur})."
    )
except Exception as e:
    print(f"Configuration failed: {e}")

bus.disconnect(disable_torque=False)
