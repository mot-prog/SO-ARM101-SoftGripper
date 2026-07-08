# Notebook

https://github.com/huggingface/lerobot/blob/main/examples/notebooks/quickstart.ipynb

J'ai installé un notebook préconfiguré par _lerobot_ qui résume les commandes de bases pour configurer, téléopérer, record et entraîner une policie.

- Dans le dossier _lerobot_

```bash
uv pip install -e ".[notebook,dataset,training,viz,hardware]"
```

- Dans `src/learning/quickstart.ipynb`:
  Il faut modifier les maramètres en fonction des branchements, caméras ...
  Puis faire `Run All`, cela va générer toutes les commandes pour chaque sections.
