
"""initial database migration

Revision ID: ea7d93523179
Revises:
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# Revision identifiers
revision: str = "ea7d93523179"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    # Create machines table
    op.create_table(
        "machines",

        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("machine_type", sa.String(length=1), nullable=False),
        sa.Column("location", sa.String(length=100), nullable=True),

        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "ix_machines_id",
        "machines",
        ["id"],
        unique=False,
    )

    # Create predictions table
    op.create_table(
        "predictions",

        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("machine_id", sa.Integer(), nullable=False),
        sa.Column("prediction", sa.Integer(), nullable=False),
        sa.Column("failure_probability", sa.Float(), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False),

        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),

        sa.ForeignKeyConstraint(
            ["machine_id"],
            ["machines.id"],
            ondelete="CASCADE",
        ),

        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "ix_predictions_id",
        "predictions",
        ["id"],
        unique=False,
    )

    op.create_index(
        "ix_predictions_machine_id",
        "predictions",
        ["machine_id"],
        unique=False,
    )


def downgrade() -> None:

    op.drop_index(
        "ix_predictions_machine_id",
        table_name="predictions",
    )

    op.drop_index(
        "ix_predictions_id",
        table_name="predictions",
    )

    op.drop_table("predictions")

    op.drop_index(
        "ix_machines_id",
        table_name="machines",
    )

    op.drop_table("machines")
