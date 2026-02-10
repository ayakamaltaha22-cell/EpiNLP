from __future__ import annotations
import json

from epinlp.config import EpiNLPConfig
from epinlp.kg.builder import build_demo_kg_from_manuscript
from epinlp.erto.erto import EpiNLP
from epinlp.utils.seed import set_seed


def main() -> None:
    set_seed(42)
    cfg = EpiNLPConfig()
    kg = build_demo_kg_from_manuscript()
    system = EpiNLP(cfg)
    logs = system.run(kg)
    print(json.dumps(logs, indent=2))


if __name__ == "__main__":
    main()
