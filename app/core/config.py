"""Settings."""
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

    GITLAB_PAT: str  # Personal Access Token (PAT)


settings = Settings(_env_file=".env", _env_file_encoding="utf-8")
