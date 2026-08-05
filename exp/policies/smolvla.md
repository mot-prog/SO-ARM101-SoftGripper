# SmolVLA

## 1. Task: Red Cylinder Pick-and-Place (Single RGB Camera)

_[video](https://cloud.polytech-lille.fr/index.php/s/cmesC2BcsfdgZME), [model](https://huggingface.co/mot-prog/so101_pick_up_cylinder_smolvla), [dataset](https://huggingface.co/datasets/mot-prog/so101_pick_up_cylinder_20260707_181214)_

**Context:** Evaluating SmolVLA (~500M parameter Vision-Language-Action model) after 8,000 steps (~4 hours of training) on a single RGB camera setup.

### Observations & Behavior Analysis

- **Key Strengths:**
  - **Fluid Kinematics:** Trajectories display noticeably smoother control curves compared to ACT.
  - **Dynamic Trajectory Adjustment:** Demonstrates real-time visual feedback integration; if the target box is shifted mid-rollout, the policy adjusts its end-effector trajectory dynamically.
  - **State Awareness:** Unlike ACT, SmolVLA recognizes empty-handed states. If it fails to secure the object, it actively re-attempts the grasp rather than proceeding to execute an empty placement motion.
  - **Object Generalization:** Retains similar functional trajectories when presented with unseen objects (e.g., a screwdriver).

- **Key Limitations:**
  - **Systematic Spatial Drift:** Consistently approaches the object slightly to the left of its true coordinates, resulting in repeated grasping failures.
  - **Blind Loop Progression:** Upon repeated grasping misses, the policy drifts progressively further left in continuous, unproductive grasp cycles.
  - **Inference Latency Bottleneck:** Heavy VLA architecture causes rollout control frequency to drop to **~3 Hz** (compared to the 30 Hz camera sampling rate), introducing control lag and temporal aliasing.

- **Summary:** While SmolVLA demonstrates superior trajectory fluidity and visual adaptability during placement, its overall grasping performance is severely bottlenecked by low rollout frame rates (~3 Hz) and spatial alignment bias.

> the 16000 steps model did not show more interesting results

---

## 2. Task: Cube Pick-and-Place (Dual-Camera Setup)

**Context:** Benchmarking SmolVLA on a multi-camera setup (Wrist + shoulder pan) across 5 workspace target box positions (10 trials per position).

| Box Position        | Trials | Successes | Success Rate | Observations                                                                                                                                            |
| :------------------ | :----- | :-------- | :----------- | :------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Right**           | 10     | 5         | 50%          | Good overall performance. Struggles with end-effector rotation when the cube face is misaligned with the camera orientation. Occasional box collisions. |
| **Top Right**       | 10     | 3         | 30%          | Exhibits rotation alignment issues. Grasps often initiate too far from the object. Placement height is occasionally too low, pushing the box.           |
| **Top Left**        | 10     | 4         | 40%          | Improved grasping rate. Placement accuracy decreases with distance, showing a tendency to bias placement towards the left workspace boundary.           |
| **Left**            | 10     | 2         | 20%          | Handles wrist rotation better than in other positions. Imprecise approach phase; low end-effector clearance pushes the target box sideways.             |
| **Middle (Center)** | 10     | 2         | 20%          | Frequently targets the box instead of the cube. Attempts distant grasps prior to approaching the object. 100% placement success once grasped.           |

---

## 3. Comparative Synthesis (SmolVLA vs. ACT)

1. **Wrist Orientation & Clearance:** SmolVLA struggles with full 3D end-effector wrist rotation when objects are arbitrarily oriented. Approach elevation is frequently too low, causing the gripper to bump target containers.
2. **Dynamic Reaction:** SmolVLA significantly outperforms ACT in dynamic adaptation (responding in real-time to moving targets) and closed-loop state verification.
3. **Inference Lag:** The primary bottleneck remains compute efficiency. Without TensorRT acceleration or higher-tier GPUs, the ~3 Hz rollout frequency degrades fine manipulation capabilities.
