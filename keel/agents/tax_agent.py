"""Tax data aggregation agent — Phase 5 (not yet implemented).

Scope:
  - Aggregates income, expenses, and capital gains/losses from Statis receipts
  - Generates structured tax summary (not auto-file — human reviews before submission)
  - Exports in a format suitable for CPA or TurboTax upload
  - Handles: "summarize my 2025 taxes", "what are my deductible expenses?"

Note: This does not auto-file taxes. Actual filing carries professional liability.
Output is a structured report that a human reviews and submits.

To implement:
  1. Aggregate log_expense receipts by tax category (deductible vs. non-deductible)
  2. Aggregate propose_trade receipts for capital gains calculation
  3. Generate IRS-friendly summary (Schedule C, Schedule D as applicable)
  4. Add log_tax_entry action for manual income/deduction entries
"""


def run_tax_agent(user_input: str) -> str:
    raise NotImplementedError("Tax agent is Phase 5.")
