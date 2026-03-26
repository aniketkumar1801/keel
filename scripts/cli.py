#!/usr/bin/env python3
"""Keel CLI entry point."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import click
from rich.console import Console

console = Console()


@click.group()
def cli():
    """Keel — personal financial OS powered by CrewAI + Statis."""


@cli.group()
def expense():
    """Expense tracking commands."""


@expense.command("log")
@click.argument("description")
def expense_log(description: str):
    """Log an expense. Example: keel expense log '$45 at Whole Foods, groceries'"""
    from keel.agents.expense_agent import run_expense_agent
    result = run_expense_agent(f"Log this expense: {description}")
    console.print(result)


@expense.command("query")
@click.argument("question")
def expense_query(question: str):
    """Query your expenses. Example: keel expense query 'how much did I spend on food last month?'"""
    from keel.agents.expense_agent import run_expense_agent
    result = run_expense_agent(question)
    console.print(result)


@cli.command("smoke-test")
def smoke_test():
    """Run end-to-end smoke test against Statis API."""
    from scripts.smoke_test import run_smoke_test
    sys.exit(run_smoke_test())


@cli.command("status")
def status():
    """Show Keel phase status."""
    console.print("[bold]Keel — Phase Status[/bold]\n")
    phases = [
        ("1", "Expense tracking", "active", "log_expense via Statis + CrewAI"),
        ("2", "Budgeting", "pending", "requires budget_remaining policy condition in statis-core"),
        ("3", "Paper trading", "pending", "requires Alpaca adapter + trade policy conditions"),
        ("4", "Financial strategy", "pending", "requires phases 1-3 complete"),
        ("5", "Tax aggregation", "pending", "requires phases 1-3 complete"),
        ("6", "Family access", "pending", "requires multi-user Statis workspace"),
        ("7", "Live trading", "pending", "policy-gated — manual flip required"),
    ]
    for num, name, state, note in phases:
        color = "green" if state == "active" else "dim"
        marker = "+" if state == "active" else " "
        console.print(f"  [{color}][{marker}] Phase {num}: {name}[/{color}]")
        console.print(f"       [dim]{note}[/dim]")


if __name__ == "__main__":
    cli()
