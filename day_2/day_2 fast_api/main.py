
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from config.database import engine, get_db, Base
from models.leave_model import EmployeeLeave

from schemas.leave_schema import (
    EmployeeLeaveCreate,
    EmployeeLeaveUpdate,
    EmployeeLeaveResponse
)

from services import leave_service


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Employee Leave Policy Management System")


# 1. Get All Leaves

@app.get("/leaves/", response_model=list[EmployeeLeaveResponse])
def GetAllLeaves(db: Session = Depends(get_db)):

    return leave_service.GetAllLeaves(db)


# 2. Get Leave By ID

@app.get("/leaves/{leaveId}", response_model=EmployeeLeaveResponse)
def GetLeaveById(leaveId: int, db: Session = Depends(get_db)):

    leave = leave_service.GetLeaveById(db, leaveId)

    if leave is None:
        raise HTTPException(
            status_code=404,
            detail="Leave not found"
        )

    return leave


# 3. Add Leave

@app.post("/leaves/", response_model=EmployeeLeaveResponse)
def AddLeave(leave: EmployeeLeaveCreate, db: Session = Depends(get_db)):

    return leave_service.AddLeave(db, leave)


# 4. Delete Leave

@app.delete("/leaves/{leaveId}")
def DeleteLeave(leaveId: int, db: Session = Depends(get_db)):

    leave = leave_service.DeleteLeave(db, leaveId)

    if leave is None:
        raise HTTPException(
            status_code=404,
            detail="Leave not found"
        )

    return {"message": "Leave deleted successfully"}


# 5. Update Leave

@app.put("/leaves/{leaveId}", response_model=EmployeeLeaveResponse)
def UpdateLeave(
    leaveId: int,
    leave: EmployeeLeaveUpdate,
    db: Session = Depends(get_db)
):

    updated_leave = leave_service.UpdateLeave(db, leaveId, leave)

    if updated_leave is None:
        raise HTTPException(
            status_code=404,
            detail="Leave not found"
        )

    return updated_leave


# 6. Get Pending Leaves

@app.get("/leaves/pending/", response_model=list[EmployeeLeaveResponse])
def GetPendingLeaves(db: Session = Depends(get_db)):

    return leave_service.GetPendingLeaves(db)
