"""add last few columns to post table

Revision ID: a79a0ec3cfd1
Revises: 7265ae1a6466
Create Date: 2026-09-30 13:37:37.925445

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a79a0ec3cfd1'
down_revision: Union[str, Sequence[str], None] = '7265ae1a6466'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    #"""Upgrade schema."""
    op.add_column('posts',sa.Column('published',sa.Boolean(),nullable=False,server_default='True')),
    op.add_column('posts',sa.Column('created_at',sa.TIMESTAMP(timezone=True),nullable=False,server_default=sa.text('NOW()')))
    pass


def downgrade() -> None:
    #"""Downgrade schema."""
    op.drop_column('posts','published')
    op.drop_column('posts','created_at')
    pass
