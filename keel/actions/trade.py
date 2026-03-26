from typing import Literal, Optional
from pydantic import BaseModel


class ProposeTradeAction(BaseModel):
    action_type: str = "propose_trade"
    symbol: str
    side: Literal["buy", "sell"]
    quantity: Optional[float] = None
    notional: Optional[float] = None  # USD value — used by max_trade_size policy condition
    order_type: Literal["market", "limit"] = "market"
    limit_price: Optional[float] = None
    environment: str = "paper"  # "paper" | "live" — used by environment_check policy condition

    def to_statis_params(self) -> dict:
        return {
            "symbol": self.symbol,
            "side": self.side,
            "quantity": self.quantity,
            "notional": self.notional,
            "order_type": self.order_type,
            "limit_price": self.limit_price,
            "environment": self.environment,
        }
