# Environment & OS Setup (Manjaro Linux / Arch)

[Lerobot installation](<https://huggingface.co/docs/lerobot/installation?create_venv=uv+(PyTorch+%3E=+2.10+only)&activate_venv=uv+(PyTorch+%3E=+2.10+only)&install_ffmpeg=uv+(PyTorch+%3E=+2.10+only)#step-2-environment-setup>)

Running physical robotics frameworks on an Arch-based Linux distribution like Manjaro introduces specific OS-level constraints. This document outlines the standard operating procedures to maintain a stable LeRobot environment.

## 1. Virtual Environments & PEP 668 Constraints

Manjaro strictly enforces **PEP 668**, preventing global `pip` installations to protect the OS package manager (`pacman`/`pamac`).

- **The Solution:** Always use `uv` (a highly optimized Python package installer) to create strictly isolated Python 3.12 environments (`.venv`).
- **Timeout Fix:** When downloading massive PyTorch or NVIDIA CUDA binaries on a slower connection, `uv` may crash due to a watchdog timeout. Prepend the timeout extension to your installation commands:
  ```bash
  UV_HTTP_TIMEOUT=1000 uv pip install lerobot
  ```

## 2. The Portability Trap

Virtual environments are **NOT portable**. When `uv` creates a `.venv`, it hardcodes absolute paths (e.g., `/home/user/github/stage/...`) into the bin activation scripts.

- **Warning:** If you move your project folder or rename it, your terminal commands (like `lerobot-find-port`) will instantly break, returning `command not found`.
- **Fix:** Do not attempt to fix paths. Delete the `.venv` folder entirely and recreate it in the new directory.

## 3. The Root Privilege Trap (Teleoperation)

Linux enforces strict security on raw hardware inputs (`/dev/input/`), which is required by Python's `keyboard` library to read key presses when the terminal is not in focus (crucial for live teleoperation and RL intervention).

- **The Problem:** Running `sudo python script.py` forces Linux to drop your local virtual environment and execute the global system Python (which lacks your LeRobot dependencies).
- **The Solution:** You must call the absolute path of the Python binary located _inside_ your virtual environment while using `sudo`:

```bash
sudo $(pwd)/.venv/bin/python your_script.py
```

## 4. Hugging Face Hub Authentication & Cache

#### 1. Create the token on the website

- Go to **[huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)**.

- Click **“New token”**.

- Give it a name and select a role:
  - **`read`**: Download private repos/gated models (most common).

  - **`write`**: Push repos, create PRs, manage Spaces.

  - **`fine-grained`**: Select specific repo permissions (recommended for CI/CD or shared servers).

- Click **“Create”** and copy the token immediately (it looks like `hf_...`).

#### 2. Use it on your machine

**CLI login (interactive, cached locally)**

```bash
uv pip install -U "huggingface_hub[cli]"
hf auth login
```

#### **Storage Warning:**

By default, downloaded weights and datasets are cached globally in `~/.cache/huggingface/hub/`. VLA models (like SmolVLA) are highly unoptimized for storage (~10GB+ per checkpoint). Monitor this hidden folder closely to prevent your root drive from filling up.
