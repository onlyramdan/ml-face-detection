"""create_facetable with UUID and audit columns

Revision ID: af1515330169
Revises: 6e3751b17ed1
Create Date: 2025-08-01 10:52:41.091129
"""
from alembic import op
import sqlalchemy as sa

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

# revision identifiers
revision = 'af1515330169'
down_revision = None
branch_labels = None
depends_on = None

def upgrade() -> None:
    op.create_table(
        'face',
        sa.Column('id', sa.UUID(), server_default=sa.text('public.uuid_generate_v4()'), primary_key=True),
        sa.Column('name', sa.String(100), nullable=False),
        sa.Column('employee_id', sa.UUID(), server_default=sa.text('public.uuid_generate_v4()'),nullable=False, unique=True),
        sa.Column('embedding', sa.LargeBinary(), nullable=False, index=True),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.text('now()')),
        sa.Column('updated_at', sa.DateTime(), nullable=True, onupdate=sa.text('now()')),
        sa.Column('created_by', sa.String(100), nullable=True, default=sa.text('admin')),
        sa.Column('updated_by', sa.String(100), nullable=True, default=sa.text('admin')),
        sa.Column('deleted_at', sa.DateTime(), nullable=True),
    )
def downgrade() -> None:
    op.drop_table('face')