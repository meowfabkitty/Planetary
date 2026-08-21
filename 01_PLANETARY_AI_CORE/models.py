"""Domain models for advisory Planetary Intelligence decisions."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any


class ActionClass(str, Enum):
    INFORMATIONAL = "I"
    OPERATIONAL = "II"
    CIVILIZATION_CRITICAL = "III"


@dataclass(frozen=True)
class Observation:
    source: str
    metric: str
    value: float
    unit: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    provenance: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Recommendation:
    summary: str
    rationale: str
    confidence: float
    action_class: ActionClass = ActionClass.INFORMATIONAL
    alternatives: tuple[str, ...] = ()
    requires_human_approval: bool = True


@dataclass(frozen=True)
class DecisionRecord:
    recommendation: Recommendation
    decision: str
    authority: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    audit_id: str | None = None
