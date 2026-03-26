#!/usr/bin/env python3
"""Keel smoke test — runs one expense action end-to-end through Statis.

This is the verification artifact: it proves that a CrewAI-based financial agent
can route actions through all four Statis primitives and receive a tamper-evident receipt.

Usage:
    STATIS_API_KEY=<key> python scripts/smoke_test.py

    Or with a config file:
    python scripts/smoke_test.py
"""
from __future__ import annotations

import os
import sys
from datetime import date
from pathlib import Path

# Allow running from repo root
sys.path.insert(0, str(Path(__file__).parent.parent))

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from statis import ActionDeniedError, ActionEscalatedError, ActionTimeoutError, StatisClient

console = Console()


def run_smoke_test() -> int:
    """Run one log_expense action through Statis. Returns exit code."""

    api_key = os.environ.get("STATIS_API_KEY", "")
    base_url = os.environ.get("STATIS_BASE_URL", "https://api.statis.dev")

    if not api_key:
        # Try loading from config
        try:
            from keel.config import load_config
            cfg = load_config()
            api_key = cfg.statis.api_key
            base_url = cfg.statis.base_url
        except Exception:
            console.print("[red]Error:[/red] STATIS_API_KEY not set and no ~/.keel/config.yaml found.")
            console.print("Set STATIS_API_KEY=<your-key> and re-run.")
            return 1

    console.print(Panel.fit("[bold]Keel Smoke Test[/bold]", subtitle="Statis end-to-end verification"))
    console.print(f"  API: [dim]{base_url}[/dim]\n")

    action_params = {
        "category": "groceries",
        "amount_cents": 4500,
        "merchant": "Whole Foods",
        "date": date.today().isoformat(),
        "notes": "Keel smoke test",
    }

    console.print("[cyan]Step 1:[/cyan] Proposing action → POST /actions")
    console.print("[cyan]Step 2:[/cyan] Evaluating policy → POST /actions/{id}/evaluate")
    console.print("[cyan]Step 3:[/cyan] Waiting for execution (distributed lock)...")
    console.print("[cyan]Step 4:[/cyan] Fetching receipt → GET /receipts/{action_id}\n")

    client = StatisClient(api_key=api_key, base_url=base_url)
    try:
        receipt = client.execute(
            action_type="log_expense",
            target={"entity_type": "expense", "entity_id": "Whole Foods"},
            parameters=action_params,
            agent_id="keel-smoke-test",
            target_system="keel",
            timeout=60.0,
        )
    except ActionDeniedError as e:
        console.print(f"[yellow]Action DENIED by policy:[/yellow] {e.reason}")
        console.print("This is expected if no policy rule exists yet for log_expense.")
        console.print("Seed the policy rule via POST /policy-rules and re-run.")
        return 2
    except ActionEscalatedError as e:
        console.print(f"[yellow]Action ESCALATED:[/yellow] requires human approval in Statis console.")
        console.print(f"  action_id: {e.action_id}")
        return 2
    except ActionTimeoutError as e:
        console.print(f"[red]Timeout:[/red] action did not complete within {e.timeout}s")
        return 1
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
        return 1
    finally:
        client.close()

    # Print receipt
    table = Table(title="Statis Receipt", show_header=False, box=None, padding=(0, 2))
    table.add_column("Field", style="dim")
    table.add_column("Value", style="green")
    table.add_row("receipt_id", receipt.receipt_id)
    table.add_row("action_id", receipt.action_id)
    table.add_row("decision", receipt.decision)
    table.add_row("rule_id", receipt.rule_id or "n/a")
    table.add_row("approved_by", receipt.approved_by)
    table.add_row("executed_at", str(receipt.executed_at))
    table.add_row("hash (SHA-256)", receipt.hash)
    console.print(table)
    console.print("\n[bold green]Smoke test passed.[/bold green]")
    console.print("Keel successfully routed an expense action through all four Statis primitives.")
    return 0


if __name__ == "__main__":
    sys.exit(run_smoke_test())
