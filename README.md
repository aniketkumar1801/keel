# Keel

Personal financial OS built on [CrewAI](https://github.com/crewAIInc/crewAI) + [Statis](https://statis.dev).

Every agent action — logging an expense, proposing a trade, updating a budget — routes through Statis before executing. This means every financial action has a tamper-evident receipt, is governed by policy rules, and can never execute twice.

## What Statis provides

Statis is agent execution infrastructure: the layer between AI agents and production systems.

```
Agent proposes action
       ↓
Statis Policy Engine evaluates (approve / deny / escalate)
       ↓
Distributed lock ensures exactly-once execution
       ↓
SHA-256 receipt written atomically
       ↓
Your agent receives the receipt
```

For a financial agent, this means:
- A trade can never be executed twice (no duplicate orders)
- A spend above your budget limit triggers human approval, not silent execution
- Every expense has a cryptographic receipt — useful for tax season
- Your family members can be added to the workspace with scoped permissions

## Architecture

```
keel/
  agents/         # CrewAI agents (one per financial domain)
  tools/          # Statis SDK wrappers as CrewAI tools
  actions/        # Pydantic action schemas
  adapters/       # External integrations (Alpaca, Plaid)
  config/         # Config loader (~/.keel/config.yaml)
  models/         # Domain models (Transaction, Budget, Portfolio)
scripts/
  smoke_test.py   # End-to-end verification
  cli.py          # CLI entry point
```

## Phases

| Phase | Feature | Status |
|-------|---------|--------|
| 1 | Expense tracking | Active |
| 2 | Budgeting (Statis policies as budget rules) | Pending |
| 3 | Paper trading (Alpaca) | Pending |
| 4 | Financial strategy agent | Pending |
| 5 | Tax data aggregation | Pending |
| 6 | Family multi-user access | Pending |
| 7 | Live trading (policy-gated) | Pending |

## Setup

```bash
git clone https://github.com/aniket/keel
cd keel
pip install -e .

cp .env.example .env
# Add your STATIS_API_KEY and ANTHROPIC_API_KEY
```

Or use a config file:

```yaml
# ~/.keel/config.yaml
statis:
  api_key: sk-...
  base_url: https://api.statis.dev

anthropic_api_key: sk-ant-...
```

## Run the smoke test

```bash
STATIS_API_KEY=<your-key> python scripts/smoke_test.py
```

Expected output:

```
  Keel Smoke Test
  Statis end-to-end verification

  Step 1: Proposing action → POST /actions
  Step 2: Evaluating policy → POST /actions/{id}/evaluate
  Step 3: Waiting for execution (distributed lock)...
  Step 4: Fetching receipt → GET /receipts/{action_id}

  Statis Receipt
  receipt_id    rec_01jq...
  action_id     statis-f7c3...
  decision      APPROVED
  rule_id       log-expense-policy
  approved_by   policy_engine
  executed_at   2026-03-25T18:42:07+00:00
  hash          a3f2e1d0bc94...

  Smoke test passed.
```

## CLI usage

```bash
# Log an expense
keel expense log "$45 at Whole Foods, groceries"

# Query spending
keel expense query "how much did I spend on food last month?"

# Check phase status
keel status
```

## Extending

Add a new agent by:
1. Creating an action schema in `keel/actions/`
2. Creating a tool in `keel/tools/` that extends `StatisActionTool`
3. Creating an agent in `keel/agents/` that uses the tool
4. Seeding a policy rule via `POST /policy-rules` on your Statis workspace

Every action you route through Statis gets a receipt. Every receipt is queryable. Your entire financial history has a tamper-evident audit trail.

## Reference implementation

Keel is a reference implementation — built by the Statis team to validate their own infrastructure with real financial stakes. It demonstrates what production-grade agentic financial tooling looks like when every action is governed and receipted.

Fork it, adapt it, use it as a starting point for your own financial agents.
