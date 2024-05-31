"""Models.

Fields are inferred from https://docs.gitlab.com/ee/user/project/integrations/webhook_events.html#pipeline-events."""

from .commit import Commit  # noqa
from .job import Job  # noqa
from .pipeline import Pipeline  # noqa
from .project import Project  # noqa
