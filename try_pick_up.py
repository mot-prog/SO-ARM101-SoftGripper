from lerobot.motors.feetech import FeetechMotorsBus
from robot_config import PORT_USB, MOTEURS_FOLLOWER
import time

bus = FeetechMotorsBus(
    port=PORT_USB,
    motors={"shoulder_pan": MOTEURS_FOLLOWER["shoulder_pan"]}
)

bus.connect()

home = bus.write("Goal_Position", "shoulder_pan", 2000, normalize=False)

position_actuelle = bus.read("Present_Position", "shoulder_pan", normalize=False)
print(position_actuelle)

nouvelle_position = position_actuelle + 100

time.sleep(1)
   
bus.write("Goal_Position", "shoulder_pan", nouvelle_position, normalize=False)

time.sleep(0.5)

bus.write("Goal_Position", "shoulder_pan", position_actuelle, normalize=False)

time.sleep(0.5)

bus.write("Goal_Position", "shoulder_pan", 2000, normalize=False)

time.sleep(0.5)

bus.disconnect()