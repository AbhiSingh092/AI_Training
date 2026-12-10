from pydantic import BaseModel, Field, ConfigDict
from typing import Literal


class ConstructionProjectBase(BaseModel):

    ProjectName: str = Field(min_length=2)

    Location: str = Field(min_length=2)

    Budget: float = Field(gt=0)

    CompletionPercentage: float = Field(ge=0, le=100)

    ProjectStatus: Literal["Ongoing", "Completed", "On Hold"] = "Ongoing"


class ConstructionProjectCreate(ConstructionProjectBase):
    pass


class ConstructionProjectUpdate(ConstructionProjectBase):
    pass


class ConstructionProjectResponse(ConstructionProjectBase):

    ProjectId: int

    model_config = ConfigDict(from_attributes=True)