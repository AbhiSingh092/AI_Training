from pydantic import BaseModel, Field, ConfigDict
from typing import Literal


class AstronautMissionBase(BaseModel):

    AstronautName: str = Field(min_length=2)

    MissionName: str = Field(min_length=2)

    SpaceAgency: str = Field(min_length=2)

    MissionDuration: int = Field(gt=0)

    MissionStatus: Literal["Planned", "Active", "Completed"] = "Planned"


class AstronautMissionCreate(AstronautMissionBase):
    pass


class AstronautMissionUpdate(AstronautMissionBase):
    pass


class AstronautMissionResponse(AstronautMissionBase):

    MissionId: int

    model_config = ConfigDict(from_attributes=True)