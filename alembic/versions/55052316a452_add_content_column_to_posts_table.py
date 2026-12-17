"""add content column to posts table

Revision ID: 55052316a452
Revises: 6ab1f1276510
Create Date: 2026-09-28 12:37:10.877121

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '55052316a452'
down_revision: Union[str, Sequence[str], None] = '6ab1f1276510'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    #"""Upgrade schema."""
    op.add_column('posts',sa.Column('content',sa.String(),nullable=False))
    pass


def downgrade() -> None:
    #"""Downgrade schema."""
    op.drop_column('posts','content')
    pass
