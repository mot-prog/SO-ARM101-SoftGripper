import time

from lerobot.robots import make_robot_from_config
from lerobot.robots.so_follower import SO100FollowerConfig

cfg = SO100FollowerConfig(port="/dev/ttyACM0")
robot = make_robot_from_config(cfg)

robot.connect()

obs = robot.get_observation()
print(obs)

# positions des moteurs en °
action = {
    "shoulder_pan.pos": 0,
    "shoulder_lift.pos": -104.21978021978022,
    "elbow_flex.pos": 95.16483516483517,
    "wrist_flex.pos": 70,
    "wrist_roll.pos": 0,
    "gripper.pos": 0,
}
robot.send_action(action)
time.sleep(2)
obs = robot.get_observation()
print(obs)

robot.disconnect()
