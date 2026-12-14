from pathlib import Path
required = ["agent.yaml", "SOUL.md", "RULES.md", "DUTIES.md", "AGENTS.md", "EXPLAINABILITY.md", "README.md", "src/quantumpilot/core.py", "src/quantumpilot/cli.py", "tests/test_core.py"]
missing = [p for p in required if not Path(p).is_file()]
print({"required_files": len(required), "missing": missing, "ready": not missing})
raise SystemExit(bool(missing))
