# **Lerobot environment**

```
LeRobot (the framework)
├── Policies (different approaches to robot AI):
│   ├── ACT              → Imitation learning (transformer)
│   ├── Diffusion Policy  → Imitation learning (denoising diffusion)
│   ├── VQ-BeT            → Imitation learning (vector quantization)
│   ├── TD-MPC            → Model-based RL
│   ├── SmolVLA / PI0     → Vision-Language-Action (foundation models)
│   ├── XVLA              → Cross-embodiment generalist
│   └── HIL-SERL / SAC    → Reinforcement learning with human feedback
│
├── Dataset tools (collect, process, crop demos)
├── Training infrastructure (lerobot-train)
└── Robot hardware abstractions
```

## Key Distinctions

| Category                   | Policies                 | Training Paradigm                        | Data Needed                              |
| -------------------------- | ------------------------ | ---------------------------------------- | ---------------------------------------- |
| **Imitation Learning**     | ACT, Diffusion, VQ-BeT   | Mimic human demos                        | ~30–100 human demonstrations             |
| **Reinforcement Learning** | HIL-SERL (SAC), TD-MPC   | Learn through trial & error              | Few demos + online exploration           |
| **Vision-Language-Action** | SmolVLA, PI0, XVLA, Octo | Pre-trained foundation model + fine-tune | Can use language prompts; large datasets |

---

## How Each Policy Type "Thinks"

### ACT / Diffusion / VQ-BeT (Imitation)

> "Here are 50 demos of humans doing the task. Learn to copy them."
>
> - No exploration, no reward signal
> - Policy can only do what was demonstrated
> - Fast to train, simple pipeline

### HIL-SERL (Reinforcement Learning)

> "Here are a few demos to train a reward detector. Now explore on your own — a human will help if you go wrong."
>
> - **Learns to surpass demonstrations** through exploration
> - Needs a reward signal (classifier or human feedback)
> - Can discover faster/better strategies than the human demos

### SmolVLA / PI0 / XVLA (Foundation Models)

> "Here's a massive pre-trained model that understands images, language, and robot actions. Fine-tune it on my task."
>
> - Understands natural language instructions ("pick up the red cup")
> - Generalizes across tasks and robots (especially XVLA)
> - Requires large pre-training + fine-tuning data

---

## When Would You Choose a model?

| Scenario                                                     | Recommended                     |
| ------------------------------------------------------------ | ------------------------------- |
| You want simplicity & fast results                           | **ACT** or **Diffusion Policy** |
| You want the robot to **exceed** human demo quality          | **HIL-SERL**                    |
| You have language instructions ("put the spoon in the bowl") | **SmolVLA** or **PI0**          |
| You want one model that works across many tasks/robots       | **XVLA**                        |
| You want smooth, precise control for contact-rich tasks      | **Diffusion Policy**            |
| You want one policy for bimanual manipulation                | **ACT**                         |

## Can They Be Combined?

Yes! In practice, people sometimes combine approaches:

- Use a **VLA** (SmolVLA) for high-level understanding ("which object to pick?")
- Use a **Diffusion Policy** or **SAC** for low-level execution ("how to grasp it precisely?")
- Use **HIL-SERL** to fine-tune an imitation policy beyond human performance

---

# Robotics Learning Architecture: Policies, Reward Models, and RL Systems

When training AI for robotics (like the SO-ARM100/101), it is crucial to separate the different components of the learning ecosystem. This document clarifies the difference between Policies (ACT), Reward Models (SARM), and RL Frameworks (HIL-SERL).

| **Policy**                                                                                                                        | **Model**                                                                                                                                             |
| --------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| A **policy** is specifically a function that maps **observations → actions**. It tells the robot _what to do_ given what it sees. | A **model** is a broader term for any learned function. Policies are one type of model, but so are reward models, world models, value functions, etc. |
| Examples: **ACT**, BC (Behavior Cloning), PI0, SmolVLA                                                                            | Examples: SARM (reward model), world models, CLIP encoders, etc.                                                                                      |

## 1. The Policy (The Actor)

**Examples:** ACT, SmolVLA, Pi0, Diffusion Policy

- **What it does:** Predicts **actions**. It takes observations (video frames, joint positions) and outputs specific motor commands (XYZ coordinates, motor angles).
- **How it learns (Vanilla):** Supervised learning via **Behavior Cloning (BC)**. It strictly memorizes and mimics human demonstrations. It does not inherently understand "success" or "failure," it only knows "what the human did."

## 2. The Reward Models (The Evaluator)

**Examples:** SARM, Robometer, TOPReward

- **What it does:** Predicts **task progress**. It takes observations and outputs a scalar value (0 → 1) indicating how close the robot is to completing its goal. It **never** predicts motor actions.
- **The Models in LeRobot:**
  - **SARM (Stage-Aware Reward Modeling):** Fine-tuned on a specific dataset. Requires annotations (subtasks) but provides very structured, interpretable progress. Ideal for offline weighted learning.
  - **Robometer:** Pre-trained on massive datasets (1M+ trajectories). General-purpose across tasks, doesn't require specific dataset annotations.
  - **TOPReward:** Zero-shot. No training required. Uses frozen VLM token probabilities to instantly judge success based purely on a text prompt and video.

## 3. The RL Framework (The Training Engine)

**Example:** HIL-SERL (Human-in-the-Loop Sample-Efficient Robotic Learning)

- **What it is:** A complete **Reinforcement Learning (RL) Pipeline**. It is not a reward model, nor is it a simple policy.
- **What it does:** It is the system that continuously runs the robot in the real world, collects experiences, queries a reward signal (like a classifier or a Reward Model), and mathematically updates the Policy (using algorithms like SAC or PPO).

---

## How to Combine Them: Improving an ACT Policy

To make an ACT policy less "random" and more robust, we can introduce a Reward Model. There are two main ways to use a Reward Model to improve a policy:

### Approach A: RA-BC (Reward-Aware Behavior Cloning)

- _Status in LeRobot: Natively Implemented_
- **How it works:** This is an offline process. The Reward Model (e.g., SARM) analyzes your recorded human dataset and assigns a "progress score" to every frame. When training the ACT policy, frames that resulted in high progress are given a higher "weight." The AI pays more attention to your best movements and ignores your hesitations or mistakes.

### Approach B: Online Reinforcement Learning (RM-Guided RL)

- _Status in LeRobot: Theoretically Supported (Requires custom RL loop like SERL)_
- **How it works:** This is a live process.
  1. The robot looks at the table.
  2. **ACT** predicts a movement and executes it.
  3. The **Reward Model** looks at the new camera frame and gives a score (e.g., +0.1 for getting closer to the object).
  4. An **RL Framework (like HIL-SERL)** uses that +0.1 score to mathematically adjust the ACT neural network in real-time.
- **Pros:** Allows the robot to surpass human performance and adapt to live perturbations.
- **Cons:** Harder to set up. Requires safety constraints to prevent the robot from breaking things while "exploring" (Reward Hacking).
