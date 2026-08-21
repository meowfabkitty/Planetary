"""Safety boundary for AI recommendations."""

from __future__ import annotations

from .models import ActionClass, Recommendation


class SafetyBoundary:
    """Prevents the advisory agent from becoming an execution authority."""

    @staticmethod
    def requires_approval(recommendation: Recommendation) -> bool:
        return recommendation.requires_human_approval or recommendation.action_class != ActionClass.INFORMATIONAL

    @staticmethod
    def authorize_execution(recommendation: Recommendation, *, human_approved: bool) -> None:
        if SafetyBoundary.requires_approval(recommendation) and not human_approved:
            raise PermissionError("Human/local authority approval is required before execution.")
