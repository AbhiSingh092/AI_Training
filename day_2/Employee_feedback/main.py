from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from config.database import engine, get_db, Base
from models.feedback_model import EmployeeFeedback

from schemas.feedback_schema import (
    EmployeeFeedbackCreate,
    EmployeeFeedbackUpdate,
    EmployeeFeedbackResponse
)

from services import feedback_service


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Employee Feedback Management System")


# 1. Get All Feedback
@app.get("/feedback", response_model=list[EmployeeFeedbackResponse])
def GetAllFeedback(db: Session = Depends(get_db)):
    return feedback_service.GetAllFeedback(db)


# 2. Get Feedback By Department
@app.get("/feedback/department/{department}", response_model=list[EmployeeFeedbackResponse])
def GetFeedbackByDepartment(
    department: str,
    db: Session = Depends(get_db)
):
    return feedback_service.GetFeedbackByDepartment(db, department)


# 3. Get Feedback By ID
@app.get("/feedback/{feedbackId}", response_model=EmployeeFeedbackResponse)
def GetFeedbackById(
    feedbackId: int,
    db: Session = Depends(get_db)
):
    feedback = feedback_service.GetFeedbackById(db, feedbackId)

    if feedback is None:
        raise HTTPException(
            status_code=404,
            detail="Feedback not found"
        )

    return feedback


# 4. Add Feedback
@app.post("/feedback", response_model=EmployeeFeedbackResponse)
def AddFeedback(
    feedback: EmployeeFeedbackCreate,
    db: Session = Depends(get_db)
):
    return feedback_service.AddFeedback(db, feedback)


# 5. Delete Feedback
@app.delete("/feedback/{feedbackId}")
def DeleteFeedback(
    feedbackId: int,
    db: Session = Depends(get_db)
):
    feedback = feedback_service.DeleteFeedback(db, feedbackId)

    if feedback is None:
        raise HTTPException(
            status_code=404,
            detail="Feedback not found"
        )

    return {"message": "Feedback deleted successfully"}


# 6. Update Feedback
@app.put("/feedback/{feedbackId}", response_model=EmployeeFeedbackResponse)
def UpdateFeedback(
    feedbackId: int,
    feedback: EmployeeFeedbackUpdate,
    db: Session = Depends(get_db)
):
    updated_feedback = feedback_service.UpdateFeedback(
        db,
        feedbackId,
        feedback
    )

    if updated_feedback is None:
        raise HTTPException(
            status_code=404,
            detail="Feedback not found"
        )

    return updated_feedback