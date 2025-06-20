"""update flaky hat to enum

Revision ID: 4ed9b46d85c1
Revises: 8a4713babc5e
Create Date: 2025-06-11 11:35:54.916932

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "4ed9b46d85c1"
down_revision: Union[str, None] = "8a4713babc5e"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    bind = op.get_bind()

    flaky_hat_enum = sa.Enum(
        "NOT_PREDICTED",
        "PREDICTED_FLAKY",
        "PREDICTED_REGULAR",
        "UNPREDICTABLE",
        name="flakyhatenum",
    )
    flaky_hat_enum.create(bind, checkfirst=True)

    op.execute(
        """
        ALTER TABLE job
          ALTER COLUMN flaky_hat DROP DEFAULT;
    """
    )

    op.execute(
        """
        ALTER TABLE job
          ALTER COLUMN flaky_hat TYPE flakyhatenum
            USING 'NOT_PREDICTED'::flakyhatenum
        """
    )

    op.alter_column(
        "job",
        "flaky_hat",
        existing_type=flaky_hat_enum,
        nullable=False,
        server_default="NOT_PREDICTED",
    )

    op.execute("UPDATE job SET flaky_hat = 'NOT_PREDICTED';")


def downgrade() -> None:
    bind = op.get_bind()

    op.execute(
        """
        ALTER TABLE job
          ALTER COLUMN flaky_hat DROP DEFAULT;
    """
    )

    op.execute(
        """
        ALTER TABLE job
          ALTER COLUMN flaky_hat
          TYPE BOOLEAN
          USING CASE flaky_hat
                   WHEN 'NOT_PREDICTED' THEN FALSE
                   ELSE TRUE
                 END;
    """
    )

    op.alter_column(
        "job",
        "flaky_hat",
        existing_type=sa.BOOLEAN(),
        nullable=False,
        server_default=sa.text("FALSE"),
    )

    op.execute("DROP TYPE IF EXISTS flakyhatenum;")
