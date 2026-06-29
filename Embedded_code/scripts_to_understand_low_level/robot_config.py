from lerobot.motors.motors_bus import Motor, MotorNormMode

# enter in .venv :  source .venv/bin/activate
# lerobot-find-port

# lerobot-calibrate --robot.type=so100_follower --robot.port=/dev/ttyACM0
# -------------------------------------------
# NAME            |    MIN |    POS |    MAX
# shoulder_pan    |    726 |   2114 |   3460
# shoulder_lift   |    809 |    825 |   3212
# elbow_flex      |    931 |   3153 |   3188
# wrist_flex      |    852 |    873 |   3214
# gripper         |   1638 |   1674 |   3066

# GRIPPER CALIRBATIONS
# "gripper": {
#         "id": 6,
#         "drive_mode": 0,
#         "homing_offset": 913,
#         "range_min": 196,
#         "range_max": 3334
#     }

PORT_USB = "/dev/ttyACM0"

# Limites strictes issues de la calibration matérielle (None.json)
LIMITES_MOTEURS = {
    "shoulder_pan": (726, 3460),
    "shoulder_lift": (809, 3212),
    "elbow_flex": (931, 3188),
    "wrist_flex": (852, 3214),
    "wrist_roll": (0, 4095),
    "gripper": (1300, 2800),
}

MOTEURS_FOLLOWER = {
    "shoulder_pan": Motor(id=1, model="sts3215", norm_mode=MotorNormMode.DEGREES),
    "shoulder_lift": Motor(id=2, model="sts3215", norm_mode=MotorNormMode.DEGREES),
    "elbow_flex": Motor(id=3, model="sts3215", norm_mode=MotorNormMode.DEGREES),
    "wrist_flex": Motor(id=4, model="sts3215", norm_mode=MotorNormMode.DEGREES),
    "wrist_roll": Motor(id=5, model="sts3215", norm_mode=MotorNormMode.DEGREES),
    "gripper": Motor(id=6, model="sts3215", norm_mode=MotorNormMode.DEGREES),
}
