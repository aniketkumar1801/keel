from typing import Literal
from pydantic import BaseModel


class UpdateBudgetAction(BaseModel):
    action_type: str = "update_budget"
    category: str
    limit_cents: int
    period: Literal["monthly", "weekly", "yearly"] = "monthly"

    def to_statis_params(self) -> dict:
        return {
            "category": self.category,
            "limit_cents": self.limit_cents,
            "period": self.period,
        }
