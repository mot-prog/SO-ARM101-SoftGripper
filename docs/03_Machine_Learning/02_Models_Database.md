# Pre-Trained Model Database & Key Mapping

The following matrix tracks state-of-the-art (SOTA) foundation models and baseline policies compatible with the SO-101 arm structure.

## 1. SO-101 Validated Models Zoo

| Model (Repo ID)                                | Task Description         | Cameras Required | Camera POV | Recommended Strategy                                      |
| :--------------------------------------------- | :----------------------- | :--------------- | :--------- | :-------------------------------------------------------- |
| `lerobot/smolvla_so100_pickplace`              | Pick & Place             | 2                | Top, Wrist | SOTA VLA. Excellent for multi-camera generalization.      |
| `TakuyaHiraoka/act_so101_pick_diverse_objects` | Grasp diverse objects    | 1                | Wrist POV  | Excellent ACT baseline for single-camera hardware limits. |
| `Sa74ll/smolvla_so101_pickandplace`            | Pick & place red lego    | 2                | Top, Wrist | Good for evaluating SmolVLA spatial mapping.              |
| `Jingyi-Z/pi0_so101`                           | Pick red ball to bowl    | 2                | Top, Wrist | PI0 architecture test.                                    |
| `edge-inference/smolvla-so101-pick-orange`     | Pick orange (Simulation) | 2                | Front, Top | IsaacLab Sim-to-Real evaluation data.                     |

## 2. ⚠️ CRITICAL: Dictionary Key Mapping

Pre-trained Vision-Language-Action (VLA) models are structurally rigid regarding input dictionary keys.

- If a downloaded PI0 model was trained using the camera key `observation.images.laptop`, the neural network will _only_ open tensors labeled `laptop`.
- If your physical robot configuration names that same camera `top` or `wrist`, the forward pass will crash instantly.
- **Fix:** You must inspect the `config.json` of the Hugging Face model and use LeRobot's `Rename Map` utility to force your local hardware outputs to match the expected dictionary keys of the pre-trained model. _See [Rename Map and Empty Cameras](https://huggingface.co/docs/lerobot/v0.6.0/en/rename_map)_
