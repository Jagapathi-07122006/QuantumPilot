# Explainability

## Decision / Reasoning
QuantumPilot accepts a positive integer qubit count and an ordered list of gate records. Each record contains a gate name and optional target-qubit index. Validation checks record shape, supported gate vocabulary, and target bounds.

The estimator counts gate records and computes a simple depth proxy by assigning each gate to the next available layer for its target qubit. Gates without a target are placed in a sequential global layer. This is a metadata-only estimate; it does not model commutation, multi-qubit coupling, compiler optimization, noise, or backend scheduling. The planner returns no plan when validation fails.

## Inputs / Data sources
The only data source is caller-supplied JSON:
- `qubits`: positive integer.
- `gates`: list of gate objects.
- Each gate has `name` from `h`, `x`, `y`, `z`, `s`, `t`, `rx`, `ry`, `rz`, `cx`, `cz`, `swap`, `measure`.
- Optional `target`: integer from zero through `qubits - 1`.
- Optional `objective`: descriptive string.

No external backend catalogue, calibration data, noise model, or hardware service is queried.

## Implementation
- `src/quantumpilot/core.py` validates metadata, counts gates, computes the depth proxy, and creates experiment plans.
- `src/quantumpilot/cli.py` loads a JSON specification and prints the plan.
- `tests/test_core.py` covers valid input, invalid qubit counts, unsupported gates, target bounds, estimates, and plan generation.
- `tools/*.yaml` describe validation, estimation, and planning operations.
- `skills/responsible-quantum-experiment-planning/SKILL.md` documents the workflow.

## Limits / Known issues
This is a deterministic local prototype. It does not build executable circuits, simulate quantum states, run algorithms, connect to Qiskit or cloud quantum services, submit jobs, or measure fidelity. Its depth value is a simple proxy, not compiler-grade circuit depth. Estimates are not hardware runtime, cost, or performance predictions.
