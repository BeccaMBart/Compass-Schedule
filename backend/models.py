from sqlmodel import Field, SQLModel
from sqlalchemy import CheckConstraint


class Room(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    capacity: int


class Teacher(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    display_name: str


class Course(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str


class Section(SQLModel, table=True):
    __table_args__ = (
        CheckConstraint("seat_limit > 0", name="ck_section_seat_limit_positive"),
    )

    id: int | None = Field(default=None, primary_key=True)
    label: str
    course_id: int = Field(foreign_key="course.id", ondelete="RESTRICT", index=True)
    teacher_id: int = Field(foreign_key="teacher.id", ondelete="RESTRICT", index=True)
    seat_limit: int


class Term(SQLModel, table=True):
    __table_args__ = (
        CheckConstraint("id = 1", name="ck_term_single_id"),
        CheckConstraint("is_active = true", name="ck_term_active"),
    )

    id: int | None = Field(default=None, primary_key=True)
    name: str
    is_active: bool = True


class Meeting(SQLModel, table=True):
    __table_args__ = (
        CheckConstraint(
            "weekday IN ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday')",
            name="ck_meeting_weekday",
        ),
        CheckConstraint(
            "period_id IN ('P1', 'P2', 'P3')",
            name="ck_meeting_period",
        ),
    )

    id: int | None = Field(default=None, primary_key=True)
    term_id: int = Field(foreign_key="term.id", ondelete="RESTRICT", index=True)
    section_id: int = Field(foreign_key="section.id", ondelete="RESTRICT", index=True)
    room_id: int = Field(foreign_key="room.id", ondelete="RESTRICT", index=True)
    weekday: str
    period_id: str