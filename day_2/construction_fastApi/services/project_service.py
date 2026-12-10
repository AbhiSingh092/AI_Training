from sqlalchemy.orm import Session
from models.project_model import ConstructionProject


# 1. Get all projects
def GetAllProjects(db: Session):
    return db.query(ConstructionProject).all()


# 2. Get project by ID
def GetProjectById(db: Session, projectId: int):
    return db.query(ConstructionProject).filter(
        ConstructionProject.ProjectId == projectId
    ).first()


# 3. Add project
def AddProject(db: Session, project):
    new_project = ConstructionProject(**project.model_dump())

    db.add(new_project)
    db.commit()
    db.refresh(new_project)

    return new_project


# 4. Delete project
def DeleteProject(db: Session, projectId: int):
    project = GetProjectById(db, projectId)

    if project is None:
        return None

    db.delete(project)
    db.commit()

    return project


# 5. Update project
def UpdateProject(db: Session, projectId: int, project):
    existing_project = GetProjectById(db, projectId)

    if existing_project is None:
        return None

    existing_project.ProjectName = project.ProjectName
    existing_project.Location = project.Location
    existing_project.Budget = project.Budget
    existing_project.CompletionPercentage = project.CompletionPercentage
    existing_project.ProjectStatus = project.ProjectStatus

    db.commit()
    db.refresh(existing_project)

    return existing_project


# 6. Get projects below 50% completion
def GetProjectsBelow50(db: Session):
    return db.query(ConstructionProject).filter(
        ConstructionProject.CompletionPercentage < 50
    ).all()