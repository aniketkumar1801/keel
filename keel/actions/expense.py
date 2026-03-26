from datetime import date
from typing import Optional
from pydantic import BaseModel


class LogExpenseAction(BaseModel):
    action_type: str = "log_expense"
    category: str
    amount_cents: int
    merchant: str
    date: date
    notes: Optional[str] = None

    def to_statis_params(self) -> dict:
        return {
            "category": self.category,
            "amount_cents": self.amount_cents,
            "merchant": self.merchant,
            "date": self.date.isoformat(),
            "notes": self.notes or "",
        }
