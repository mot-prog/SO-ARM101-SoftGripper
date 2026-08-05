# SO-101 Soft Gripper & LeRobot Research

![SO-101 Assembly](media/pictures/Rapport_de_recherche/Robot_assembly_whole.png)
_(Note: Teleoperation and policy rollout videos can be found in the [media/videos](media/videos) directory)_

## Overview

This repository contains the hardware designs, software integration, and machine learning experiments for a robotics research project utilizing the **SO-101 open-source robotic arm**.

The primary objective of this project is to bridge physical hardware fabrication and AI. It evaluates and compares the manipulation capabilities of standard **rigid end-effectors** versus custom-designed **TPU soft grippers**, utilizing Imitation Learning and Vision-Language-Action (VLA) models trained via Hugging Face's **LeRobot** framework.

## Tech Stack & Hardware

- **Robotics Hardware:** SO-101 Arm (Leader/Follower teleoperation setup).
- **Sensors:** Intel RealSense D405 (Depth and RGB vision) and a Geek szitman supercamera (endoscope).
- **Machine Learning:** Python, PyTorch, Hugging Face, LeRobot (ACT, SmolVLA, Pi0).
- **Fabrication & CAD:** IceSL (for anisotropic/lattice TPU slicing), Prusa 3D Printing, SolidWorks/Blender.

## Getting Started

To navigate the research and reproduce the setup, please refer to the core documentation:

1. **[Project status and tips](docs/Project_Status_and_Tips.md)**
2. **[Hardware Assembly](docs/01_Hardware_and_Setup/Assembly_SO101.md)**
3. **[Software & Virtual Environment Setup](docs/02_Software_and_Tools/Installation_Manjaro.md)**
4. **[Machine Learning & Training Pipeline](docs/03_Machine_Learning/00_Datasets_Training_and_Rollout.md)**

## Repository Structure

- **`cad/`** contain standard SO-101 STL/STEP files alongside custom mechanical modifications (e.g., endoscope mounts, RealSense D405 wrist mounts).
- **`cad/gripper/`** includes designs for rigid jaws, parallel grippers, and compliant TPU soft grippers, as well as the LUA scripts required for IceSL slicing.
- **`src/`** Source code for hardware control and AI training. Includes LeRobot capture/teleoperation scripts and low-level Python scripts for understanding motor limits and kinematics.
- **`exp/`** Experimentation notes and results comparing different AI policies (ACT, SmolVLA) and the performance differential between the rigid and soft grippers.
- **`docs/`** Comprehensive project documentation spanning hardware assembly, Manjaro Linux setup, camera configuration, the machine learning pipeline, and daily research logs.
- **`media/`** Visual data including test photographs, research report figures, camera depth streams, and video demonstrations.

## References

- [Hugging Face LeRobot](https://github.com/huggingface/lerobot)
- [SO-ARM100 GitHub](https://github.com/TheRobotStudio/SO-ARM100)
- [IceSL - LORIA](https://icesl.loria.fr/)
