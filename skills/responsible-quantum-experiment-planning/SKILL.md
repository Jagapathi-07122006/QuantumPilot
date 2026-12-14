---
name: responsible-quantum-experiment-planning
description: Validate circuit metadata and draft transparent non-executing experiment plans.
---

# Workflow
1. Read the supplied circuit specification.
2. Validate qubit count, gate records, supported names, and target bounds.
3. Report errors and stop if validation fails.
4. Compute only documented metadata estimates.
5. Draft a plan that separates preparation from execution.
6. State that simulation and hardware execution are outside this prototype.
