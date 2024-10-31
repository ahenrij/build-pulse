"""Settings."""

from typing import Optional
from pydantic import ConfigDict
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application Settings from .env file.

    Args:
        BaseSettings (pydantic.BaseSettings): Base settings to override

    Raises
        ValueError: if something is wrong with .env file
    """

    model_config = ConfigDict(extra="allow")

    API_V1_STR: str = "/api/v1"

    PROJECT_NAME: str

    GITLAB_API_BASE_URL: str = "https://gitlab.com/api/v4"

    X_GITLAB_TOKEN: str

    GITLAB_BASE_URL: str

    GITLAB_PAT: str  # Personal Access Token (PAT)

    GITLAB_PROJECTS: list[int]

    GITLAB_MAX_HISTORICAL_BUILDS: Optional[int] = None

    DATA_REFRESH_INTERVAL: Optional[int] = None

    POSTGRES_URL: str

    MESSAGE_QUEUE_HOST: str

    MESSAGE_QUEUE_PORT: int

    RABBITMQ_DEFAULT_USER: str

    RABBITMQ_DEFAULT_PASS: str


settings = Settings(_env_file=".env", _env_file_encoding="utf-8")
