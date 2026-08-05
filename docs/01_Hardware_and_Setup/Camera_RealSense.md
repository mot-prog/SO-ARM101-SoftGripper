# Vision Systems: Intel RealSense D405 & RGB Setup

Vision is the primary input modality for standard LeRobot policies (ACT, SmolVLA, Pi0). This document covers configuration, ML-specific hacks, and hardware troubleshooting.

## 1. Installation & Dependencies

To use the Intel RealSense depth camera with the LeRobot framework, install the specific extensions:

```bash
uv pip install "lerobot[intelrealsense]"
```

_Note: To view raw hardware output locally on Manjaro, install the viewer via `pamac build librealsense`._

## 2. ML Topology & "The Stacking Hack" (RGB+D)

Standard lightweight policies (like the ResNet-18 backbone used in ACT) are hardcoded to expect standard 3-channel RGB images.

- **The Problem:** Raw depth data is 1-channel, which crashes standard RGB vision encoders.
- **The Stacking Hack:** To feed depth data into ACT without rewriting the entire neural network architecture, duplicate the 1-channel depth map across 3 channels using a preprocessing script. Save it as a standard 3-channel MP4 video and set `"video.is_depth_map": false` in the dataset's `info.json` (it is set by default). The AI will process it as a normal image, naturally learning the depth features.

> investigate of the use of depth could be really usefull (maybe a conversion to a gray scale video could be possible). [Source wich use the depth of the intel realsens](https://xberry.tech/xberry-lerobot-week-2-training-act-on-rgb-and-depth-data/)

## 3. Framerate Synchronization & Lighting (Crucial)

- **The 30 FPS Requirement:** Most datasets are recorded at a strict 30 Hz.
- **The Low-Light Bug:** If your lab environment is too dark, standard webcams will automatically lower their shutter speed/frame rate (often dropping to 15 FPS) to let more light into the lens. **This will desynchronize the visual data from the 30 Hz motor telemetry**, ruining the dataset.
- **Solution:** Ensure the robot's workspace is heavily and consistently lit with bright LED desk lamps to lock the camera hardware at a stable 30 FPS.

## 4. Troubleshooting

- **Connection Error (`Failed to connect`):** If `lerobot-find-cameras realsense` throws an error, verify that the **RealSense Viewer** application is closed. The viewer locks the USB video port, blocking Python/OpenCV from accessing the stream.
- **Multi-Camera Topology:** A dual-camera setup is strictly required: one **Top/Global/base** view (for spatial awareness) and one **Wrist** view (for precise grasping alignment).
