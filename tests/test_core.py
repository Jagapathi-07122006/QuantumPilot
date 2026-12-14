from quantumpilot.core import validate_circuit, estimate_resources, build_experiment_plan


def sample():
    return {"qubits": 2, "gates": [{"name": "h", "target": 0}, {"name": "cx", "target": 1}], "objective": "test"}


def test_valid_spec():
    assert validate_circuit(sample()) == []


def test_invalid_qubit_count():
    data = sample()
    data["qubits"] = 0
    assert any("positive integer" in e for e in validate_circuit(data))


def test_unknown_gate():
    data = sample()
    data["gates"][0]["name"] = "made-up"
    assert any("unsupported" in e for e in validate_circuit(data))


def test_target_bounds():
    data = sample()
    data["gates"][0]["target"] = 2
    assert any("outside" in e for e in validate_circuit(data))


def test_estimator_counts_gates():
    result = estimate_resources(sample())
    assert result["valid"] and result["gate_count"] == 2


def test_plan_generation():
    result = build_experiment_plan(sample())
    assert result["valid"] and result["plan"]["objective"] == "test"


def test_invalid_spec_has_no_plan():
    data = sample()
    data["qubits"] = -1
    assert build_experiment_plan(data)["plan"] is None
