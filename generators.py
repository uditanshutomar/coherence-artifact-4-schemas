"""
generators.py - The Output
"""

import json
from pathlib import Path
from schemas import IntentViolationEvent


def generate_intent_violation_event(event: IntentViolationEvent, output_dir: Path) -> Path:
    output_path = output_dir / "intent_violation_event.json"
    with open(output_path, "w") as f:
        f.write(event.model_dump_json(indent=2))

    return output_path


def generate_ansys_scenario(event: IntentViolationEvent, output_dir: Path) -> Path:
    ansys_data = {
        "boundary_condition_deltas": [
            {
                "parameter": "operator_override_authority",
                "original_assumption": "operator actions align with declared intent",
                "observed_reality": "operator override under time-pressure diverged from mission intent"
            }
        ],
        "assumption_mismatches": [
            {
                "assumption": "operator intent matches declared mission intent",
                "observed": f"operator action '{event.runtime_control_action.action}' under '{event.runtime_control_action.context}' context",
                "description": event.drift_analysis.reason
            }
        ]
    }

    output_path = output_dir / "ansys_scenario_001.json"
    with open(output_path, "w") as f:
        json.dump(ansys_data, f, indent=2)

    return output_path


def generate_synopsys_constraint(event: IntentViolationEvent, output_dir: Path) -> Path:
    synopsys_data = {
        "design_guardrail_updates": [
            {
                "guardrail": "runtime_intent_verification",
                "recommendation": "Add intent verification gate before accepting operator overrides",
                "rationale": event.drift_analysis.reason
            }
        ],
        "timing_constraints": [
            {
                "constraint": "intent_verification_latency",
                "max_latency_ms": 50,
                "description": "Intent verification must complete before override takes effect"
            }
        ]
    }

    output_path = output_dir / "synopsys_constraint_001.json"
    with open(output_path, "w") as f:
        json.dump(synopsys_data, f, indent=2)

    return output_path
