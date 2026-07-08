from lerobot.motors.feetech import FeetechMotorsBus

from robot_config import MOTEURS_FOLLOWER, PORT_USB

bus = FeetechMotorsBus(port=PORT_USB, motors=MOTEURS_FOLLOWER)
bus.connect()

position_repos = {
    "shoulder_pan": bus.read("Present_Position", "shoulder_pan", normalize=False),
    "shoulder_lift": bus.read("Present_Position", "shoulder_lift", normalize=False),
    "elbow_flex": bus.read("Present_Position", "elbow_flex", normalize=False),
    "wrist_flex": bus.read("Present_Position", "wrist_flex", normalize=False),
    "wrist_roll": bus.read("Present_Position", "wrist_roll", normalize=False),
    "gripper": bus.read("Present_Position", "gripper", normalize=False),
}

for part in position_repos:
    print(f"Position {part} : {position_repos[part]}")

bus.disconnect()
