from sqlalchemy import Column, Integer, String
from config.database import Base


class EmployeeFeedback(Base):
    __tablename__ = "EmployeeFeedback"

    feedback_id = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    employee_name = Column(
        String(100),
        nullable=False
    )

    department = Column(
        String(100),
        nullable=False
    )

    feedback_category = Column(
        String(100),
        nullable=False
    )

    rating = Column(
        Integer,
        nullable=False
    )

    comments = Column(
        String(255),
        nullable=False
    )