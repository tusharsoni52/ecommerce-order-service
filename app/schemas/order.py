from pydantic import BaseModel


class OrderCreate(BaseModel):
    customer_id: int
    total_amount: float
    status: str


class OrderResponse(BaseModel):
    id: int
    customer_id: int
    total_amount: float
    status: str

    class Config:
        from_attributes = True