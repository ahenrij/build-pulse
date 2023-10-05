"""Settings."""
from pydantic import BaseSettings


class Settings(BaseSettings):
    """Application Settings from .env file.

    Args:
        BaseSettings (pydantic.BaseSettings): Base settings to override

    Raises
        ValueError: if something is wrong with .env file
    """

    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str
    LOGSTASH_URI: str
    STORAGE: str

    GITLAB_API_BASE_URL: str = "https://gitlab.com/api/v4/projects/"
    GITLAB_PAT: str # Personal Access Token (PAT)
    GITLAB_REPO_URL: str
    X_GITLAB_TOKEN: str

    class Config:
        """Settings configs."""

        case_sensitive = True
        env_file = ".env"


settings = Settings()
