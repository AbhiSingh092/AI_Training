from sqlalchemy import Column, Integer, String
from config.database import Base


class SupportTicket(Base):
    __tablename__ = "SupportTickets"

    TicketId = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    EmployeeName = Column(
        String(100),
        nullable=False
    )

    IssueTitle = Column(
        String(150),
        nullable=False
    )

    IssueDescription = Column(
        String(255),
        nullable=False
    )

    Priority = Column(
        String(20),
        nullable=False
    )

    Status = Column(
        String(30),
        nullable=False,
        default="Open"
    )