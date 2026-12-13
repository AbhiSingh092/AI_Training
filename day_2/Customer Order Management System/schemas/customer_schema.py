from pydantic import BaseModel, Field, ConfigDict


class CustomerBase(BaseModel):

    customer_name: str = Field(min_length=2)

    description: str | None = None

    status: str = "Active"


class CustomerCreate(CustomerBase):
    pass


class CustomerUpdate(CustomerBase):
    pass


class CustomerResponse(CustomerBase):

    customer_id: int

    model_config = ConfigDict(from_attributes=True)