
from fastapi import FastAPI

from config.database import SessionLocal

from config.database import Base, engine

from schemas.customer_schema import (
    CustomerCreate,
    CustomerResponse
)

from schemas.order_schema import (
    OrderCreate,
    OrderResponse
)

from services import customer_service, order_service


# Create Database Tables

Base.metadata.create_all(bind=engine)


# Create FastAPI Application

app = FastAPI(
    title="Customer Order API",
    description="FastAPI with MySQL",
    version="1.0.0"
)


# Home API

@app.get("/", tags=["Application"])
def home():

    return {
        "message": "Customer Order API is running"
    }


# 1. Create Customer

@app.post(
    "/customers",
    response_model=CustomerResponse,
    status_code=201,
    tags=["Customers"]
)
def create_customer(request: CustomerCreate):

    db = SessionLocal()

    try:

        customer = customer_service.add_customer(db, request)

        response = CustomerResponse.model_validate(customer)

        return response

    finally:
        db.close()


# 2. Get All Customers

@app.get(
    "/customers",
    response_model=list[CustomerResponse],
    tags=["Customers"]
)
def get_all_customers():

    db = SessionLocal()

    try:

        customers = customer_service.get_customers(db)

        return [
            CustomerResponse.model_validate(customer)
            for customer in customers
        ]

    finally:
        db.close()


# 3. Get Customer with Orders

@app.get(
    "/customers/{customer_id}",
    tags=["Customers"]
)
def get_customer_by_id(customer_id: int):

    db = SessionLocal()

    try:

        customer = customer_service.get_customer(db, customer_id)

        return {
            "customer_id": customer.customer_id,
            "customer_name": customer.customer_name,
            "description": customer.description,
            "status": customer.status,
            "orders": customer.orders
        }

    finally:
        db.close()


# 4. Create Order

@app.post(
    "/orders",
    response_model=OrderResponse,
    status_code=201,
    tags=["Orders"]
)
def create_order(request: OrderCreate):

    db = SessionLocal()

    try:

        order = order_service.add_order(db, request)

        response = OrderResponse.model_validate(order)

        return response

    finally:
        db.close()


# 5. Get All Orders

@app.get(
    "/orders",
    response_model=list[OrderResponse],
    tags=["Orders"]
)
def get_all_orders():

    db = SessionLocal()

    try:

        orders = order_service.get_orders(db)

        return [
            OrderResponse.model_validate(order)
            for order in orders
        ]

    finally:
        db.close()
