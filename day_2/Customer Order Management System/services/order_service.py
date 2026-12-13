from sqlalchemy.orm import Session
from fastapi import HTTPException
from models.order_model import Order
from models.customer_model import Customer


def add_order(db: Session, data):

    customer = db.query(Customer).filter(
        Customer.customer_id == data.customer_id
    ).first()

    if not customer:
        raise HTTPException(404, "Customer not found")

    if customer.status != "Active":
        raise HTTPException(400, "Customer is inactive")

    if data.payment_method not in ["Card", "UPI"]:
        raise HTTPException(400, "Invalid payment method")

    if data.status not in ["Active", "Inactive"]:
        raise HTTPException(400, "Invalid status")

    order = Order(**data.model_dump())

    db.add(order)
    db.commit()
    db.refresh(order)

    return order


def get_orders(db: Session):

    return db.query(Order).all()


def get_order(db: Session, order_id: int):

    order = db.query(Order).filter(
        Order.order_id == order_id
    ).first()

    if not order:
        raise HTTPException(404, "Order not found")

    return order


def update_order(db: Session, order_id: int, data):

    order = get_order(db, order_id)

    customer = db.query(Customer).filter(
        Customer.customer_id == data.customer_id
    ).first()

    if not customer:
        raise HTTPException(404, "Customer not found")

    if customer.status != "Active":
        raise HTTPException(400, "Customer is inactive")

    if data.payment_method not in ["Card", "UPI"]:
        raise HTTPException(400, "Invalid payment method")

    if data.status not in ["Active", "Inactive"]:
        raise HTTPException(400, "Invalid status")

    for key, value in data.model_dump().items():
        setattr(order, key, value)

    db.commit()
    db.refresh(order)

    return order


def delete_order(db: Session, order_id: int):

    order = get_order(db, order_id)

    db.delete(order)
    db.commit()

    return {"message": "Order deleted successfully"}


def search_orders(db: Session, min_amount: float, max_amount: float):

    if min_amount < 0 or max_amount < 0 or min_amount > max_amount:
        raise HTTPException(400, "Invalid amount range")

    return db.query(Order).filter(
        Order.order_amount >= min_amount,
        Order.order_amount <= max_amount
    ).all()


def filter_orders(db: Session, customer_id: int, status: str):

    if status not in ["Active", "Inactive"]:
        raise HTTPException(400, "Invalid status")

    return db.query(Order).filter(
        Order.customer_id == customer_id,
        Order.status == status
    ).all()


def top_orders(db: Session, limit: int):

    return db.query(Order).order_by(
        Order.order_amount.desc(),
        Order.order_id.asc()
    ).limit(limit).all()