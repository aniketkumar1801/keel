"""Plaid adapter — Phase 2 (not yet implemented).

Provides bank feed integration for automatic expense import.
Used by the budget agent to pull real transaction data instead of manual entry.

To implement:
  1. Set up Plaid sandbox item (link bank account)
  2. Use /transactions/sync to pull new transactions
  3. Each transaction flows through the expense agent for categorization + Statis logging
"""
from __future__ import annotations


class PlaidAdapter:
    """Plaid bank feed integration. Phase 2."""

    def __init__(self, client_id: str, secret: str, env: str = "sandbox") -> None:
        self.env = env
        # TODO Phase 2: initialize plaid-python client
        # from plaid.api import plaid_api
        # configuration = plaid.Configuration(host=plaid.Environment.Sandbox, ...)
        # self._client = plaid_api.PlaidApi(plaid.ApiClient(configuration))

    def get_transactions(self, access_token: str, start_date: str, end_date: str) -> list[dict]:
        raise NotImplementedError("Phase 2")

    def sync_transactions(self, access_token: str, cursor: str | None = None) -> dict:
        raise NotImplementedError("Phase 2")
