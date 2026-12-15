"""Create initial SkillGraph schema."""
from alembic import op
import sqlalchemy as sa
revision = "0001_initial_schema"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table("users", sa.Column("id", sa.Integer, primary_key=True), sa.Column("email", sa.String(255), nullable=False, unique=True), sa.Column("full_name", sa.String(160), nullable=False), sa.Column("password_hash", sa.String(255), nullable=False), sa.Column("is_active", sa.Boolean, nullable=False, server_default=sa.true()), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False))
    op.create_index("ix_users_email", "users", ["email"])
    op.create_table("skills", sa.Column("id", sa.Integer, primary_key=True), sa.Column("name", sa.String(120), nullable=False), sa.Column("slug", sa.String(140), nullable=False, unique=True), sa.Column("category", sa.String(40), nullable=False), sa.Column("description", sa.Text, nullable=False), sa.Column("parent_id", sa.Integer, sa.ForeignKey("skills.id")))
    op.create_table("user_skills", sa.Column("id", sa.Integer, primary_key=True), sa.Column("user_id", sa.Integer, sa.ForeignKey("users.id"), nullable=False), sa.Column("skill_id", sa.Integer, sa.ForeignKey("skills.id"), nullable=False), sa.Column("proficiency", sa.Float, nullable=False), sa.Column("verified", sa.Boolean, nullable=False))
    op.create_table("intelligence_records", sa.Column("id", sa.Integer, primary_key=True), sa.Column("owner_id", sa.String(64), nullable=False), sa.Column("kind", sa.String(40), nullable=False), sa.Column("payload", sa.JSON, nullable=False), sa.Column("score", sa.Float), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False))

def downgrade():
    op.drop_table("intelligence_records")
    op.drop_table("user_skills")
    op.drop_table("skills")
    op.drop_index("ix_users_email", table_name="users")
    op.drop_table("users")
