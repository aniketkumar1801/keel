"""Base Statis integration layer for CrewAI tools.

Every Keel agent action routes through this class:
  propose → evaluate → wait for execution → return receipt

The Statis SDK's execute() method handles the full flow including polling.
"""
from __future__ import annotations

import os
from typing import Any, Optional, Type

from crewai.tools import BaseTool
from pydantic import BaseModel
from statis import ActionDeniedError, ActionEscalatedError, ActionTimeoutError, StatisClient


class StatisActionTool(BaseTool):
    """Base class for all Keel tools that route actions through Statis.

    Subclasses override name, description, args_schema, and _build_action_params().
    """

    name: str = "statis_action"
    description: str = "Execute a governed action through Statis."
    agent_id: str = "keel-agent"
    target_system: str = "keel"

    def _get_client(self) -> StatisClient:
        return StatisClient(
            api_key=os.environ.get("STATIS_API_KEY", ""),
            base_url=os.environ.get("STATIS_BASE_URL", "https://api.statis.dev"),
        )

    def _build_action_params(self, **kwargs: Any) -> tuple[str, dict[str, str], dict[str, Any]]:
        """Return (action_type, target_entity, parameters). Override in subclasses."""
        raise NotImplementedError

    def _run(self, **kwargs: Any) -> str:
        action_type, target, params = self._build_action_params(**kwargs)
        client = self._get_client()
        try:
            receipt = client.execute(
                action_type=action_type,
                target=target,
                parameters=params,
                agent_id=self.agent_id,
                target_system=self.target_system,
                timeout=60.0,
            )
            return (
                f"Action completed.\n"
                f"  receipt_id:  {receipt.receipt_id}\n"
                f"  action_id:   {receipt.action_id}\n"
                f"  decision:    {receipt.decision}\n"
                f"  executed_at: {receipt.executed_at}\n"
                f"  hash:        {receipt.hash}"
            )
        except ActionDeniedError as e:
            return (
                f"Action blocked by policy.\n"
                f"  reason:    {e.reason}\n"
                f"  receipt:   {e.receipt.receipt_id if e.receipt else 'n/a'}"
            )
        except ActionEscalatedError as e:
            return (
                f"Action requires human approval. Check the Statis console.\n"
                f"  action_id: {e.action_id}"
            )
        except ActionTimeoutError as e:
            return f"Action timed out after {e.timeout}s. action_id: {e.action_id}"
        finally:
            client.close()
