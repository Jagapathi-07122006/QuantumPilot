SUPPORTED_GATES = {"h", "x", "y", "z", "s", "t", "rx", "ry", "rz", "cx", "cz", "swap", "measure"}


def validate_circuit(spec):
    errors = []
    if not isinstance(spec, dict):
        return ["circuit specification must be an object"]
    qubits = spec.get("qubits")
    if isinstance(qubits, bool) or not isinstance(qubits, int) or qubits < 1:
        errors.append("qubits must be a positive integer")
    gates = spec.get("gates")
    if not isinstance(gates, list):
        return errors + ["gates must be a list"]
    for i, gate in enumerate(gates):
        if not isinstance(gate, dict):
            errors.append(f"gate at index {i} must be an object")
            continue
        name = gate.get("name")
        if not isinstance(name, str) or name.lower() not in SUPPORTED_GATES:
            errors.append(f"unsupported or missing gate name at index {i}")
        target = gate.get("target")
        if target is not None:
            if isinstance(target, bool) or not isinstance(target, int):
                errors.append(f"target at gate index {i} must be an integer")
            elif isinstance(qubits, int) and not isinstance(qubits, bool) and not 0 <= target < qubits:
                errors.append(f"target {target} at gate index {i} is outside the circuit")
    return errors


def estimate_resources(spec):
    errors = validate_circuit(spec)
    if errors:
        return {"valid": False, "errors": errors, "gate_count": None, "depth_proxy": None}
    layers = [0] * spec["qubits"]
    global_layer = 0
    for gate in spec["gates"]:
        target = gate.get("target")
        if target is None:
            global_layer = max(max(layers, default=0), global_layer) + 1
            layers = [global_layer] * len(layers)
        else:
            layers[target] = max(layers[target], global_layer) + 1
    return {
        "valid": True, "errors": [], "gate_count": len(spec["gates"]),
        "depth_proxy": max(layers, default=0), "qubit_count": spec["qubits"],
        "note": "Metadata-only estimate; not compiler depth or hardware runtime."
    }


def build_experiment_plan(spec):
    estimate = estimate_resources(spec)
    if not estimate["valid"]:
        return {"valid": False, "errors": estimate["errors"], "plan": None}
    return {
        "valid": True, "errors": [],
        "plan": {
            "objective": spec.get("objective", "Inspect the supplied circuit"),
            "qubits": spec["qubits"], "gate_count": estimate["gate_count"],
            "depth_proxy": estimate["depth_proxy"],
            "steps": [
                "Review circuit metadata and objective.",
                "Confirm gate definitions and qubit mapping.",
                "Select a simulator or backend separately using current documentation.",
                "Run externally and record actual results."
            ],
            "limitations": ["No simulation or hardware execution is performed.",
                            "Resource values are estimates, not measured performance."]
        }
    }
