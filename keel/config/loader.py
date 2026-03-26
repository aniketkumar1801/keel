"""Load Keel config from ~/.keel/config.yaml with env var fallback."""
from __future__ import annotations

import os
from pathlib import Path
from typing import Optional

import yaml
from dotenv import load_dotenv

from .schema import AlpacaConfig, KeeConfig, PlaidConfig, StatisConfig

load_dotenv()

_DEFAULT_CONFIG_PATH = Path.home() / ".keel" / "config.yaml"


def load_config(path: Optional[Path] = None) -> KeeConfig:
    """Load config from YAML file, falling back to environment variables."""
    config_path = path or _DEFAULT_CONFIG_PATH
    raw: dict = {}

    if config_path.exists():
        with open(config_path) as f:
            raw = yaml.safe_load(f) or {}

    statis_raw = raw.get("statis", {})
    statis = StatisConfig(
        api_key=statis_raw.get("api_key") or os.environ.get("STATIS_API_KEY", ""),
        base_url=statis_raw.get("base_url") or os.environ.get("STATIS_BASE_URL", "https://api.statis.dev"),
        workspace_id=statis_raw.get("workspace_id") or os.environ.get("STATIS_WORKSPACE_ID"),
    )

    if not statis.api_key:
        raise ValueError(
            "STATIS_API_KEY is required. Set it in ~/.keel/config.yaml or as an env var."
        )

    alpaca_raw = raw.get("alpaca", {})
    alpaca = AlpacaConfig(
        api_key=alpaca_raw.get("api_key") or os.environ.get("ALPACA_API_KEY", ""),
        secret_key=alpaca_raw.get("secret_key") or os.environ.get("ALPACA_SECRET_KEY", ""),
        paper=alpaca_raw.get("paper", os.environ.get("ALPACA_PAPER", "true").lower() == "true"),
    )

    plaid_raw = raw.get("plaid", {})
    plaid = PlaidConfig(
        client_id=plaid_raw.get("client_id") or os.environ.get("PLAID_CLIENT_ID", ""),
        secret=plaid_raw.get("secret") or os.environ.get("PLAID_SECRET", ""),
        env=plaid_raw.get("env") or os.environ.get("PLAID_ENV", "sandbox"),
    )

    return KeeConfig(
        statis=statis,
        alpaca=alpaca,
        plaid=plaid,
        anthropic_api_key=raw.get("anthropic_api_key") or os.environ.get("ANTHROPIC_API_KEY", ""),
        base_currency=raw.get("base_currency", "USD"),
        default_budget_period=raw.get("default_budget_period", "monthly"),
        agent_id=raw.get("agent_id", "keel-agent"),
    )
