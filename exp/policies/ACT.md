# Experimental Results: ACT Policy

## 1. Task: Red Cylinder Pick-and-Place (RGB Only)

_[Video](https://cloud.polytech-lille.fr/index.php/s/GRA3nSNGjoKigA9)_, _[dataset](https://huggingface.co/datasets/mot-prog/so101_pick_up_cylinder_20260707_181214)_, _[model](https://huggingface.co/mot-prog/so101_pick_up_cylinder_act)_

**Context:** Evaluating the ACT policy on picking up a red cylinder and placing it into a box using a single RGB camera.

**Observations based on object positioning:**

- **Upright Cylinder, Box on the Side (Most frequent scenario):**
  Yields the highest success rate. Over 60-second rollout sessions, the policy successfully grasps the cylinder ~50% of the time, and successfully places it in the box in ~30% of those cases.
- **Perpendicular Cylinder, Box on the Side:**
  The grasping success rate drops significantly. However, once the cylinder is successfully grasped, the placement success rate remains consistent with the upright scenario.
- **Random Cylinder Position, Centered Box:**
  When the cylinder is placed too far out of the primary workspace, it falls out of the camera's field of view, causing the policy to enter a "bugged loop" (continuous grasping in mid-air). Even when grasped successfully, the placement success rate drops drastically (placing it at the initial box coordinates 4 out of 5 times). This indicates spatial overfitting due to a lack of variance in the target box's position during dataset recording.

**Gripper Behavior & Hardware Issues:**

- **Grasping Dynamics:** The approach trajectory is generally smooth. However, the robot occasionally pauses above the object before executing a sudden, forceful grasp (likely mirroring abrupt movements during human teleoperation). Release mechanics are mostly accurate, though the gripper occasionally fails to open fully.
- **Field of View Limitations:** The model often attempts to grasp in empty space if the object is off-center. Integrating a second camera (e.g., a top-down view) would mitigate this by covering blind spots missed by the wrist camera.
- **Latency Warnings:** The rollout consistently throws a performance warning: `Record loop is running slower (10.6 Hz) than the target FPS (30.0 Hz)`. This latency—likely caused by camera lag or policy inference overhead—introduces temporal aliasing, which can severely destabilize robot control.

---

## 2. Merged Dataset: Cylinder and Cube

**Context:** Evaluating the policy on a combined dataset (Cylinder + Cube) recorded in a different office environment.

**Observations:**

- **Result:** Completely unexploitable. The policy fails to grasp either the cube or the cylinder.
- **Analysis:** The change in background and lighting likely disrupted the vision encoder. More importantly, the lightweight ACT policy struggles with multi-tasking and continual learning on a single dataset without suffering from catastrophic forgetting.
- **Proposed Solution:** While merging datasets is standard practice, ACT may lack the capacity for it in this setup. A better approach would involve using a reward model (like SARM) to differentiate tasks via language conditioning, and then training a Vision-Language-Action (VLA) foundation model like SmolVLA or PI0.

---

## 3. Dual-Camera Setup: Cube Pick-and-Place

_[video](https://cloud.polytech-lille.fr/index.php/s/98f7NTY3RMXopTd)_, _[dataset](https://huggingface.co/datasets/mot-prog/so101_pick_up_cube_wrist_pan_20260721_154931)_, _[model](https://huggingface.co/mot-prog/so101_pick_up_wrist_pan_act)_

**Context:** Task consists of picking up a cube from a random position and placing it into a target box, using a dual-camera setup.
**Variable:** Position of the target box.

| Box Position        | Trials | Successes | Success Rate | Observations                                                                                                                                      |
| :------------------ | :----- | :-------- | :----------- | :------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Right**           | 10     | 6         | 60%          | Performance degrades when the cube is placed at extreme distances (too close or too far).                                                         |
| **Top Right**       | 10     | 4         | 40%          | Prone to failure when the cube is placed too close to the robot base or immediately adjacent to the target box.                                   |
| **Top Left**        | 10     | 5         | 50%          | Exhibits the same spatial limitations as the Top Right configuration.                                                                             |
| **Left**            | 10     | 1         | 10%          | High grasping success, but spatial mapping is skewed (often attempts to place the cube in the top-left instead of the true left).                 |
| **Middle (Center)** | 10     | 7         | 70%          | Highest success rate. The restricted space reduces possible spatial configurations, leading to smoother and more accurate placement trajectories. |

**Key Takeaways:**

- Spatial mapping errors significantly impact placement accuracy, especially when the target box is located on the far left of the workspace.
- Depth perception and reachability issues consistently occur at the physical boundaries of the workspace (extreme proximity or maximum extension).

---

## 4. Extended Rollout: Endoscope & Mannequin Task

_[videos](https://cloud.polytech-lille.fr/index.php/s/KXbwycL3HqiPZyw)_, _[dataset](https://huggingface.co/datasets/mot-prog/so101_wrist_endoscope_mannequin)_, _[model](https://huggingface.co/mot-prog/so101_wrist_endoscope_mannequin_act_extended)_, [3d_camera_support](../../cad/Camera/endoscope/)

![pict](../../media/pictures/mannequin2.jpg)

**Objective:** Evaluate the impact of dataset scaling and spatial variance on the ACT policy's robustness, specifically targeting a complex, high-precision medical simulation task: maneuvering an endoscope around a human mannequin.

**Methodology:**
Initial rollouts on this task lacked reliability and generalize well (70 episodes). To address this, the training dataset was expanded by recording 180 additional human demonstrations. Crucially, the spatial configuration (e.g., the exact position of the mannequin on the table) was varied systematically across these new episodes to prevent the model from memorizing a single, rigid trajectory.

**Results & Observations:**

- **Enhanced Spatial Tolerance:** Training the ACT policy on this augmented dataset yielded massive improvements. The robot is no longer strictly bound to a pixel-perfect setup; it successfully adapts to the mannequin's shifting positions within the workspace.
  Sometimes it was even able to adapt its trajectory after initialization of the movement : [video](https://cloud.polytech-lille.fr/index.php/s/cNJCmESSLZPNRKN)
- **Kinematic Limitations & Collisions:** Despite improved robustness, physical constraints remain. In certain edge-case positions (even those present in the training data), the policy's margin of error causes the [wrist camera or arm to physically bump into the mannequin](https://cloud.polytech-lille.fr/index.php/s/eLFckaek6jGk496). Once misaligned by a collision, the model lacks the closed-loop visual feedback required to self-correct its trajectory.
- **Stable Rest State:** A highly promising observation is the policy's behavior upon task completion. Once the movement is executed and the robot is correctly placed, the model outputs near-zero velocity commands, bringing the arm to a complete, stable stop rather than drifting or jittering.

**Conclusion:**
This experiment confirms that dataset scaling directly resolves trajectory overfitting. Providing 200–300 additional high-quality, varied demonstrations gives the lightweight ACT policy enough data to interpolate and generalize effectively within its designated workspace.

[success](https://cloud.polytech-lille.fr/index.php/s/XMsipntmE9eLSdW)
[fails](https://cloud.polytech-lille.fr/index.php/s/fEQLSLgZic84HsP)
