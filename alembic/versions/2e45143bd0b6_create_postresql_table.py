"""create PostreSQL table

Revision ID: 2e45143bd0b6
Revises:
Create Date: 2024-06-17 11:07:21.383518

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "2e45143bd0b6"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade the database."""
    op.create_table(
        "json_jobs",
        sa.Column("id", sa.Integer, primary_key=True, index=True),
        sa.Column("json", sa.JSON, nullable=False),
    )


def downgrade() -> None:
    """Downgrade the database."""
    op.drop_table("json_jobs")
