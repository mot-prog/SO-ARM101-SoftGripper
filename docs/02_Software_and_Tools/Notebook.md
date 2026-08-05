# LeRobot Setup & Pipeline Initialization

**Resource:** [LeRobot Quickstart Notebook](https://github.com/huggingface/lerobot/blob/main/examples/notebooks/quickstart.ipynb)

While the CLI is powerful, the fastest way to validate a new hardware setup and generate the exact terminal commands needed for your specific configuration is to use the official Jupyter Notebook provided by Hugging Face.

## 1. Dependency Installation

To enable notebook rendering, dataset visualization, and hardware telemetry, install the framework with all extended brackets:

```bash
uv pip install -e ".[notebook,dataset,training,viz,hardware]"
```

## 2. Pipeline Execution Strategy

The notebook is designed to step through the entire Imitation Learning pipeline:

1. **Calibration:** Centers the 12-bit motor encoders to prevent Integer Underflow bugs.
2. **Teleoperation:** Tests latency between Leader and Follower.
3. **Data Collection:** Records the `HDF5`/`Parquet` tabular data and MP4 visual data.
4. **Training & Evaluation:** Fine-tunes the policy.

**Usage Note:** Instead of running training indefinitely inside the notebook (which can lock up your IDE and memory), use the notebook to configure your parameters (ports, camera IDs), click _Run All_, and then **copy the generated CLI commands** into your Manjaro terminal for stable, headless execution.
