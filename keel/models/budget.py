from typing import Literal
from pydantic import BaseModel


class Budget(BaseModel):
    category: str
    limit_cents: int
    spent_cents: int = 0
    period: Literal["monthly", "weekly", "yearly"] = "monthly"

    @property
    def remaining_cents(self) -> int:
        return self.limit_cents - self.spent_cents

    @property
    def remaining_dollars(self) -> float:
        return self.remaining_cents / 100

    @property
    def is_over_budget(self) -> bool:
        return self.spent_cents > self.limit_cents
