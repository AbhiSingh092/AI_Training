from pydantic import BaseModel, Field, ConfigDict


class EmployeeFeedbackBase(BaseModel):

    employee_name: str = Field(min_length=2)

    department: str = Field(min_length=2)

    feedback_category: str = Field(min_length=2)

    rating: int = Field(ge=1, le=5)

    comments: str = Field(min_length=3)


class EmployeeFeedbackCreate(EmployeeFeedbackBase):
    pass


class EmployeeFeedbackUpdate(BaseModel):

    rating: int = Field(ge=1, le=5)

    comments: str = Field(min_length=3)


class EmployeeFeedbackResponse(EmployeeFeedbackBase):

    feedback_id: int

    model_config = ConfigDict(from_attributes=True)