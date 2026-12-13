from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from models.customer_model import Customer
from models.order_model import Order


def add_customer(db: Session, data):

    customer = Customer(**data.model_dump())

    try:
        db.add(customer)
        db.commit()
        db.refresh(customer)
        return customer

    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Customer already exists")


def get_customers(db: Session):

    return db.query(Customer).all()


def get_customer(db: Session, customer_id: int):

    customer = db.query(Customer).filter(
        Customer.customer_id == customer_id
    ).first()

    if not customer:
        raise HTTPException(404, "Customer not found")

    return customer


def update_customer(db: Session, customer_id: int, data):

    customer = get_customer(db, customer_id)

    for key, value in data.model_dump().items():
        setattr(customer, key, value)

    try:
        db.commit()
        db.refresh(customer)
        return customer

    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Customer name already exists")


def delete_customer(db: Session, customer_id: int):

    customer = get_customer(db, customer_id)

    if db.query(Order).filter(
        Order.customer_id == customer_id
    ).first():
        raise HTTPException(409, "Customer has existing orders")

    db.delete(customer)
    db.commit()

    return {"message": "Customer deleted successfully"}