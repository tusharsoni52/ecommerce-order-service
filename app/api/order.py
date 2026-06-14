from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.order import OrderCreate, OrderResponse
from app.services.order_service import (
    create_order,
    get_orders_by_customer
)

router = APIRouter(
    prefix="/api/v1",
    tags=["Orders v1"]
)

@router.post(
    "/orders",
    response_model=OrderResponse
)
def add_order(
        order: OrderCreate,
        db: Session = Depends(get_db)
):
    return create_order(db, order)


@router.get(
    "/orders/{customer_id}",
    response_model=List[OrderResponse]
)
def get_customer_orders(
        customer_id: int,
        db: Session = Depends(get_db)
):
    return get_orders_by_customer(db, customer_id)