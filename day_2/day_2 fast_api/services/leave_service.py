from sqlalchemy.orm import Session

from models.leave_model import EmployeeLeave


# 1. Get all leave requests

def GetAllLeaves(db: Session):

    return db.query(EmployeeLeave).all()


# 2. Get leave by ID

def GetLeaveById(db: Session, leaveId: int):

    return db.query(EmployeeLeave).filter(

        EmployeeLeave.LeaveId == leaveId

    ).first()


# 3. Add leave request

def AddLeave(db: Session, leave):

    new_leave = EmployeeLeave(**leave.model_dump())

    db.add(new_leave)

    db.commit()

    db.refresh(new_leave)

    return new_leave


# 4. Delete leave request

def DeleteLeave(db: Session, leaveId: int):

    leave = GetLeaveById(db, leaveId)

    if leave is None:

        return None

    db.delete(leave)

    db.commit()

    return leave


# 5. Update leave request

def UpdateLeave(db: Session, leaveId: int, leave):

    existing_leave = GetLeaveById(db, leaveId)

    if existing_leave is None:

        return None

    existing_leave.EmployeeName = leave.EmployeeName

    existing_leave.LeaveType = leave.LeaveType

    existing_leave.LeaveDays = leave.LeaveDays

    existing_leave.Reason = leave.Reason

    existing_leave.ApprovalStatus = leave.ApprovalStatus

    db.commit()

    db.refresh(existing_leave)

    return existing_leave


# 6. Get all pending leave requests

def GetPendingLeaves(db: Session):

    return db.query(EmployeeLeave).filter(

        EmployeeLeave.ApprovalStatus == "Pending"

    ).all()