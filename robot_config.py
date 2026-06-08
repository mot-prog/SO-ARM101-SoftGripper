from lerobot.motors.motors_bus import Motor, MotorNormMode

#enter in .venv :  source .venv/bin/activate   

PORT_USB = "/dev/ttyACM0"

MOTEURS_FOLLOWER = {
    "shoulder_pan": Motor(id=1, model="sts3215", norm_mode=MotorNormMode.DEGREES),
    "shoulder_lift": Motor(id=2, model="sts3215", norm_mode=MotorNormMode.DEGREES),
    "elbow_flex": Motor(id=3, model="sts3215", norm_mode=MotorNormMode.DEGREES),
    "wrist_flex": Motor(id=4, model="sts3215", norm_mode=MotorNormMode.DEGREES),
    "wrist_roll": Motor(id=5, model="sts3215", norm_mode=MotorNormMode.DEGREES),
    "gripper": Motor(id=6, model="sts3215", norm_mode=MotorNormMode.DEGREES),
}