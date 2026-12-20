"""analysis service accepts_uploads

Revision ID: f3a7c1e9b2d4
Revises: d5a2008c9117
Create Date: 2026-12-20 12:00:00.000000

"""

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision = "f3a7c1e9b2d4"
down_revision = "d5a2008c9117"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "analysis_services",
        sa.Column(
            "accepts_uploads",
            sa.Boolean(),
            nullable=False,
            server_default=sa.false(),
        ),
    )
    # upload_only services already accepted uploads; keep them doing so.
    op.execute(
        "UPDATE analysis_services SET accepts_uploads = true WHERE upload_only IS TRUE"
    )


def downgrade():
    op.drop_column("analysis_services", "accepts_uploads")
