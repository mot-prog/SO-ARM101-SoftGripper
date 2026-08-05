# Human-in-the-Loop Reinforcement Learning (HIL-SERL)

> Was not used in this course due to lack of time

**Documentation:** [LeRobot HIL-SERL Guide](https://huggingface.co/docs/lerobot/hilserl)

Standard Behavior Cloning (ACT) plateaus quickly. To reach near-100% success rates, the robot must be allowed to explore the physical world and learn from its own mistakes in real-time. We achieve this using the **Human-in-the-Loop Sample-Efficient Reinforcement Learning (HIL-SERL)** architecture.

## 1. The HIL-SERL Workflow Pipeline

The protocol to deploy HIL-SERL on the SO-101 requires strict staging:

1. **Initial Exploration Dataset:** Record a dataset containing both successes (50%) and failures (50%).
2. **Reward Classifier Training:** Train a vision-based success detector (SARM/Classifier) on the 50/50 dataset so the AI learns to mathematically distinguish what a "win" looks like visually.
3. **Gold-Standard Dataset:** Record a smaller, pristine dataset with a 100% success rate to prime the policy.
4. **Live RL Deployment:** Launch the Actor-Learner architecture on the physical robot with a gamepad connected. The robot attempts the task. If it makes a dangerous or unproductive move, the human presses the gamepad trigger, takes over the Leader arm, corrects the trajectory, and hands control back.

## 2. Architecture: The Actor-Learner Split

HIL-SERL utilizes a distributed Soft Actor-Critic (SAC) system:

- **The Actor:** Runs the physical robot, explores the environment, and sends its trajectory experiences over a gRPC server.
- **The Learner:** Runs asynchronously on the GPU, calculating gradients and pushing updated neural network weights back to the Actor every few seconds (tuned via `policy_parameters_push_frequency`).

## 3. Critical Safety & Optimization Bounds

Allowing an AI to randomly explore with physical motors is highly dangerous.

- **End-Effector Workspace Bounding:** Using `lerobot-find-joint-limits`, a 3D bounding box (X, Y, Z coordinates) is established. The Reinforcement Learning agent is strictly confined to generating actions within this box, preventing it from smashing into the table or tearing its own 3D-printed chassis.
- **Intervention Strategy:** The human's goal is to become obsolete. Early in the training, human intervention should be high to block bad paths. As the WandB charts show the episodic reward increasing, the human must progressively step back, allowing the SAC algorithm to optimize the final micro-adjustments.
