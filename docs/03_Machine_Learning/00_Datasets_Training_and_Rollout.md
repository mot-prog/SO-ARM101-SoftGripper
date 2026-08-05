# Dataset, Training Policies and Real-World Rollouts

**ALL THE COMMAND LINES ARE AVAILABLE IN THE [QUICKSTART](../../src/learning/quickstart.ipynb)**

## Dataset Recording

We want to record datasets, to train policies on our own data.

### Lelab

You can use [Lelab](https://huggingface.co/docs/lerobot/main/en/lelab) a graphical way to record a dataset. User friendly, but I didn't succeed to record a dataset with a IntelRealsense.

### Local (CLI)

Install Hugging Face CLI :

```bash
uv pip install -U "huggingface_hub[cli]"
hf auth login
```

Keyboard shortcuts during data collection:

- `->` : Start recording an episode.
- `<-` : Cancel/Reset the current recording.
- `q` / `esc` : Save the dataset and upload it to the Hugging Face Hub.

### Download a dataset

You probably want to use online datasat which you don't have locally. For example you can use your own datasets on a powerfull computer which only servs to train models.
To do this you HAVE to download the online dataset. You have different possibilities.
One of them is to download it via

```bahs
hf dowload [dataset] --repo-type=dataset
```

That will download by default the dataset in `~/.cache/huggingface/hub/[dataset]`.
If you use _lerobot_ scripts to use the datasets tools (merge, modify, delete..) you have to copy or move it in `~/.cache/huggingface/lerobot/[user]/`.

```bash
cp -rL ~/.cache/huggingface/hub/[dataset] ~/.cache/huggingface/lerobot/[user]/[dataset]
```

_-L copy the raw data._

## Local Training (ACT Policy)

- Training a custom ACT policy locally generates massive checkpoints (e.g., ~8.7GB) saved every 2,000 steps in `outputs/train/`.
- Once the 30,000 steps finish, LeRobot automatically extracts the final lightweight model and pushes it to your HF account.
- **Cleanup:** If the cloud model works, you can safely delete the 8.7GB local folder to save disk space.

## Rollout Bugs & AI Behavior

When deploying the trained ACT policy (`lerobot-rollout`), several issues were observed:

1. **The 10.6 Hz Warning:** The terminal constantly throws a `Record loop is running slower (10.6 Hz) than the target FPS (30.0 Hz)` warning. This causes frame drops and slight physical instability. (Requires investigation into CPU bottlenecking or Camera overhead).
2. **Positional Bias:** The model succeeds 50% of the time when the cylinder is perfectly centered. If the cylinder is slightly off-center, the wrist camera cannot see it.
3. **The "Bugged Loop":** If the robot misses the object on the first try, it enters a continuous glitch loop where it repeatedly tries to grab empty air. It lacks a "recovery" or "re-evaluation" stage.
