from sqlalchemy.orm import Session
from models.mission_model import AstronautMission


# 1. Get all missions
def GetAllMissions(db: Session):
    return db.query(AstronautMission).all()


# 2. Get mission by ID
def GetMissionById(db: Session, missionId: int):
    return db.query(AstronautMission).filter(
        AstronautMission.MissionId == missionId
    ).first()


# 3. Add mission
def AddMission(db: Session, mission):
    new_mission = AstronautMission(**mission.model_dump())

    db.add(new_mission)
    db.commit()
    db.refresh(new_mission)

    return new_mission


# 4. Delete mission
def DeleteMission(db: Session, missionId: int):
    mission = GetMissionById(db, missionId)

    if mission is None:
        return None

    db.delete(mission)
    db.commit()

    return mission


# 5. Update mission
def UpdateMission(db: Session, missionId: int, mission):
    existing_mission = GetMissionById(db, missionId)

    if existing_mission is None:
        return None

    existing_mission.AstronautName = mission.AstronautName
    existing_mission.MissionName = mission.MissionName
    existing_mission.SpaceAgency = mission.SpaceAgency
    existing_mission.MissionDuration = mission.MissionDuration
    existing_mission.MissionStatus = mission.MissionStatus

    db.commit()
    db.refresh(existing_mission)

    return existing_mission


# 6. Get all Active missions
def GetActiveMissions(db: Session):
    return db.query(AstronautMission).filter(
        AstronautMission.MissionStatus == "Active"
    ).all()