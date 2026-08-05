# Quantitative Comparative Study: Zero-Shot Policy Transfer on Soft Grippers

**Task:** Press and lift a 3D-printed blue cube.

### 1. Methodology

The objective of this experiment is to evaluate the performance of three different grippers (Rigid, Lattice TPU, and Air-band TPU) using an AI model trained exclusively on the rigid baseline. The target object, a 3D-printed blue cube, was placed at 5 distinct coordinates on the table (distributed left to right, near and far).

- **Protocol:** 5 attempts per position, yielding a total of 25 trials per gripper.

---

### 2. Experimental Results

#### A. Rigid Gripper (Baseline)

_[video](https://cloud.polytech-lille.fr/index.php/s/xgmqPjp7dxYxetB)_

_The control group. The AI model was natively trained using this hardware._

| Position    | Grasp Success | Avg Time (s)     | Slippage (Count) | Algorithmic Err | Mechanical/Gripper Err |
| ----------- | ------------- | ---------------- | ---------------- | --------------- | ---------------------- |
| Left        | 5/5           | 12               | 0                | 0               | 0                      |
| Center      | 5/5           | 24               | 0                | 0               | 0                      |
| Right       | 3/5           | 28               | 0                | 2               | 0                      |
| Upper Left  | 5/5           | 9                | 0                | 0               | 0                      |
| Upper Right | 4/5           | 11               | 0                | 1               | 0                      |
| **Total**   | **22 / 25**   | **84** _(Total)_ | **0**            | **3**           | **0**                  |

#### B. IceSL Lattice TPU Gripper

_[video](https://cloud.polytech-lille.fr/index.php/s/xyBfBY2dwz8EGNg) (do not shows results as good as the real test)_

_Qualitative Notes: Gripper errors were primarily caused by mechanical instability. The pliers tend to [shift perpendicularly to their intended operating axis when grasping a rigid object](https://cloud.polytech-lille.fr/index.php/s/sB7sLsrFA7BASPY). This shifting causes slippage and occasional drops. (Note: Every mechanical error resulted in a recorded slippage)._

| Position    | Grasp Success | Avg Time (s)      | Slippage (Count) | Algorithmic Err | Mechanical/Gripper Err |
| ----------- | ------------- | ----------------- | ---------------- | --------------- | ---------------------- |
| Left        | 4/5           | 10                | 2                | 0               | 1                      |
| Center      | 5/5           | 38                | 3                | 0               | 3                      |
| Right       | 4/5           | 19                | 2                | 0               | 2                      |
| Upper Left  | 5/5           | 22                | 0                | 0               | 0                      |
| Upper Right | 5/5           | 15                | 2                | 0               | 2                      |
| **Total**   | **23 / 25**   | **104** _(Total)_ | **9**            | **0**           | **8**                  |

#### C. Air-Band TPU Gripper

_[video](https://cloud.polytech-lille.fr/index.php/s/WemkfJpjm8BqbD9)_
_[slippage](https://cloud.polytech-lille.fr/index.php/s/7f3C6tZAWifsKn4)_

_Qualitative Notes: Errors were characterized by severe slippage leading to failed grasps, and "reverse deformation" ([the bands bending backward](https://cloud.polytech-lille.fr/index.php/s/4r48zibzggfidjt)). Even during successful lifts, the cube was often caught in an unintended orientation (see video documentation). Rq: slight breaks on the structure supposed to hold the tpu at the end of the clamps, during experimental tests (where here before)._

| Position    | Grasp Success | Avg Time (s)      | Slippage (Count) | Algorithmic Err | Mechanical/Gripper Err |
| ----------- | ------------- | ----------------- | ---------------- | --------------- | ---------------------- |
| Left        | 4/5           | 15                | 1                | 0               | 1                      |
| Center      | 5/5           | 58                | 1                | 1               | 4                      |
| Right       | 1/5           | 50                | 4                | 3               | 3                      |
| Upper Left  | 1/5           | 12                | 1                | 3               | 2                      |
| Upper Right | 4/5           | 10                | 1                | 0               | 4                      |
| **Total**   | **15 / 25**   | **145** _(Total)_ | **8**            | **7**           | **14**                 |

---

### 3. Comparative Summary

| Metric / Characteristic       | Rigid Gripper (Baseline) | Air-Band TPU Gripper                                                                                                                                                                | IceSL Lattice TPU Gripper                                                                                                                                                         |
| ----------------------------- | ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Grasp Success Rate (%)**    | 88%                      | 60%                                                                                                                                                                                 | 92%                                                                                                                                                                               |
| **Avg Time / Success (s)**    | 17                       | 29                                                                                                                                                                                  | 21                                                                                                                                                                                |
| **Slippage (Count)**          | 0                        | 8                                                                                                                                                                                   | 9                                                                                                                                                                                 |
| **Algorithmic Errors**        | 3                        | 7                                                                                                                                                                                   | 0                                                                                                                                                                                 |
| **Mechanical/Gripper Errors** | 0                        | 14                                                                                                                                                                                  | 8                                                                                                                                                                                 |
| **Analytical Notes**          | N/A                      | High failure rate is likely due to visual disparities. The AI policy could be confused by the structural differences (shape/holes) compared to the rigid gripper it was trained on. | Highly effective on this specific object. Performance could be further optimized by locking the perpendicular axis and shortening the overall length to match the rigid baseline. |

---

### 4. Conclusion

Based on the comparative data for picking up a rigid blue cube:

1. **Lattice TPU Viability:** The IceSL Lattice TPU gripper is the most adapted to the task, outperforming the baseline in success rate (92%) despite zero-shot policy transfer (no retraining). If the design is iterated upon to fix the perpendicular shifting and adjust the length, it could likely achieve a 100% success rate.
2. **AI Auto-Correction:** Although the Lattice gripper experienced higher slippage counts, the AI model demonstrated a remarkable ability to self-correct and re-grasp the cube successfully.
3. **Air-Band Limitations (Visual Gap):** The Air-band TPU gripper suffered a significantly lower success rate (60%). This is heavily attributed to the visual discrepancy between its shape and the original rigid gripper; the AI struggles to process the different geometry through its cameras.
4. **Air-Band Strengths:** Despite its visual and deformation issues, the Air-band gripper generated a very strong hold on the cube when successful, indicating it may be more appropriate for heavier objects in future tests.

### 5. Identified Variables & Sources of Error

To ensure the reproducibility of these results, the following disruptive elements should be monitored or controlled in future experiments:

- **Environmental Consistency:** Variations in lighting, shadows, and background visuals.
- **Hardware Stability:** Instability of the base due to bad Serves Joints / fixation.
- **Initial State Reset:** The AI model occasionally fails to return perfectly to its initial starting coordinates between steps, skewing the timing.
- **Human Error:** Slight inconsistencies in manual cube placement, stopwatch time measurement, and visual approximation of slippage.
