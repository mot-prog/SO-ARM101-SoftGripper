- **Record a dataset** : https://huggingface.co/docs/lerobot/il_robots#record-a-dataset

* **Using LeRobotDataset v3.0** : https://huggingface.co/docs/lerobot/main/en/lerobot-dataset-v3#migrate-v21--v30

- Bases models(policies) : models sur lequels ont peut entraîner nos propres datasets et aussi (en même temps) la dataset d'autres personnes si celle-ci est pertinente.
  | Category | Policies | Training Paradigm | Data Needed |
  | -------------------------- | ------------------------ | ---------------------------------------- | ---------------------------------------- |
  | **Imitation Learning** | ACT, Diffusion, VQ-BeT | Mimic human demos | ~30–100 human demonstrations |
  | **Reinforcement Learning** | HIL-SERL (SAC), TD-MPC | Learn through trial & error | Few demos + online exploration |
  | **Vision-Language-Action** | SmolVLA, PI0, XVLA, Octo | Pre-trained foundation model + fine-tune | Can use language prompts; large datasets
