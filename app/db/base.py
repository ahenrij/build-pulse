"""Models entry point."""

# Import all the models, so that Base has them before being
# imported by Alembic
from app.db.base_class import Base  # noqa
from app.models.job import Job  # noqa
from app.models.agent_trace import AgentTrace  # noqa
from app.models.ai_model import AIModel  # noqa
from app.models.project import Project  # noqa
from app.models.pipeline import Pipeline  # noqa
