from pydantic import BaseModel, Field, ConfigDict
from decimal import Decimal

    
class EmployeeLeaveBase(BaseModel):

    EmployeeName: str = Field(min_length=2)

    LeaveType: str = Field(min_length=2)

    LeaveDays: int = Field(ge=1, le=30)

    Reason: str = Field(min_length=3)

    


class EmployeeLeaveCreate(EmployeeLeaveBase):

    pass


class EmployeeLeaveUpdate(EmployeeLeaveBase):

    pass


class EmployeeLeaveResponse(EmployeeLeaveBase):

    LeaveId: int

    model_config = ConfigDict(from_attributes=True)