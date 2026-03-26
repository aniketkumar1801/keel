"""ProposeTradeTool — Phase 3 (paper trading via Alpaca).

Every trade proposal routes through Statis before touching Alpaca:
  propose_trade → policy evaluates (max_trade_size, environment_check) → execute → receipt

The policy engine enforces:
  - environment_check: hard DENY on live_trade until manually flipped to APPROVED
  - max_trade_size: rejects notional above configured threshold
  - account_balance_min: rejects if trade would drop balance below floor
"""
from typing import Any, Literal, Optional, Type

from pydantic import BaseModel, Field

from .statis_tool import StatisActionTool


class ProposeTradeInput(BaseModel):
    symbol: str = Field(description="Ticker symbol, e.g. AAPL, TSLA")
    side: Literal["buy", "sell"] = Field(description="buy or sell")
    notional: Optional[float] = Field(default=None, description="USD value of the trade, e.g. 500.0 for $500")
    quantity: Optional[float] = Field(default=None, description="Number of shares (alternative to notional)")
    order_type: Literal["market", "limit"] = Field(default="market")
    limit_price: Optional[float] = Field(default=None, description="Limit price (required for limit orders)")
    environment: Literal["paper", "live"] = Field(default="paper", description="paper or live — live is policy-gated")


class ProposeTradeTool(StatisActionTool):
    """Phase 3 — not yet active. Requires Alpaca adapter and paper trading setup."""

    name: str = "propose_trade"
    description: str = (
        "Propose a stock or options trade. The trade is evaluated by the Statis policy "
        "engine before execution. Paper trading only until live trading is manually enabled."
    )
    args_schema: Type[BaseModel] = ProposeTradeInput

    def _build_action_params(self, **kwargs: Any) -> tuple[str, dict, dict]:
        return (
            "propose_trade",
            {"entity_type": "portfolio", "entity_id": "keel-portfolio"},
            {
                "symbol": kwargs["symbol"],
                "side": kwargs["side"],
                "notional": kwargs.get("notional"),
                "quantity": kwargs.get("quantity"),
                "order_type": kwargs.get("order_type", "market"),
                "limit_price": kwargs.get("limit_price"),
                "environment": kwargs.get("environment", "paper"),
            },
        )
