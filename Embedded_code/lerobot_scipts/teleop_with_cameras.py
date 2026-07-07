import time

import numpy as np
import rerun as rr  # Import Rerun directly to bypass LeRobot's deleted functions!
from lerobot.cameras import ColorMode, Cv2Rotation
from lerobot.cameras.realsense import RealSenseCameraConfig
from lerobot.robots.so_follower import SO101Follower, SO101FollowerConfig
from lerobot.teleoperators.so_leader import SO101Leader, SO101LeaderConfig

# 1. Configure the Follower and the RealSense Camera
robot_config = SO101FollowerConfig(
    port="/dev/ttyACM0",
    id="my_awesome_follower_arm",
    cameras={
        "wrist": RealSenseCameraConfig(
            serial_number_or_name="130322273579",
            fps=30,
            width=640,
            height=480,
            color_mode=ColorMode.RGB,
            use_depth=True,
            rotation=Cv2Rotation.NO_ROTATION,
        ),
    },
)

# 2. Configure the Leader
teleop_config = SO101LeaderConfig(
    port="/dev/ttyACM1",
    id="my_awesome_leader_arm",
)

robot = SO101Follower(robot_config)
teleop_device = SO101Leader(teleop_config)

print("Connecting to robots and camera...")
robot.connect()
teleop_device.connect()
print("Connected!")

# 3. Initialize Rerun manually
rr.init("teleoperation_session", spawn=True)

TARGET_HZ = 30
TIME_PER_FRAME = 1.0 / TARGET_HZ

print("Teleoperation started! Press Ctrl+C to stop.")

try:
    while True:
        start_time = time.perf_counter()

        # Get data and move the robot
        observation = robot.get_observation()
        action = teleop_device.get_action()
        robot.send_action(action)

        # --- BULLETPROOF RERUN LOGGING ---
        # Look for the image using the various key names LeRobot might output
        img = None
        if "images" in observation and "wrist" in observation["images"]:
            img = observation["images"]["wrist"]
        elif "wrist" in observation:
            img = observation["wrist"]
        elif "observation.images.wrist" in observation:
            img = observation["observation.images.wrist"]

        # Format and send the image to Rerun
        if img is not None:
            if hasattr(img, "cpu"):
                img = img.cpu().numpy()

            if img.dtype == np.float32 or img.dtype == np.float64:
                img = (img * 255).astype(np.uint8)

            if len(img.shape) == 3 and img.shape[0] == 3:
                img = img.transpose(1, 2, 0)

            rr.log("camera/wrist_rgb", rr.Image(img))
        # ---------------------------------

        # Sleep to maintain exactly 30 Hz
        elapsed_time = time.perf_counter() - start_time
        sleep_time = TIME_PER_FRAME - elapsed_time
        if sleep_time > 0:
            time.sleep(sleep_time)

except KeyboardInterrupt:
    print("\nStopping teleoperation safely...")
finally:
    robot.disconnect()
    teleop_device.disconnect()
    print("Disconnected.")
