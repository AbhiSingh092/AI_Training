from sqlalchemy import Column, Integer, String

from config.database import Base


class EmployeeLeave(Base):

    __tablename__ = "EmployeeLeaves"

    LeaveId = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    EmployeeName = Column(
        String(100),
        nullable=False
    )

    LeaveType = Column(
        String(50),
        nullable=False
    )

    LeaveDays = Column(
        Integer,
        nullable=False
    )

    Reason = Column(
        String(255),
        nullable=False
    )

    ApprovalStatus = Column(
        String(20),
        nullable=False,
        default="Pending"
    )