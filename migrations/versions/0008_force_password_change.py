"""Exige cambiar la contraseña provisional en el primer acceso."""

from alembic import op
import sqlalchemy as sa

revision = "0008_force_password_change"
down_revision = "0007_admin_role"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column("users", sa.Column("must_change_password", sa.Boolean(), nullable=False, server_default=sa.text("0")))


def downgrade():
    op.drop_column("users", "must_change_password")
