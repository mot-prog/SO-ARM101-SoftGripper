# Teleoperation & Control Methodologies

## Phase 1: Smartphone ARCore Teleoperation

_Documentation:_ [Phone Teleop Guide](https://huggingface.co/docs/lerobot/phone_teleop)

**Experimental Observations:**

- **Axis Inversion:** The smartphone's default XYZ gyroscope matrix rarely aligns with the physical workspace of the SO-101. Manually invert the specific axes in `phone_processor.py` (e.g., `action["target_x"] = -pos[1]`) based on initial testing.
- **Floating Reference:** Phone teleoperation relies on relative displacement. Activating the script while the phone is tilted ruins the coordinate math, causing the arm to dive into the table.
- **Sensor Noise:** Hand tremors introduce severe jitter. To prevent motor damage, the `end_effector_step_sizes` must be drastically reduced (e.g., to `0.1`) to act as a low-pass filter.
- **Verdict:** Highly visual and useful for debugging inverse kinematics, but lacks the precision required to record a viable Imitation Learning dataset.

## Phase 2: Hardware Leader-to-Follower Teleoperation

Using a dedicated SO-101 Leader arm physically mapped to the Follower.

**Experimental Observations:**

- **Precision:** Delivers industrial-grade smoothness. The 1:1 joint mapping bypasses inverse kinematic calculation delays.
- **Payload Stress Test:** The Follower arm successfully lifted a heavy metallic stapler (~1.5kg) at maximum extension without snapping the PLA.
- **Desync Recovery Mechanism:** Under extreme payload torque, the base motors (Motor 1 or 2) may occasionally freeze to protect the internal circuitry. Upon releasing the load, the LeRobot software successfully forces a closed-loop resynchronization, snapping the Follower back to the Leader's current coordinates.
