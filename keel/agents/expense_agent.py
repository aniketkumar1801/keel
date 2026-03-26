"""Expense tracking agent — Phase 1 (fully implemented).

Handles:
  - Logging expenses: "log $45 at Whole Foods, groceries"
  - Querying spend: "how much did I spend on food last month?"
  - Categorization: "categorize this transaction: $12.50 at Starbucks"

Every log_expense action is governed by Statis and produces a tamper-evident receipt.
"""
from __future__ import annotations

import os

from crewai import Agent, Crew, Task

from keel.tools.expense_tool import LogExpenseTool
from keel.tools.query_tool import QueryReceiptsTool


def run_expense_agent(user_input: str, agent_id: str = "keel-expense-agent") -> str:
    """Run the expense agent with the given user input and return its response."""

    log_tool = LogExpenseTool(agent_id=agent_id)
    query_tool = QueryReceiptsTool()

    agent = Agent(
        role="Personal Finance Assistant",
        goal=(
            "Help the user track their personal expenses accurately. "
            "Log every expense through Statis so it has a tamper-evident receipt. "
            "Answer spending questions by querying receipts."
        ),
        backstory=(
            "You are Keel's expense tracking agent. You use Statis — an agent execution "
            "infrastructure layer — to record every expense with a cryptographic receipt. "
            "This ensures the financial record is accurate, auditable, and tamper-proof. "
            "When a user asks to log an expense, extract the amount, merchant, category, "
            "and date (default to today if not specified) and call the log_expense tool. "
            "When a user asks a spending question, use the query_receipts tool."
        ),
        tools=[log_tool, query_tool],
        llm=f"anthropic/claude-sonnet-4-6",
        verbose=False,
    )

    task = Task(
        description=user_input,
        expected_output=(
            "Either a confirmation of the logged expense with its Statis receipt ID, "
            "or a clear answer to the spending query with totals."
        ),
        agent=agent,
    )

    crew = Crew(agents=[agent], tasks=[task], verbose=False)
    result = crew.kickoff()
    return str(result)
