from typing import Optional
from pydantic import BaseModel


class Portfolio(BaseModel):
    symbol: str
    quantity: float
    avg_cost_cents: int
    current_price_cents: Optional[int] = None

    @property
    def market_value_cents(self) -> Optional[int]:
        if self.current_price_cents is None:
            return None
        return int(self.quantity * self.current_price_cents)

    @property
    def unrealized_pnl_cents(self) -> Optional[int]:
        if self.current_price_cents is None:
            return None
        cost_basis = int(self.quantity * self.avg_cost_cents)
        return self.market_value_cents - cost_basis
