from sqlalchemy import Column, Integer, String, Float
from config.database import Base


class AstronautMission(Base):
    __tablename__ = "AstronautMissions"

    MissionId = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    AstronautName = Column(
        String(100),
        nullable=False
    )

    MissionName = Column(
        String(100),
        nullable=False
    )

    SpaceAgency = Column(
        String(100),
        nullable=False
    )

    MissionDuration = Column(
        Integer,
        nullable=False
    )

    MissionStatus = Column(
        String(20),
        nullable=False,
        default="Planned"
    )