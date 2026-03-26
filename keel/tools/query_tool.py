"""QueryReceiptsTool — query logged expenses and actions from Statis receipts."""
from __future__ import annotations

import os
from typing import Any, Optional, Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from statis import StatisClient


class QueryReceiptsInput(BaseModel):
    action_type: Optional[str] = Field(default=None, description="Filter by action type, e.g. log_expense, propose_trade")
    category: Optional[str] = Field(default=None, description="Filter expenses by category")
    start_date: Optional[str] = Field(default=None, description="Start date YYYY-MM-DD")
    end_date: Optional[str] = Field(default=None, description="End date YYYY-MM-DD")
    limit: int = Field(default=50, description="Max number of receipts to return")


class QueryReceiptsTool(BaseTool):
    name: str = "query_receipts"
    description: str = (
        "Query past actions and expenses from Statis receipts. Use this to answer "
        "questions like 'how much did I spend on groceries last month?' or "
        "'show me all my recent trades'."
    )
    args_schema: Type[BaseModel] = QueryReceiptsInput

    def _run(
        self,
        action_type: Optional[str] = None,
        category: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        limit: int = 50,
    ) -> str:
        client = StatisClient(
            api_key=os.environ.get("STATIS_API_KEY", ""),
            base_url=os.environ.get("STATIS_BASE_URL", "https://api.statis.dev"),
        )
        try:
            params: dict[str, Any] = {"limit": limit}
            if action_type:
                params["action_type"] = action_type
            if start_date:
                params["start_date"] = start_date
            if end_date:
                params["end_date"] = end_date

            resp = client._http.get("/receipts", params=params)
            if not resp.is_success:
                return f"Failed to query receipts: {resp.status_code} {resp.text}"

            receipts = resp.json()
            if not receipts:
                return "No receipts found matching your query."

            # Filter by category client-side if needed
            if category:
                receipts = [
                    r for r in receipts
                    if r.get("execution_result", {}) and
                    r["execution_result"].get("parameters", {}).get("category") == category
                ]

            total_cents = 0
            lines = []
            for r in receipts:
                params_data = (r.get("execution_result") or {}).get("parameters", {})
                amount = params_data.get("amount_cents", 0)
                merchant = params_data.get("merchant", "")
                cat = params_data.get("category", "")
                date_str = params_data.get("date", "")
                total_cents += amount
                lines.append(f"  {date_str}  {merchant:<25} {cat:<15} ${amount/100:.2f}")

            summary = "\n".join(lines)
            total_line = f"\nTotal: ${total_cents/100:.2f} across {len(receipts)} entries"
            return summary + total_line
        finally:
            client.close()
