"""UpdateBudgetTool — Phase 2 (budgeting with Statis policy enforcement).

Budget rules are stored as Statis policy conditions (budget_remaining per category).
Overspend above threshold triggers HITL escalation via the Statis console.
"""
from typing import Any, Literal, Type

from pydantic import BaseModel, Field

from .statis_tool import StatisActionTool


class UpdateBudgetInput(BaseModel):
    category: str = Field(description="Budget category, e.g. groceries, dining, transport")
    limit_cents: int = Field(description="Monthly limit in cents, e.g. 50000 for $500/month")
    period: Literal["monthly", "weekly", "yearly"] = Field(default="monthly")


class UpdateBudgetTool(StatisActionTool):
    """Phase 2 — not yet active. Requires budget_remaining policy condition handler."""

    name: str = "update_budget"
    description: str = "Set or update a spending budget for a category."
    args_schema: Type[BaseModel] = UpdateBudgetInput

    def _build_action_params(self, **kwargs: Any) -> tuple[str, dict, dict]:
        return (
            "update_budget",
            {"entity_type": "budget", "entity_id": kwargs["category"]},
            {
                "category": kwargs["category"],
                "limit_cents": kwargs["limit_cents"],
                "period": kwargs.get("period", "monthly"),
            },
        )
