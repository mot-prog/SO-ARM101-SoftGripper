# Motors, Power, and Calibration

> [!warning]
> This is usefull only if you want to have your own power supply and write your own code.

## Power Requirements (Voltage)

> 11_06.md

- **7.4V vs 5V:** The servos require a 7.4V power supply. Running the motors on a standard 5V supply will cause frequent "Overload" voltage errors.
- **Motor 6 (Gripper):** The gripper motor is especially prone to overload errors due to the constant pressure required to hold objects. Ensure the power supply can handle the amperage spike.

## Calibration and Limits

> 10_06.md, 11_06.md

- **The 4096 Loop Bug:** The motors operate on a 12-bit value (0 to 4095). If a motor is calibrated too close to its physical limit (e.g., `0`) and the weight of the arm pulls it below `0`, the value loops back to `4095`. This causes the robot to violently jerk to the opposite extreme.
- **Solution:** Always calibrate the "rest" position of the motors near the middle of their range (around `2047`) to avoid extreme value looping.

## Movement Safety

> 09_06.md, 11_06.md

- **Fluidity:** Movements must be fluid. Asking the motors to hold stiff positions for too long under load causes them to overheat and trigger a safety release (dropping the object).
- **LeRobot Native Functions:** Use native `lerobot` control functions instead of raw python commands. The framework's engine automatically smooths trajectories and strictly respects the safety bounds defined in `robot_config.py`.
