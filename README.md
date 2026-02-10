# EpiNLP (reference implementation)

## Setup
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run (demo)
```bash
python main.py
```

This demo uses a small seeded knowledge graph and proxy evaluators. Replace:
- `build_demo_kg_from_manuscript()` with your KG builder over your corpus
- `proxy_evaluate_arch()` and `RLEEEnv` with real training/evaluation pipelines
