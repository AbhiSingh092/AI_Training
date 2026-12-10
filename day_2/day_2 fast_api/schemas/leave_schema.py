from pydantic import BaseModel, Field, ConfigDict
from typing import Literal


class EmployeeLeaveBase(BaseModel):

    EmployeeName: str = Field(min_length=2)

    LeaveType: str = Field(min_length=2)

    LeaveDays: int = Field(ge=1, le=30)

    Reason: str = Field(min_length=3)

    ApprovalStatus: Literal["Pending", "Approved", "Rejected"] = "Pending"


class EmployeeLeaveCreate(EmployeeLeaveBase):

    pass


class EmployeeLeaveUpdate(EmployeeLeaveBase):

    pass


class EmployeeLeaveResponse(EmployeeLeaveBase):

    LeaveId: int

    model_config = ConfigDict(from_attributes=True)