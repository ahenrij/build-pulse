"""Models.

Fields are inferred from https://docs.gitlab.com/ee/user/project/integrations/webhook_events.html#pipeline-events.
"""

from .job import Job  # noqa
from .project import Project  # noqa
from .ai_model import AI_model as AIModel  # noqa
