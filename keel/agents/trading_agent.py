"""Trading agent — Phase 3 (not yet implemented).

Scope:
  - Paper trading via Alpaca (alpaca-py)
  - Every trade proposal routes through Statis before touching Alpaca
  - Policy engine enforces: max_trade_size, environment_check (paper-only gate)
  - Live trading is unlocked by manually flipping the live_trade policy from DENY to APPROVED
  - Handles: "buy $500 of AAPL", "sell all my TSLA", "what's my portfolio worth?"

Statis dependencies:
  - max_trade_size policy condition handler
  - account_balance_min policy condition handler
  - environment_check policy condition handler (live_trade hard DENY)
  - propose_trade action type registered in worker/execute.py

Alpaca dependencies:
  - keel/adapters/alpaca.py fully implemented
  - ALPACA_API_KEY, ALPACA_SECRET_KEY, ALPACA_PAPER=true in config

To implement:
  1. Complete keel/adapters/alpaca.py (paper account: get_positions, place_order)
  2. Wire ProposeTradeTool to this agent
  3. Add portfolio query tool (read Alpaca positions)
  4. Seed policy rules via Statis API:
     - environment_check: DENY live_trade
     - max_trade_size: DENY if notional > 10000
     - account_balance_min: DENY if balance would drop below 1000
"""


def run_trading_agent(user_input: str) -> str:
    raise NotImplementedError(
        "Trading agent is Phase 3. Requires Alpaca adapter and policy conditions to ship first."
    )
