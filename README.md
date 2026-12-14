# QuantumPilot

A deterministic assistant for validating quantum circuit metadata and preparing experiment plans.

## Features
- Validate qubit counts, gate records, and target indices.
- Count supplied gate records.
- Compute a simple metadata-based depth proxy.
- Produce a plan with explicit limitations.

## Example
```json
{
  "qubits": 2,
  "gates": [{"name": "h", "target": 0}, {"name": "cx", "target": 1}],
  "objective": "Prepare a small circuit for external simulation"
}
```

## Run
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src python -m quantumpilot.cli examples/circuit.json
```

This project validates metadata and drafts plans only; it does not simulate or execute circuits.
