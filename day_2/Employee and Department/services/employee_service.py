
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from fastapi import HTTPException

from models.employee_model import Employee
from models.department_model import Department
from schemas.employee_schema import EmployeeCreate, EmployeeUpdate
from config.logger import logger


# Create Employee
def create_employee(db: Session, employee: EmployeeCreate):

    try:
        if employee.status not in ["Active", "Inactive"]:
            raise HTTPException(status_code=400, detail="Invalid status")

        department = db.query(Department).filter(
            Department.department_id == employee.department_id
        ).first()

        if not department:
            raise HTTPException(status_code=404, detail="Department not found")

        if department.status != "Active":
            raise HTTPException(status_code=400, detail="Department is inactive")

        new_employee = Employee(
            employee_name=employee.employee_name.strip(),
            salary=employee.salary,
            city=employee.city.strip(),
            department_id=employee.department_id,
            status=employee.status
        )

        if len(new_employee.employee_name) < 2:
            raise HTTPException(status_code=400, detail="Invalid employee name")

        if not new_employee.city:
            raise HTTPException(status_code=400, detail="City cannot be blank")

        db.add(new_employee)
        db.commit()
        db.refresh(new_employee)

        logger.info("Employee created successfully")

        return new_employee

    except HTTPException:
        db.rollback()
        raise

    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Invalid employee data")

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Employee creation failed")
        raise HTTPException(status_code=500, detail="Database error")


# Get All Employees
def get_employees(db: Session):

    return db.query(Employee).all()


# Get Employee By ID
def get_employee_by_id(db: Session, employee_id: int):

    employee = db.query(Employee).filter(
        Employee.employee_id == employee_id
    ).first()

    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    return employee


# Update Employee
def update_employee(db: Session, employee_id: int, employee: EmployeeUpdate):

    existing = get_employee_by_id(db, employee_id)

    try:
        update_data = employee.model_dump(exclude_unset=True)

        if "employee_name" in update_data:
            name = update_data["employee_name"].strip()

            if len(name) < 2:
                raise HTTPException(status_code=400, detail="Invalid employee name")

            update_data["employee_name"] = name

        if "city" in update_data:
            city = update_data["city"].strip()

            if not city:
                raise HTTPException(status_code=400, detail="City cannot be blank")

            update_data["city"] = city

        if "status" in update_data:
            if update_data["status"] not in ["Active", "Inactive"]:
                raise HTTPException(status_code=400, detail="Invalid status")

        if "department_id" in update_data:
            department = db.query(Department).filter(
                Department.department_id == update_data["department_id"]
            ).first()

            if not department:
                raise HTTPException(status_code=404, detail="Department not found")

            if department.status != "Active":
                raise HTTPException(status_code=400, detail="Department is inactive")

        for key, value in update_data.items():
            setattr(existing, key, value)

        db.commit()
        db.refresh(existing)

        logger.info("Employee updated successfully")

        return existing

    except HTTPException:
        db.rollback()
        raise

    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Invalid employee data")

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Employee update failed")
        raise HTTPException(status_code=500, detail="Database error")


# Delete Employee
def delete_employee(db: Session, employee_id: int):

    employee = get_employee_by_id(db, employee_id)

    try:
        db.delete(employee)
        db.commit()

        logger.info("Employee deleted successfully")

        return {"message": "Employee deleted successfully"}

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Employee deletion failed")
        raise HTTPException(status_code=500, detail="Database error")


# Search Employee By Salary Range
def search_employee(db: Session, min_amount: float, max_amount: float):

    if min_amount < 0 or max_amount < 0:
        raise HTTPException(status_code=400, detail="Salary cannot be negative")

    if min_amount > max_amount:
        raise HTTPException(status_code=400, detail="Invalid salary range")

    return db.query(Employee).filter(
        Employee.salary >= min_amount,
        Employee.salary <= max_amount
    ).all()


# Filter Employee By Department And Status
def filter_employee(db: Session, department_id: int, status: str):

    if status not in ["Active", "Inactive"]:
        raise HTTPException(status_code=400, detail="Invalid status")

    return db.query(Employee).filter(
        Employee.department_id == department_id,
        Employee.status == status
    ).all()


# Top Employees By Salary
def top_employees(db: Session, limit: int):

    if limit < 1 or limit > 100:
        raise HTTPException(status_code=400, detail="Limit must be between 1 and 100")

    return db.query(Employee).order_by(
        Employee.salary.desc(),
        Employee.employee_id.asc()
    ).limit(limit).all()
