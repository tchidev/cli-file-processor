from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Order(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )

    order_id: int = Field(..., gt=0)
    customer_email: str = Field(min_length= 5, pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$')
    amount: float
    status: Literal["paid", "pending", "canceled"] 


