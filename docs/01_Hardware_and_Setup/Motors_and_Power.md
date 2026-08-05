# Feetech STS3215 Motors, Power, and Calibration

This document outlines the low-level electrical and software behaviors of the Feetech STS3215 servos used in the SO-101.

## 1. Power Requirements

- **Voltage Rating:** The servos require a **7.4V** power supply. Attempting to run the motors on a standard 5V USB/bench supply will cause frequent "Overload" errors, and the arm will collapse.
- **Gripper Amperage Spikes:** Motor 6 (the Gripper) is especially prone to overload errors because holding an object requires constant applied pressure (stall torque), which draws peak current.

## 2. The 12-Bit Underflow Bug (Violent Jerking)

- **The Hardware:** The Feetech magnetic encoders output positions on a 12-bit scale (**0 to 4095**).
- **The Bug:** If a motor's "rest" position is calibrated too close to absolute `0`, and the physical weight of the arm pulls it slightly backwards, the integer underflows to `4091`. The robot controller instantly interprets this as a command to rotate 359 degrees, causing a **violently fast, dangerous jerk** that can shatter the 3D-printed PLA.
- **The Fix:** Always calibrate the standard resting positions near the middle of the encoder's range (e.g., around `2047`). Set a hard software lower limit (e.g., `150`) to provide a safety buffer.

## 3. Finding Safe Joint Limits

Do not guess joint limits. Use the native LeRobot utility to physically move the arm and map the safe bounding box. This prevents the AI from exploring dangerous coordinates during Reinforcement Learning (HIL-SERL):

```bash
lerobot-find-joint-limits \
  --robot.type=so101_follower \
  --robot.port=/dev/ttyACM0 \
  --teleop.type=so101_leader \
  --teleop.port=/dev/ttyACM1
```

## 4. Kinematic Smoothing & Thermal Safety

- **Thermal Release:** If the motors are commanded to hold highly stiff, raw target positions under heavy load for too long, they will overheat and trigger an automatic safety release (dropping the object).
- **Linear Interpolation (LERP):** Never send raw, instantaneous jump commands to the bus. High-level commands must be smoothed using Linear Interpolation at a fixed frequency (e.g., 40 Hz) to emulate fluid, industrial-grade trajectories. LeRobot's engine handles this natively, which is why bypassing the API with raw `bus.write` commands is highly discouraged.
