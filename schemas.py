"""
schemas.py - The Contract
"""

from datetime import datetime
from typing import Literal
from pydantic import BaseModel


class VerifiedSystemState(BaseModel):
    system_state: Literal["verified"]
    logic_status: Literal["green", "red"]
    physics_status: Literal["green", "red"]


class DeclaredIntent(BaseModel):
    mission_intent: str
    safety_constraints: list[str]


class RuntimeControlAction(BaseModel):
    action: Literal["override"]
    authority: Literal["operator", "system", "autonomous"]
    context: str


class DriftAnalysis(BaseModel):
    reason: str
    violation_type: str


class IntentViolationEvent(BaseModel):
    timestamp: datetime
    verified_system_state: VerifiedSystemState
    declared_intent: DeclaredIntent
    runtime_control_action: RuntimeControlAction
    drift_analysis: DriftAnalysis
