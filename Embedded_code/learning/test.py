import time

from lerobot.common.policies.factory import make_policy
from lerobot.common.robot_devices.robots.make_robot import make_robot

# 1. INITIALIZE THE HARDWARE
# This connects to your SO-100 and reads your calibration from robot_config.py
robot = make_robot("so100")
robot.connect()

# 2. LOAD THE AI (THE "FUEL")
# This downloads the weights from Hugging Face into your computer's memory
policy = make_policy("lerobot/smolvla_so100_pickplace")

print("Starting the robot! Press Ctrl+C to stop.")

try:
    # 3. THE CONTROL LOOP
    while True:
        # Step A: SEE (Get current motor positions and camera frames)
        observation = robot.capture_observation()

        # Step B: THINK (The AI calculates the next motor angles based on the observation)
        action = policy.select_action(observation)

        # Step C: ACT (Send the target angles to the SO-100 motors safely)
        robot.send_action(action)

        # Wait a tiny fraction of a second to maintain a stable frequency (e.g., 30 Hz)
        time.sleep(1 / 30)

except KeyboardInterrupt:
    print("Stopping robot...")
    robot.disconnect()
