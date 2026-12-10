from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from config.database import engine, get_db, Base
from models.mission_model import AstronautMission

from schemas.mission_schema import (
    AstronautMissionCreate,
    AstronautMissionUpdate,
    AstronautMissionResponse
)

from services import mission_service


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Astronaut Space Mission Management System")


# 1. Get All Missions
@app.get("/missions/", response_model=list[AstronautMissionResponse])
def GetAllMissions(db: Session = Depends(get_db)):
    return mission_service.GetAllMissions(db)


# 2. Get Active Missions
@app.get("/missions/active/", response_model=list[AstronautMissionResponse])
def GetActiveMissions(db: Session = Depends(get_db)):
    return mission_service.GetActiveMissions(db)


# 3. Get Mission By ID
@app.get("/missions/{missionId}", response_model=AstronautMissionResponse)
def GetMissionById(missionId: int, db: Session = Depends(get_db)):

    mission = mission_service.GetMissionById(db, missionId)

    if mission is None:
        raise HTTPException(
            status_code=404,
            detail="Mission not found"
        )

    return mission


# 4. Add Mission
@app.post("/missions/", response_model=AstronautMissionResponse)
def AddMission(
    mission: AstronautMissionCreate,
    db: Session = Depends(get_db)
):
    return mission_service.AddMission(db, mission)


# 5. Delete Mission
@app.delete("/missions/{missionId}")
def DeleteMission(missionId: int, db: Session = Depends(get_db)):

    mission = mission_service.DeleteMission(db, missionId)

    if mission is None:
        raise HTTPException(
            status_code=404,
            detail="Mission not found"
        )

    return {"message": "Mission deleted successfully"}


# 6. Update Mission
@app.put("/missions/{missionId}", response_model=AstronautMissionResponse)
def UpdateMission(
    missionId: int,
    mission: AstronautMissionUpdate,
    db: Session = Depends(get_db)
):

    updated_mission = mission_service.UpdateMission(
        db,
        missionId,
        mission
    )

    if updated_mission is None:
        raise HTTPException(
            status_code=404,
            detail="Mission not found"
        )

    return updated_mission