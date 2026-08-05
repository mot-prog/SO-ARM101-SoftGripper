# Reward-Aware Behavior Cloning ([SARM](https://huggingface.co/docs/lerobot/main/en/sarm) & [RA-BC](https://huggingface.co/docs/lerobot/main/en/sarm?annotation_mode=dual&verify_mode=single_stage&mode_explanation=single_stage#step-5-optional-train-policy-with-ra-bc))

To bypass the limitations of standard Imitation Learning, we utilize **Stage-Aware Reward Modeling (SARM)** to filter and evaluate the quality of human demonstrations offline.

## 1. The Annotation & VRAM Bottleneck

To train SARM, the dataset must first be annotated into text-prompted subtasks (e.g., "reach for cube," "close gripper," "lift"). See the _[Step 1: Subtask Annotation](https://huggingface.co/docs/lerobot/main/en/sarm#step-1-subtask-annotation)_ section

- **The Crash:** Running the automated Vision-Language Model (VLM) annotator (`subtask_annotation.py`) initially crashed because it attempted to load a massive 30B parameter foundation model into the 24GB RTX A5000.
- **The Fix:** The environment was patched to natively support the smaller, highly optimized `qwen2_5_vl` class. By explicitly modifying the script to bypass the universal wrapper and load the 3B parameter model, annotation runs successfully within VRAM limits.
- **PyTorch Memory Flags:** To prevent fragmentation during this process, ensure the system environment is flagged with: `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`.

## 2. RA-BC (Reward-Aware Behavior Cloning)

Once SARM is trained, it scores every single frame of your dataset and outputs a `sarm_progress.parquet` file. You then train your primary policy (ACT/PI0) using this data.

- **The Mechanism:** Frames that SARM scores highly (indicating clear progress toward the goal) are mathematically assigned a higher weight. The policy literally learns to ignore human hesitation and prioritize fluid, successful trajectories.
- **Tuning the `Kappa` Parameter:** `Kappa` defines the threshold at which a sample is given the maximum weight ($w=1$). See the _[Tuning RA-BC Kappa](https://huggingface.co/docs/lerobot/main/en/sarm#tuning-ra-bc-kappa)_ section
  > [!tip] Monitoring the RA-BC weights on WandB
  > If the charts show that almost all samples are receiving a weight of 1, your `Kappa` is too low. The model is treating bad data equally to good data, rendering the entire Reward Modeling process useless.
