# Policy Benchmarking & Experimental Results

This directory contains evaluation logs, observation notes, and success rate benchmarks across three different robotic policy architectures evaluated on the SO-101 manipulator arm using the LeRobot framework.

## Evaluated Architectures

| Policy                                        | Type                         | Model Size   | Primary Use Case in Project                                      | Status                 |
| :-------------------------------------------- | :--------------------------- | :----------- | :--------------------------------------------------------------- | :--------------------- |
| **ACT** _(Action Chunking with Transformers)_ | Imitation Learning           | ~50M params  | Core baseline for rigid vs. soft gripper comparison              | **Primary Focus**      |
| **SmolVLA**                                   | Vision-Language-Action (VLA) | ~500M params | Exploratory multi-task generalization & fluid trajectory testing | Secondary Evaluation   |
| **PI05 (Libero)**                             | Vision-Language-Action (VLA) | ~4B params   | High-capacity VLA benchmarking under hardware constraints        | Exploratory Evaluation |

## Summary of Architectural Trade-offs

1. **ACT (Action Chunking with Transformers):**
   - **Pros:** Highly resource-efficient, fast training convergence (2–3 hours for 100 episodes on an 8GB RTX 3070), stable inference rate (~10–30 Hz).
   - **Cons:** Struggles with multi-tasking without language conditioning; prone to trajectory overfitting on single targets.
   - **Decision:** Selected as the primary policy for the quantitative evaluation of the soft vs. rigid gripper.

2. **SmolVLA & PI05 (VLA Models):**
   - **Pros:** Higher trajectory fluidity, dynamic visual closed-loop behavior (e.g., SmolVLA adjusts mid-air if target objects move), language-conditioned multi-task capacity.
   - **Cons:** High computational footprint requiring low batch sizes ($B=1$) on a 24GB VRAM, resulting in severe inference latency bottlenecks (~3 Hz) and longer training cycles. Full performance requires advanced pipelines like Reward-Aware Behavior Cloning (RA-BC) or SARM annotations.
