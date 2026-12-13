
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from fastapi import HTTPException

from models.department_model import Department
from models.employee_model import Employee
from schemas.department_schema import DepartmentCreate, DepartmentUpdate
from config.logger import logger


# Create Department
def create_department(db: Session, department: DepartmentCreate):

    try:
        name = department.department_name.strip()

        if len(name) < 2:
            raise HTTPException(status_code=400, detail="Department name must contain at least 2 characters")

        if department.status not in ["Active", "Inactive"]:
            raise HTTPException(status_code=400, detail="Invalid department status")

        existing = db.query(Department).filter(
            Department.department_name == name
        ).first()

        if existing:
            raise HTTPException(status_code=409, detail="Department already exists")

        new_department = Department(
            department_name=name,
            description=department.description,
            status=department.status
        )

        db.add(new_department)
        db.commit()
        db.refresh(new_department)

        logger.info("Department created successfully")

        return new_department

    except HTTPException:
        db.rollback()
        raise

    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Department already exists")

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Department creation failed")
        raise HTTPException(status_code=500, detail="Database error")


# Get All Departments
def get_departments(db: Session):

    return db.query(Department).all()


# Get Department By ID
def get_department_by_id(db: Session, department_id: int):

    department = db.query(Department).filter(
        Department.department_id == department_id
    ).first()

    if not department:
        raise HTTPException(status_code=404, detail="Department not found")

    return department


# Update Department
def update_department(db: Session, department_id: int, department: DepartmentUpdate):

    existing = get_department_by_id(db, department_id)

    try:
        update_data = department.model_dump(exclude_unset=True)

        if "department_name" in update_data:
            name = update_data["department_name"].strip()

            if len(name) < 2:
                raise HTTPException(status_code=400, detail="Invalid department name")

            duplicate = db.query(Department).filter(
                Department.department_name == name,
                Department.department_id != department_id
            ).first()

            if duplicate:
                raise HTTPException(status_code=409, detail="Department name already exists")

            update_data["department_name"] = name

        if "status" in update_data:
            if update_data["status"] not in ["Active", "Inactive"]:
                raise HTTPException(status_code=400, detail="Invalid status")

        for key, value in update_data.items():
            setattr(existing, key, value)

        db.commit()
        db.refresh(existing)

        logger.info("Department updated successfully")

        return existing

    except HTTPException:
        db.rollback()
        raise

    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Department already exists")

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Department update failed")
        raise HTTPException(status_code=500, detail="Database error")


# Delete Department
def delete_department(db: Session, department_id: int):

    department = get_department_by_id(db, department_id)

    try:
        employees = db.query(Employee).filter(
            Employee.department_id == department_id
        ).first()

        if employees:
            raise HTTPException(
                status_code=409,
                detail="Cannot delete department because employees exist"
            )

        db.delete(department)
        db.commit()

        logger.info("Department deleted successfully")

        return {"message": "Department deleted successfully"}

    except HTTPException:
        db.rollback()
        raise

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Department deletion failed")
        raise HTTPException(status_code=500, detail="Database error")
