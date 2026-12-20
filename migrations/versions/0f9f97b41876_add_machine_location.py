
"""add machine location

Revision ID: 0f9f97b41876
Revises: 8352bde97fc2
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "0f9f97b41876"
down_revision: Union[str, Sequence[str], None] = "8352bde97fc2"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Change prediction status length
    op.alter_column(
        "predictions",
        "status",
        existing_type=sa.VARCHAR(length=50),
        type_=sa.String(length=30),
        existing_nullable=False,
    )

    # Create machine_id index
   

    # Replace old foreign key with CASCADE foreign key
    op.drop_constraint(
        "predictions_machine_id_fkey",
        "predictions",
        type_="foreignkey",
    )

    op.create_foreign_key(
        "predictions_machine_id_fkey",
        "predictions",
        "machines",
        ["machine_id"],
        ["id"],
        ondelete="CASCADE",
    )


def downgrade() -> None:
    # Restore original foreign key without CASCADE
    op.drop_constraint(
        "predictions_machine_id_fkey",
        "predictions",
        type_="foreignkey",
    )

    op.create_foreign_key(
        "predictions_machine_id_fkey",
        "predictions",
        "machines",
        ["machine_id"],
        ["id"],
    )

    

    # Restore original status length
    op.alter_column(
        "predictions",
        "status",
        existing_type=sa.String(length=30),
        type_=sa.VARCHAR(length=50),
        existing_nullable=False,
    )
