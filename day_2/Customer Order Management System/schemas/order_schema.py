from pydantic import BaseModel, Field, ConfigDict


class OrderBase(BaseModel):

    order_reference: str = Field(min_length=2)

    order_amount: float = Field(gt=0)

    payment_method: str

    customer_id: int

    status: str = "Active"


class OrderCreate(OrderBase):
    pass


class OrderUpdate(OrderBase):
    pass


class OrderResponse(OrderBase):

    order_id: int

    model_config = ConfigDict(from_attributes=True)