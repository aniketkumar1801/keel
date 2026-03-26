"""Budget agent — Phase 2 (not yet implemented).

Scope:
  - Budget rules are stored as Statis policy conditions (budget_remaining per category)
  - Monitors spend vs. limits by querying receipts
  - Triggers HITL escalation via Statis console when overspend is detected
  - Handles: "set my groceries budget to $500/month", "am I over budget this month?"

Statis dependencies:
  - budget_remaining policy condition handler (needs to ship in statis-core)
  - update_budget action type registered in worker/execute.py

To implement:
  1. Wire UpdateBudgetTool (keel/tools/budget_tool.py) to this agent
  2. Add budget state management (read current spend from receipts, compare to limits)
  3. Implement overspend detection and escalation via Statis HITL flow
"""


def run_budget_agent(user_input: str) -> str:
    raise NotImplementedError(
        "Budget agent is Phase 2. Requires budget_remaining policy condition "
        "handler to be shipped in statis-core first."
    )
