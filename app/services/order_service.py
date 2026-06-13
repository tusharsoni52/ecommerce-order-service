from sqlalchemy.orm import Session

from app.models.order import Order
from app.schemas.order import OrderCreate


def create_order(db: Session, order: OrderCreate):
    db_order = Order(
        customer_id=order.customer_id,
        total_amount=order.total_amount,
        status=order.status
    )

    db.add(db_order)
    db.commit()
    db.refresh(db_order)

    return db_order


def get_orders_by_customer(db: Session, customer_id: int):
    return (
        db.query(Order)
        .filter(Order.customer_id == customer_id)
        .all()
    )