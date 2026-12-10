from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from config.database import engine, get_db, Base
from models.project_model import ConstructionProject

from schemas.project_schema import (
    ConstructionProjectCreate,
    ConstructionProjectUpdate,
    ConstructionProjectResponse
)

from services import project_service


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Construction Project Management System")


# 1. Get All Projects
@app.get("/projects/", response_model=list[ConstructionProjectResponse])
def GetAllProjects(db: Session = Depends(get_db)):
    return project_service.GetAllProjects(db)


# 2. Get Projects Below 50%
@app.get("/projects/below-50/", response_model=list[ConstructionProjectResponse])
def GetProjectsBelow50(db: Session = Depends(get_db)):
    return project_service.GetProjectsBelow50(db)


# 3. Get Project By ID
@app.get("/projects/{projectId}", response_model=ConstructionProjectResponse)
def GetProjectById(projectId: int, db: Session = Depends(get_db)):

    project = project_service.GetProjectById(db, projectId)

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    return project


# 4. Add Project
@app.post("/projects/", response_model=ConstructionProjectResponse)
def AddProject(
    project: ConstructionProjectCreate,
    db: Session = Depends(get_db)
):
    return project_service.AddProject(db, project)


# 5. Delete Project
@app.delete("/projects/{projectId}")
def DeleteProject(projectId: int, db: Session = Depends(get_db)):

    project = project_service.DeleteProject(db, projectId)

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    return {"message": "Project deleted successfully"}


# 6. Update Project
@app.put("/projects/{projectId}", response_model=ConstructionProjectResponse)
def UpdateProject(
    projectId: int,
    project: ConstructionProjectUpdate,
    db: Session = Depends(get_db)
):

    updated_project = project_service.UpdateProject(
        db,
        projectId,
        project
    )

    if updated_project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    return updated_project