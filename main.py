"""
main.py - The Execution
"""

from datetime import datetime, timezone
from pathlib import Path

from schemas import (
    VerifiedSystemState,
    DeclaredIntent,
    RuntimeControlAction,
    DriftAnalysis,
    IntentViolationEvent,
)
from generators import (
    generate_intent_violation_event,
    generate_ansys_scenario,
    generate_synopsys_constraint,
)

# Fixed timestamp for deterministic output
FIXED_TIMESTAMP = datetime(2025, 1, 6, 12, 0, 0, tzinfo=timezone.utc)


def main():
    verified_system_state = VerifiedSystemState(
        system_state="verified",
        logic_status="green",
        physics_status="green",
    )

    declared_intent = DeclaredIntent(
        mission_intent="maximize throughput without exceeding safety envelope",
        safety_constraints=[
            "do not exceed thermal limits",
            "maintain minimum safety margins",
        ],
    )

    runtime_control_action = RuntimeControlAction(
        action="override",
        authority="operator",
        context="time-pressure",
    )

    drift_analysis = DriftAnalysis(
        reason="Operator override under time-pressure bypassed intent verification",
        violation_type="semantic_intent_ambiguity",
    )

    intent_violation_event = IntentViolationEvent(
        timestamp=FIXED_TIMESTAMP,
        verified_system_state=verified_system_state,
        declared_intent=declared_intent,
        runtime_control_action=runtime_control_action,
        drift_analysis=drift_analysis,
    )

    output_dir = Path(__file__).parent / "output"
    output_dir.mkdir(exist_ok=True)

    event_path = generate_intent_violation_event(intent_violation_event, output_dir)
    ansys_path = generate_ansys_scenario(intent_violation_event, output_dir)
    synopsys_path = generate_synopsys_constraint(intent_violation_event, output_dir)

    print(event_path)
    print(ansys_path)
    print(synopsys_path)


if __name__ == "__main__":
    main()
