# Project Roadmap, Status & Best Practices

## 1. Project Status & Milestone Roadmap

### Soft vs. Rigid End-Effectors

- [x] **Baseline Rigidity Testing:** Benchmarked standard rigid 3D-printed PLA grippers across rigid object manipulation tasks (cube, cylinder).
- [x] **Soft Gripper Fabrication:** Initial fabrication of compliant TPU 95A end-effectors using IceSL anisotropic slicing.
- [ ] **Soft vs. Rigid Comparative Study:** Quantitative performance comparison (grasp success, alignment tolerance) between rigid and soft grippers on rigid objects (done on a 3d PLA cube in [soft_vs_rigid](../exp/rigid_vs_soft/press_blue_printed_cube.md)).
- [ ] **Soft Gripper Parametric Optimization:** Iterative design testing on finger geometry, infill density, and durometer variations.
- [ ] **Sensor Integration:** Mounting micro-pressure/tactile sensors on soft gripper fingers to measure real-time compliance force during grasping.

### Hardware & Vision Infrastructure

- [x] **Arm Assembly & Calibration:** Assembled and calibrated Leader-Follower SO-101 arms with Feetech STS3215 servos.
- [x] **Single RGB Camera Setup:** Deployed wrist-mounted RGB camera pipeline for low-cost manipulation.
- [x] **Dual-Camera Topology:** Integrated Intel RealSense D405 (Top-down view) alongside wrist view for 3D spatial mapping.
- [ ] **Using depth:** Using the D405 depth to improve the Fine-tunning of a model.

### Policy Benchmarking & Evaluation

- [x] **ACT Policy Evaluation:**
  - [x] Single RGB cylinder pick-and-place benchmarking.
  - [x] Train on a multitask merge dataset (bad results).
  - [x] Dual-camera cube manipulation across 5 spatial zones.
  - [x] Extended rollout scaling (180 additional episodes) on mannequin/endoscope task.

- [x] **SmolVLA Benchmarking:**
  - [x] Evaluated 8k, 16k, and 30k step checkpoints on single camera setups;
  - [x] Dual-camera cube manipulation across 5 spatial zones.
  - [ ] Train on a multitask merge dataset.
- [x] **PI05 (Libero) Benchmarking:**
  - [x] Dual-camera cube manipulation across 5 spatial zones ($B=1$).
  - [ ] Increasing the batch size and the learning time on a dual-camera cube manipulation.
  - [ ] Train on a multitask merge dataset.
- [ ] **Compare ACT vs VLA:** Improving VLA models with reward and ra-bs training to make a real comparison with ACT on a simple repetitive task.
- [ ] **Try text prompt command**
- [ ] **Try audio prompt command**

### Advanced ML Pipelines & RL (Future Work)

- [x] **VLM Dataset Annotation:** Patching subtask annotation scripts to run lightweight 3B parameter VLMs (`Qwen2.5-VL`) within 8GB VRAM limits.
- [ ] **SARM Training:** Training Stage-Aware Reward Models on dual-camera failure/success datasets. _First training in the local labo computer in src/learning/outputs/train/ or in the [hugging face hub](https://huggingface.co/mot-prog/so101_sarm_5000_wrist_mannequin)_.
- [ ] **RA-BC Training:** Deploying Reward-Aware Behavior Cloning with WandB-tuned `Kappa` weighting parameters.
- [ ] **HIL-SERL RL Deployment:** Setting up closed-loop Soft Actor-Critic (SAC) real-time human-in-the-loop interventions.
- [ ] **Command VLA with LLM:** Order a VLA with a LLM in real time.

---

## 2. Best practices

### Environment & OS (Linux (Arch / Manjaro))

- **PEP 668 Isolation:** Never use global `pip`. Always deploy isolated virtual environments via `uv`:

```bash
uv venv .venv --python 3.12
source .venv/bin/activate
```

- **Network Timeouts:** For large CUDA downloads, set `UV_HTTP_TIMEOUT=1000` to prevent watchdog crashes.
- **The `sudo` Environment Trap:** Scripts reading raw `/dev/input/` hardware (e.g., keyboard controls) require root privileges. Calling `sudo python` bypasses `.venv`. **Always use the absolute path:**

```bash
sudo $(pwd)/.venv/bin/python script.py
```

- **Virtual Environment Portability:** Moving or renaming the project folder breaks hardcoded binaries in `.venv/bin/`. Delete `.venv` and recreate it instead of debugging path errors.

---

### Hardware & Servos (SO-101)

- **Motor ID Order:** Daisy-chain motor IDs in **reverse sequence (6 down to 1)**, starting from the end-effector down to the base.
- **12-Bit Underflow Protection:** Servo position values range from `0` to `4095`. Calibrating a motor near `0` can cause an underflow to `4095` if pulled backward, resulting in a **violent 359° jerk**. Always calibrate resting positions near `2047`.
- **Voltage Overshoot:** Feetech servos require **7.4V**. Running on 5V causes "Overload" drops under high gripper stall torque.

---

### Vision Systems & Data Collection

- **Lighting vs. FPS:** Webcams automatically drop frame rates in dim lighting (e.g., from 30 FPS to 15 FPS). **This desynchronizes visual frames from 30 Hz motor telemetry.** Use dedicated bright LED desk lamps, or adapted cameras.
- **RealSense USB Lock:** Close `realsense-viewer` before executing Python scripts, as it locks the USB video node.
- **Clean Dataset Collection:**
  - Use `->` (Right Arrow) to record, `<-` (Left Arrow) to instantly cancel bad episodes.
  - Maintaining clean failure/success ratios prevents policy confusion.

---

### Machine Learning & VRAM Optimization

- **ZeroDivisionError Warning:** Never set `--save_freq=0` during training; it triggers an integer modulo crash (`step % cfg.save_freq`).
- **VRAM Fragmentation Fix:** Prevent CUDA out-of-memory errors first by **reduciing the batch size** then by setting the environment flag:

```bash
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
```

- **SARM Sample Weighting (`Kappa`):** Monitor `Kappa` on WandB during RA-BC training. If all weights trend to 1.0, lower `Kappa` to enforce selectivity over hesitation frames.
