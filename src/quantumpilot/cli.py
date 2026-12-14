import json
import sys
from pathlib import Path
from .core import build_experiment_plan


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python -m quantumpilot.cli <circuit.json>")
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    result = build_experiment_plan(spec)
    print(json.dumps(result, indent=2))
    if not result["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
