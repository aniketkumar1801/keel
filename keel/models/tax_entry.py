from typing import Literal, Optional
from pydantic import BaseModel


class TaxEntry(BaseModel):
    type: Literal["income", "expense", "capital_gain", "capital_loss", "deduction"]
    amount_cents: int
    year: int
    description: str
    receipt_id: Optional[str] = None

    @property
    def amount_dollars(self) -> float:
        return self.amount_cents / 100
