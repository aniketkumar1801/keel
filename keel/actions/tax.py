from typing import Literal
from pydantic import BaseModel


class LogTaxEntryAction(BaseModel):
    action_type: str = "log_tax_entry"
    type: Literal["income", "expense", "capital_gain", "capital_loss", "deduction"]
    amount_cents: int
    year: int
    description: str

    def to_statis_params(self) -> dict:
        return {
            "type": self.type,
            "amount_cents": self.amount_cents,
            "year": self.year,
            "description": self.description,
        }
