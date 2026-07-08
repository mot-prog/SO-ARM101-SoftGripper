# Intel RealSense D405 Configuration

You can see the output of this camera by installing `realsense-viewer`.
On manjaro : `pamac build librealsense`.

## Installation

> 07_07.md

To use the Intel RealSense camera with the framework, install the specific LeRobot dependencies:

```bash
uv pip install "lerobot[intelrealsense]"
```

## Troubleshooting: Detection Bug

> 07_07.md

- **Bug:** `lerobot-find-cameras realsense` fails to detect the camera, throwing an `ERROR: Failed to connect`.
- **Solution:** Close the **RealSense Viewer** application if it is running in the background. The viewer locks the USB video port, preventing Python from accessing the video stream. We will use **Rerun** to display content during a teleoperation for example.

## Observations

> 06_07.md

- The camera mounts perfectly onto the 3D-printed wrist support provided by LeRobot.
- The 2D RGB view matches the exact point-of-view (POV) seen in official Hugging Face datasets.
- The camera natively captures depth maps, which could be utilized for advanced obstacle avoidance or 3D object detection in future models.
