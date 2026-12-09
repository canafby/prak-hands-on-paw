
"""tambah kolom deskripsi

Revision ID: b1cc7cd507e2
Revises: cc2f58453101
Create Date: 2026-12-09 19:58:10.856884
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b1cc7cd507e2'
down_revision: Union[str, Sequence[str], None] = 'cc2f58453101'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        'matkul',
        sa.Column('deskripsi', sa.String(length=255), nullable=True)
    )


def downgrade() -> None:
    op.drop_column('matkul', 'deskripsi')
