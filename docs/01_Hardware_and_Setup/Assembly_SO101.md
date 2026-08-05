# Assembly and Mechanical Setup (SO-101)

**Assembly Instructions**: [Hugging Face LeRobot SO-101](https://huggingface.co/docs/lerobot/so101)  
**CAD Models**: Available in the [SO-ARM100 repository](https://github.com/TheRobotStudio/SO-ARM100)

This document covers the physical assembly, 3D printing tolerances, and kinematic setup of the SO-101 Leader and Follower arms.

## 1. Architectural Upgrades: SO-101 vs. SO-100

Unlike the SO-100 (which uses identical motors for every joint), the **SO-101 uses a heterogeneous motor topology**. The motors are specifically sized for the mechanical load of each joint, providing superior power management and kinematic precision.

## 2. 3D Printing & Tolerances

- **Rigid Parts (PLA):** Parts printed in PLA (even on high-end machines like the Prusa Core One) tend to shrink slightly compared to injected plastics. You may need a vise (prioritize motor safety) or a cutter to shave down screw threads to fit the motors into the 3D-printed housings.
- **Print Strategy:** Print parts piece-by-piece on the build plate to optimize support structures. Pay close attention to the structural grain and the direction of intended force.
- **Soft Gripper Fabrication:** For experimental compliant grippers, use **IceSL** for anisotropic internal structures. Print the base in rigid PLA and the fingers in **TPU 95A** (no supports required for the TPU fingers).

## 3. Leader vs. Follower Motors

- **Identification:** \* _Leader Motors:_ Have a specific label and turn very easily by hand (designed for smooth human teleoperation).
  - _Follower Motors:_ Are highly geared, stiff, and almost impossible to turn manually.
- **⚠️ CRITICAL WARNING:** Do NOT mix Leader and Follower motors during assembly. Reversing them will require a complete teardown of the arm.

## 4. Wiring and Serial Bus Chaining

- **Pre-wiring:** Always pre-mount the cables onto the motors _before_ inserting them into the plastic structure. Clearances are tight, making it difficult to plug/unplug cables once the casing is closed.
- **Reverse ID Chaining:** The LeRobot configuration API expects the motor IDs to be daisy-chained from the end-effector down to the base (**6 down to 1**, not 1 to 6). Ensure your physical serial bus is connected in this reverse sequence.
