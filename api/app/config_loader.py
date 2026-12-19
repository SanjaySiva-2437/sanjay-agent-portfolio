"""Loads and validates the YAML files in /config, so a typo fails at startup."""

from pathlib import Path
from typing import Annotated, Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.settings import CONFIG_DIR

AgentName = Literal[
    "conductor", "archivist", "codewright", "interpreter", "scout", "composer", "sentinel"
]
Tier = Literal["fast", "writer"]
Mode = Literal["dev", "free", "paid"]
RepoName = Annotated[str, Field(pattern=r"^[\w.-]+/[\w.-]+$")]


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Provider(StrictModel):
    base_url: str | None = None
    base_url_env: str | None = None
    api_key_env: str | None

    @model_validator(mode="after")
    def one_base_url(self) -> "Provider":
        if (self.base_url is None) == (self.base_url_env is None):
            raise ValueError("set exactly one of base_url and base_url_env")
        return self


class ModelChoice(StrictModel):
    provider: str
    model: str | None


class ModelsConfig(StrictModel):
    providers: dict[str, Provider]
    modes: dict[Mode, dict[Tier, list[ModelChoice]]]
    agents: dict[AgentName, Tier]

    @model_validator(mode="after")
    def complete_and_consistent(self) -> "ModelsConfig":
        if missing := set(AgentName.__args__) - self.agents.keys():
            raise ValueError(f"agents without a tier: {sorted(missing)}")
        if missing := set(Mode.__args__) - self.modes.keys():
            raise ValueError(f"missing modes: {sorted(missing)}")
        for mode, tiers in self.modes.items():
            for tier in Tier.__args__:
                if not tiers.get(tier):
                    raise ValueError(f"mode {mode!r} has no {tier!r} models")
            for choice in (choice for choices in tiers.values() for choice in choices):
                if choice.provider not in self.providers:
                    raise ValueError(f"mode {mode!r} uses unknown provider {choice.provider!r}")
        return self


class ReposConfig(StrictModel):
    repos: list[RepoName]


class VisitorLimits(StrictModel):
    requests_per_minute: int = Field(gt=0)
    requests_per_day: int = Field(gt=0)


class AgentLimits(StrictModel):
    max_steps_per_question: int = Field(gt=0)


class SpendLimits(StrictModel):
    monthly_cap_usd: float = Field(ge=0)


class LimitsConfig(StrictModel):
    visitor: VisitorLimits
    agents: AgentLimits
    spend: SpendLimits


class AppConfig(StrictModel):
    models: ModelsConfig
    repos: ReposConfig
    limits: LimitsConfig


def load_config(config_dir: Path = CONFIG_DIR) -> AppConfig:
    def read(name: str) -> object:
        return yaml.safe_load((config_dir / f"{name}.yaml").read_text(encoding="utf-8"))

    return AppConfig.model_validate({name: read(name) for name in AppConfig.model_fields})
