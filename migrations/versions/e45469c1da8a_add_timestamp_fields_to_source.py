"""add timestamp fields to source

Revision ID: e45469c1da8a
Revises: 4984c629e5b4
Create Date: 2026-12-09 14:27:53.255643

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e45469c1da8a'
down_revision: Union[str, Sequence[str], None] = '4984c629e5b4'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Add nullable columns
    op.add_column('sources', sa.Column('created_at', sa.DateTime(), nullable=True))
    op.add_column('sources', sa.Column('updated_at', sa.DateTime(),  nullable=True))

    # Update existing records
    op.execute("""
        UPDATE sources
        SET created_at = CURRENT_TIMESTAMP,
            updated_at = CURRENT_TIMESTAMP
    """)

    # Add defaults + make columns non-nullable
    with op.batch_alter_table('sources') as batch_op:
        batch_op.alter_column(
            'created_at',
            existing_type=sa.DateTime(),
            nullable=False,
            server_default=sa.text('CURRENT_TIMESTAMP')
        )
        batch_op.alter_column(
            'updated_at',
            existing_type=sa.DateTime(),
            nullable=False,
            server_default=sa.text('CURRENT_TIMESTAMP')
        )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('sources', 'updated_at')
    op.drop_column('sources', 'created_at')
