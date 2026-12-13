
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class DepartmentCreate(BaseModel):
    department_name: str = Field(min_length=2, max_length=100)
    description: Optional[str] = None
    status: str = "Active"


class DepartmentUpdate(BaseModel):
    department_name: Optional[str] = Field(default=None, min_length=2, max_length=100)
    description: Optional[str] = None
    status: Optional[str] = None


class DepartmentResponse(BaseModel):
    department_id: int
    department_name: str
    description: Optional[str]
    status: str

    model_config = ConfigDict(from_attributes=True)
