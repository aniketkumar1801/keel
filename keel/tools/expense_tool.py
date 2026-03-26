from datetime import date
from typing import Any, Optional, Type

from pydantic import BaseModel, Field

from .statis_tool import StatisActionTool


class LogExpenseInput(BaseModel):
    category: str = Field(description="Expense category, e.g. groceries, dining, transport, utilities")
    amount_cents: int = Field(description="Amount in cents, e.g. 4500 for $45.00")
    merchant: str = Field(description="Merchant or payee name")
    expense_date: str = Field(description="Date in YYYY-MM-DD format")
    notes: Optional[str] = Field(default=None, description="Optional notes about the expense")


class LogExpenseTool(StatisActionTool):
    name: str = "log_expense"
    description: str = (
        "Log a personal expense through Statis. Every expense is governed by the "
        "budget policy and produces a tamper-evident receipt. Use this whenever the "
        "user wants to record a transaction."
    )
    args_schema: Type[BaseModel] = LogExpenseInput

    def _build_action_params(self, **kwargs: Any) -> tuple[str, dict, dict]:
        return (
            "log_expense",
            {"entity_type": "expense", "entity_id": kwargs["merchant"]},
            {
                "category": kwargs["category"],
                "amount_cents": kwargs["amount_cents"],
                "merchant": kwargs["merchant"],
                "date": kwargs["expense_date"],
                "notes": kwargs.get("notes") or "",
            },
        )
