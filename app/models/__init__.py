"""Models.

Fields are inferred from https://docs.gitlab.com/ee/user/project/integrations/webhook_events.html#pipeline-events.
"""

from .job import Job  # noqa
from .project import Project  # noqa
from .ai_model import AIModel  # noqa
from .agent_trace import AgentTrace  # noqa
from .pipeline import Pipeline  # noqa
