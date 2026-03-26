from typing import Optional
from pydantic import BaseModel, Field


class StatisConfig(BaseModel):
    api_key: str = Field(description="Statis API key")
    base_url: str = Field(default="https://api.statis.dev")
    workspace_id: Optional[str] = None


class AlpacaConfig(BaseModel):
    api_key: str = ""
    secret_key: str = ""
    paper: bool = True


class PlaidConfig(BaseModel):
    client_id: str = ""
    secret: str = ""
    env: str = "sandbox"


class KeeConfig(BaseModel):
    statis: StatisConfig
    alpaca: AlpacaConfig = AlpacaConfig()
    plaid: PlaidConfig = PlaidConfig()
    anthropic_api_key: str = ""
    base_currency: str = "USD"
    default_budget_period: str = "monthly"
    agent_id: str = "keel-agent"
