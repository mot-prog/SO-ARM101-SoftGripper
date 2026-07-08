# 🐧 Environment & OS Setup (Manjaro Linux)

## Virtual Environments (`uv`)

> 12_06.md, 01_07.md, Virtual Environment Path Issues Fixed

- **Bypassing PEP 668:** Manjaro strictly enforces PEP 668, preventing global pip installs. Always use `uv` to create isolated Python 3.12 environments (`.venv`).
- **Portability:** Virtual environments are NOT portable. If you move your project folder (e.g., from `~/github/` to `~/github/stage/`), the hardcoded absolute paths in `.venv/bin/` will break. You must delete and recreate the environment.
- **Timeout Fix:** When downloading massive Nvidia/PyTorch packages on a slow connection, `uv` might crash due to a watchdog timeout. Increase the timeout limit in your terminal variables if this happens (`UV_HTTP_TIMEOUT=1000 uv pip install...`).

## The Root Privilege Trap

- **The Problem:** Libraries like `keyboard` (for teleoperation) require `sudo` to read raw inputs on Linux. However, typing `sudo python script.py` forces Linux to use the global system Python, ignoring your Hugging Face `.venv`.
- **The Solution:** Always execute the Python binary directly from inside the virtual environment using its absolute path:
  ```bash
  sudo {ABSOLUTE_PATH}/./venv/bin/python your_script.py
  ```

## Hugging Face Authentication

> 18_06.md

- **Token:** To pull heavy models, create a `read` token at `huggingface.co/settings/tokens`.
- **Storage:** Downloaded models and datasets are cached globally in `~/.cache/huggingface/hub/`. Watch your disk space carefully!
