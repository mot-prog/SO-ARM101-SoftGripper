# Teleoperation & Control

## Phase 1: Phone Teleoperation (ARCore)

https://huggingface.co/docs/lerobot/phone_teleop

> 24_06.md, 25_06.md, AI Assistant Workflow Strategy Discussion

- **Axis Mapping:** The smartphone's XYZ gyroscope matrix rarely matches the robot's physical XYZ space. You must manually invert signs in `phone_processor.py` (e.g., `action["target_x"] = -pos[1]`).
- **Floating Reference:** Phone teleoperation is highly sensitive to the initial "zero" point. Hitting start in a tilted position ruins the coordinate math.
- **Smoothing:** The phone sensors are too noisy. We had to drastically reduce `end_effector_step_sizes` (to `0.1`) to filter out hand tremors.
- **Conclusion:** Fun for debugging, but not accurate or fluid enough to record professional datasets.

## Phase 2: Leader-to-Follower Teleoperation

> 06_07.md

- **Performance:** Once the physical Leader arm was assembled and calibrated, teleoperation became incredibly smooth and precise.
- **Payload Capacity:** The Follower arm successfully lifted a heavy metallic stapler (~1.5kg) at full extension.
- **Desync Recovery:** Under extreme weight, Motor 2 occasionally freezes or desynchronizes. However, once the load is released, the software successfully forces the motor to resynchronize with the Leader arm automatically.
