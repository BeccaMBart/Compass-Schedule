"""Add one active term and draft meetings.

Existing rooms, teachers, courses, and sections remain unchanged.
"""

from alembic import op
import sqlalchemy as sa


revision = "q2w8_001"
down_revision = "q2w7_003"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "term",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False),
        sa.CheckConstraint(
            "id = 1",
            name="ck_term_single_id",
        ),
        sa.CheckConstraint(
            "is_active = true",
            name="ck_term_active",
        ),
        sa.PrimaryKeyConstraint("id"),
    )

    term_table = sa.table(
        "term",
        sa.column("id", sa.Integer()),
        sa.column("name", sa.String()),
        sa.column("is_active", sa.Boolean()),
    )

    op.bulk_insert(
        term_table,
        [
            {
                "id": 1,
                "name": "2026-2027 School Year",
                "is_active": True,
            }
        ],
    )

    op.create_table(
        "meeting",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("term_id", sa.Integer(), nullable=False),
        sa.Column("section_id", sa.Integer(), nullable=False),
        sa.Column("room_id", sa.Integer(), nullable=False),
        sa.Column("weekday", sa.String(), nullable=False),
        sa.Column("period_id", sa.String(), nullable=False),
        sa.CheckConstraint(
            "weekday IN ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday')",
            name="ck_meeting_weekday",
        ),
        sa.CheckConstraint(
            "period_id IN ('P1', 'P2', 'P3')",
            name="ck_meeting_period",
        ),
        sa.ForeignKeyConstraint(
            ["term_id"],
            ["term.id"],
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["section_id"],
            ["section.id"],
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["room_id"],
            ["room.id"],
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "ix_meeting_term_id",
        "meeting",
        ["term_id"],
    )

    op.create_index(
        "ix_meeting_section_id",
        "meeting",
        ["section_id"],
    )

    op.create_index(
        "ix_meeting_room_id",
        "meeting",
        ["room_id"],
    )


def downgrade():
    op.drop_index(
        "ix_meeting_room_id",
        table_name="meeting",
    )

    op.drop_index(
        "ix_meeting_section_id",
        table_name="meeting",
    )

    op.drop_index(
        "ix_meeting_term_id",
        table_name="meeting",
    )

    op.drop_table("meeting")
    op.drop_table("term")