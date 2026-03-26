"""Alpaca adapter — Phase 3 (not yet implemented).

Wraps alpaca-py for paper and live trading.
All order execution flows through Statis (ProposeTradeTool) before reaching this adapter.
This adapter is called AFTER Statis approves the trade.

Paper account: ALPACA_API_KEY + ALPACA_SECRET_KEY + ALPACA_PAPER=true
Live account:  same keys, ALPACA_PAPER=false — gated by Statis policy
"""
from __future__ import annotations

from typing import Optional


class AlpacaAdapter:
    """Alpaca integration for paper and live trading. Phase 3."""

    def __init__(self, api_key: str, secret_key: str, paper: bool = True) -> None:
        self.paper = paper
        self._api_key = api_key
        self._secret_key = secret_key
        # TODO Phase 3: initialize alpaca-py TradingClient
        # from alpaca.trading.client import TradingClient
        # self._client = TradingClient(api_key, secret_key, paper=paper)

    def get_account(self) -> dict:
        raise NotImplementedError("Phase 3")

    def get_positions(self) -> list[dict]:
        raise NotImplementedError("Phase 3")

    def place_order(
        self,
        symbol: str,
        side: str,
        notional: Optional[float] = None,
        quantity: Optional[float] = None,
        order_type: str = "market",
        limit_price: Optional[float] = None,
    ) -> dict:
        raise NotImplementedError("Phase 3")
