from sqlalchemy.orm import Session
from models.feedback_model import EmployeeFeedback


# 1. Get all feedback
def GetAllFeedback(db: Session):
    return db.query(EmployeeFeedback).all()


# 2. Get feedback by ID
def GetFeedbackById(db: Session, feedbackId: int):
    return db.query(EmployeeFeedback).filter(
        EmployeeFeedback.feedback_id == feedbackId
    ).first()


# 3. Add feedback
def AddFeedback(db: Session, feedback):
    new_feedback = EmployeeFeedback(**feedback.model_dump())

    db.add(new_feedback)
    db.commit()
    db.refresh(new_feedback)

    return new_feedback


# 4. Delete feedback
def DeleteFeedback(db: Session, feedbackId: int):
    feedback = GetFeedbackById(db, feedbackId)

    if feedback is None:
        return None

    db.delete(feedback)
    db.commit()

    return feedback


# 5. Update feedback
def UpdateFeedback(db: Session, feedbackId: int, feedback):
    existing_feedback = GetFeedbackById(db, feedbackId)

    if existing_feedback is None:
        return None

    existing_feedback.rating = feedback.rating
    existing_feedback.comments = feedback.comments

    db.commit()
    db.refresh(existing_feedback)

    return existing_feedback


# 6. Get feedback by department
def GetFeedbackByDepartment(db: Session, department: str):
    return db.query(EmployeeFeedback).filter(
        EmployeeFeedback.department == department
    ).all()