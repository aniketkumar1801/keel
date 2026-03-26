"""Financial strategy agent — Phase 4 (not yet implemented).

Scope:
  - Reads all expense, budget, and trade data from Statis receipts
  - Produces weekly/monthly financial summary
  - Generates actionable recommendations (cut spend categories, rebalance portfolio)
  - Each recommendation is a receipted strategy_advice action via Statis

To implement:
  1. Implement receipt aggregation across action types (log_expense, propose_trade)
  2. Build strategy prompt with full financial context
  3. Wire strategy_advice action type (log-only, for audit trail of recommendations)
  4. Add scheduling (weekly email digest — Phase 4 stretch goal)
"""


def run_strategy_agent(user_input: str) -> str:
    raise NotImplementedError("Strategy agent is Phase 4.")
