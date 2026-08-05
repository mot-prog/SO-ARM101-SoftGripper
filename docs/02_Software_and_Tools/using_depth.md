# Depth Data Integration & Video Encoding

https://huggingface.co/docs/lerobot/v0.6.0/en/video_encoding_parameters#depth-streams

> [!note] I was unable to use depth on ACT in my internship
> investigate of the use of depth could be really usefull (maybe a conversion to a gray scale video could be possible). [Source wich use the depth of the intel realsens](https://xberry.tech/xberry-lerobot-week-2-training-act-on-rgb-and-depth-data/)

**Context:** Integrating Intel RealSense D405 depth sensors into standard RGB-centric Vision-Language-Action (VLA) architectures.

## 1. The "Stacking Hack" (Legacy RGB-D Integration)

Standard lightweight policies (like ACT's ResNet backbone) are hardcoded to process 3-channel (RGB) images. Feeding them a raw 1-channel depth map causes a tensor shape mismatch.

- **The Workaround:** Instead of rewriting the PyTorch neural network architecture, duplicate the 1-channel depth array across three channels (R=Depth, G=Depth, B=Depth).
- **Result:** To the AI, it looks like a standard grayscale image, but the pixel intensities actually represent precise 3D spatial distances. The dataset is then saved with `"video.is_depth_map": false` to trick the framework.

## 2. Native Depth Encoding (LeRobot v0.6+)

LeRobot now natively supports processing depth data. However, raw depth data (16-bit integers or 32-bit floats) is too heavy for standard ML pipelines. LeRobot compresses physical distances into highly efficient HEVC video pixels.

![depthSteam](../../media/pictures/depth_stream.png)

### Critical `info.json` Parameters

| Parameter   | Type    | Default      | Description & Robotics Context                                                                                                                                                                                    |
| :---------- | :------ | :----------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `vcodec`    | `str`   | `"hevc"`     | High Efficiency Video Coding (Main 12). Capable of storing 12-bit gradients.                                                                                                                                      |
| `pix_fmt`   | `str`   | `"gray12le"` | Single-channel 12-bit grayscale format used to carry the quantized depth codes.                                                                                                                                   |
| `depth_min` | `float` | `0.01`       | The closest physical distance (in meters). Mapped to pixel value `0`.                                                                                                                                             |
| `depth_max` | `float` | `10.0`       | The furthest distance (in meters). Mapped to pixel value `4095`.                                                                                                                                                  |
| `use_log`   | `bool`  | `True`       | **CRITICAL:** If `true`, squashes physical distances logarithmically. This provides high precision for objects close to the gripper and lower precision for the background, saving massive amounts of disk space. |

### ⚠️ Hardware Interaction Warning

Never leave the **RealSense Viewer** application running while attempting to launch a LeRobot script. The viewer locks the USB serial bus, and Python will fail to initialize the `rgb_encoder` with a `Failed to connect` error. Use `Rerun` via LeRobot for live telemetry visualization instead.
