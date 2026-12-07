"""create profile documents table

Revision ID: 20261207_0002
Revises: 20260506_0001
Create Date: 2026-12-07
"""

from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa

revision: str = "20261207_0002"
down_revision: str | Sequence[str] | None = "20260506_0001"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "profile_documents",
        sa.Column("owner_key", sa.Text(), nullable=False),
        sa.Column("document", sa.JSON(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("owner_key"),
    )


def downgrade() -> None:
    op.drop_table("profile_documents")
