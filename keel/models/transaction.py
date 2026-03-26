from datetime import date
from typing import Optional
from pydantic import BaseModel


class Transaction(BaseModel):
    id: Optional[str] = None
    category: str
    amount_cents: int
    merchant: str
    date: date
    notes: Optional[str] = None
    receipt_id: Optional[str] = None  # Statis receipt ID after logging

    @property
    def amount_dollars(self) -> float:
        return self.amount_cents / 100
