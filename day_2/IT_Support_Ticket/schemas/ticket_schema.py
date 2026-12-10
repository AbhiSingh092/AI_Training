from pydantic import BaseModel, Field, ConfigDict
from typing import Literal


class SupportTicketBase(BaseModel):

    EmployeeName: str = Field(min_length=2)

    IssueTitle: str = Field(min_length=3)

    IssueDescription: str = Field(min_length=5)

    Priority: Literal["Low", "Medium", "High"]

    Status: Literal["Open", "In Progress", "Resolved"] = "Open"


class SupportTicketCreate(SupportTicketBase):
    pass


class SupportTicketUpdate(SupportTicketBase):
    pass


class SupportTicketResponse(SupportTicketBase):

    TicketId: int

    model_config = ConfigDict(from_attributes=True)