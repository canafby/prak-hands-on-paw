
from alembic import op
import sqlalchemy as sa

revision = '0a048358ed13'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        'kategori',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('nama', sa.String(length=100), nullable=False, unique=True)
    )

    op.create_table(
        'item',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('judul', sa.String(length=150), nullable=False),
        sa.Column('kodeAlat', sa.String(length=30), nullable=False, unique=True),
        sa.Column('jumlah', sa.Integer(), nullable=False),
        sa.Column('kondisi', sa.String(length=50), nullable=False),
        sa.Column('kategori_id', sa.Integer(), sa.ForeignKey('kategori.id'), nullable=False)
    )


def downgrade() -> None:
    op.drop_table('item')
    op.drop_table('kategori')
