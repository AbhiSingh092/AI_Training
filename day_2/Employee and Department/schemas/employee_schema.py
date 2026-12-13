
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class EmployeeCreate(BaseModel):
    employee_name: str = Field(min_length=2, max_length=150)
    salary: float = Field(gt=0)
    city: str = Field(min_length=1, max_length=100)
    department_id: int
    status: str = "Active"


class EmployeeUpdate(BaseModel):
    employee_name: Optional[str] = Field(default=None, min_length=2, max_length=150)
    salary: Optional[float] = Field(default=None, gt=0)
    city: Optional[str] = Field(default=None, min_length=1, max_length=100)
    department_id: Optional[int] = None
    status: Optional[str] = None


class EmployeeResponse(BaseModel):
    employee_id: int
    employee_name: str
    salary: float
    city: str
    department_id: int
    status: str

    model_config = ConfigDict(from_attributes=True)
