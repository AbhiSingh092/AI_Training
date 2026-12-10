from sqlalchemy import Column, Integer, String, Float
from config.database import Base


class ConstructionProject(Base):
    __tablename__ = "ConstructionProjects"

    ProjectId = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    ProjectName = Column(
        String(100),
        nullable=False
    )

    Location = Column(
        String(100),
        nullable=False
    )

    Budget = Column(
        Float,
        nullable=False
    )

    CompletionPercentage = Column(
        Float,
        nullable=False,
        default=0
    )

    ProjectStatus = Column(
        String(30),
        nullable=False,
        default="Ongoing"
    )