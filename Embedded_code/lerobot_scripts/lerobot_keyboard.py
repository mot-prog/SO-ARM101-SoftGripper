import time

import keyboard
from lerobot.robots import make_robot_from_config
from lerobot.robots.so_follower import SO100FollowerConfig

cfg = SO100FollowerConfig(port="/dev/ttyACM0")
robot = make_robot_from_config(cfg)

robot.connect()

obs = robot.get_observation()
print("Observation initiale :", obs)

# positions des moteurs en °
action = {
    "shoulder_pan.pos": -25,
    "shoulder_lift.pos": -105,
    "elbow_flex.pos": 95,
    "wrist_flex.pos": -70,
    "wrist_roll.pos": 0,
    "gripper.pos": 60,
}
robot.send_action(action)
time.sleep(1)  # Laisse le temps au robot de se mettre en position initiale

print("Contrôle clavier activé. Appuie sur 'q' pour quitter.")

connexion = True

while connexion:
    # Lecture continue de l'état des touches
    if keyboard.is_pressed("a"):
        connexion = False
        print("Déconnexion...")
        break  # Sort de la boucle immédiatement

    # SHOULDER_PAN
    elif keyboard.is_pressed("q"):
        action["shoulder_pan.pos"] -= 2
        print(f"Pan: {action['shoulder_pan.pos']}°")

    elif keyboard.is_pressed("w"):
        action["shoulder_pan.pos"] += 2
        print(f"Pan: {action['shoulder_pan.pos']}°")

    # SHOULDER_LIFT
    elif keyboard.is_pressed("s"):
        action["shoulder_lift.pos"] -= 2
        print(f"Pan: {action['shoulder_lift.pos']}°")

    elif keyboard.is_pressed("x"):
        action["shoulder_lift.pos"] += 2
        print(f"Pan: {action['shoulder_lift.pos']}°")

    # ELBOW_FLEX
    elif keyboard.is_pressed("d"):
        action["elbow_flex.pos"] -= 2
        print(f"Pan: {action['elbow_flex.pos']}°")

    elif keyboard.is_pressed("c"):
        action["elbow_flex.pos"] += 2
        print(f"Pan: {action['elbow_flex.pos']}°")

    # WRIST_FLEX
    elif keyboard.is_pressed("f"):
        action["wrist_flex.pos"] -= 2
        print(f"Pan: {action['wrist_flex.pos']}°")

    elif keyboard.is_pressed("v"):
        action["wrist_flex.pos"] += 2
        print(f"Pan: {action['wrist_flex.pos']}°")

    # WRIST_ROLL
    elif keyboard.is_pressed("g"):
        action["wrist_roll.pos"] -= 4
        print(f"Pan: {action['wrist_roll.pos']}°")

    elif keyboard.is_pressed("b"):
        action["wrist_roll.pos"] += 4
        print(f"Pan: {action['wrist_roll.pos']}°")

    # GRIPPER
    elif keyboard.is_pressed("h"):
        action["gripper.pos"] -= 2
        print(f"Pan: {action['gripper.pos']}°")

    elif keyboard.is_pressed("n"):
        action["gripper.pos"] += 2
        print(f"Pan: {action['gripper.pos']}°")

    # Envoi de l'action mise à jour au robot
    robot.send_action(action)

    # Un sleep très court pour une fluidité de mouvement
    # sans saturer la communication USB
    time.sleep(0.05)

robot.disconnect()
