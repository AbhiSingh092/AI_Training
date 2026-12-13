
from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func

from config.database import engine, Base, get_db
from config.logger import logger

from models.department_model import Department
from models.employee_model import Employee

from schemas.department_schema import DepartmentCreate, DepartmentUpdate, DepartmentResponse
from schemas.employee_schema import EmployeeCreate, EmployeeUpdate, EmployeeResponse

from services import department_service, employee_service


# Create Database Tables
Base.metadata.create_all(bind=engine)


# FastAPI App
app = FastAPI(
    title="Employee and Department Management System",
    description="FastAPI CRUD APIs using MySQL and SQLAlchemy",
    version="1.0"
)


@app.get("/")
def home():
    return {"message": "Employee and Department Management API is running"}


# =====================================
# DEPARTMENT MANAGEMENT - 5 APIs
# =====================================

# 1. Create Department
@app.post("/departments", response_model=DepartmentResponse, status_code=201)
def create_department(
    department: DepartmentCreate,
    db: Session = Depends(get_db)
):
    return department_service.create_department(db, department)


# 2. Get All Departments
@app.get("/departments", response_model=list[DepartmentResponse])
def get_departments(db: Session = Depends(get_db)):
    return department_service.get_departments(db)


# 3. Get Department With Employees
@app.get("/departments/{department_id}")
def get_department(
    department_id: int,
    db: Session = Depends(get_db)
):
    department = department_service.get_department_by_id(db, department_id)

    return {
        "department_id": department.department_id,
        "department_name": department.department_name,
        "description": department.description,
        "status": department.status,
        "employees": [
            {
                "employee_id": emp.employee_id,
                "employee_name": emp.employee_name,
                "salary": emp.salary,
                "city": emp.city,
                "department_id": emp.department_id,
                "status": emp.status
            }
            for emp in department.employees
        ]
    }


# 4. Update Department
@app.put("/departments/{department_id}", response_model=DepartmentResponse)
def update_department(
    department_id: int,
    department: DepartmentUpdate,
    db: Session = Depends(get_db)
):
    return department_service.update_department(
        db, department_id, department
    )


# 5. Delete Department
@app.delete("/departments/{department_id}")
def delete_department(
    department_id: int,
    db: Session = Depends(get_db)
):
    return department_service.delete_department(db, department_id)


# =====================================
# EMPLOYEE MANAGEMENT - 5 APIs
# =====================================

# 6. Create Employee
@app.post("/employees", response_model=EmployeeResponse, status_code=201)
def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):
    return employee_service.create_employee(db, employee)


# 7. Get All Employees
@app.get("/employees", response_model=list[EmployeeResponse])
def get_employees(db: Session = Depends(get_db)):
    return employee_service.get_employees(db)


# =====================================
# ADVANCED APIs - STATIC ROUTES FIRST
# =====================================

# 11. Search Employee By Salary
@app.get("/employees/search", response_model=list[EmployeeResponse])
def search_employee(
    min_amount: float = Query(..., ge=0),
    max_amount: float = Query(..., ge=0),
    db: Session = Depends(get_db)
):
    return employee_service.search_employee(
        db, min_amount, max_amount
    )


# 12. Filter Employee By Department And Status
@app.get("/employees/filter", response_model=list[EmployeeResponse])
def filter_employee(
    department_id: int = Query(..., gt=0),
    status: str = Query(...),
    db: Session = Depends(get_db)
):
    return employee_service.filter_employee(
        db, department_id, status
    )


# 14. Top Employees By Salary
@app.get("/employees/top", response_model=list[EmployeeResponse])
def top_employees(
    limit: int = Query(3, ge=1, le=100),
    db: Session = Depends(get_db)
):
    return employee_service.top_employees(db, limit)


# 13. Department Salary Summary
@app.get("/departments/{department_id}/summary")
def department_summary(
    department_id: int,
    db: Session = Depends(get_db)
):
    department = department_service.get_department_by_id(
        db, department_id
    )

    result = db.query(
        func.count(Employee.employee_id),
        func.coalesce(func.sum(Employee.salary), 0),
        func.avg(Employee.salary),
        func.min(Employee.salary),
        func.max(Employee.salary)
    ).filter(
        Employee.department_id == department_id
    ).first()

    return {
        "department_id": department.department_id,
        "count": result[0],
        "total": result[1],
        "average": result[2],
        "minimum": result[3],
        "maximum": result[4]
    }


# 8. Get Employee By ID
@app.get("/employees/{employee_id}")
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):
    employee = employee_service.get_employee_by_id(db, employee_id)

    return {
        "employee_id": employee.employee_id,
        "employee_name": employee.employee_name,
        "salary": employee.salary,
        "city": employee.city,
        "department_id": employee.department_id,
        "status": employee.status,
        "department": {
            "department_id": employee.department.department_id,
            "department_name": employee.department.department_name,
            "description": employee.department.description,
            "status": employee.department.status
        }
    }


# 9. Update Employee
@app.put("/employees/{employee_id}", response_model=EmployeeResponse)
def update_employee(
    employee_id: int,
    employee: EmployeeUpdate,
    db: Session = Depends(get_db)
):
    return employee_service.update_employee(
        db, employee_id, employee
    )


# 10. Delete Employee
@app.delete("/employees/{employee_id}")
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):
    return employee_service.delete_employee(db, employee_id)


# =====================================
# SERVER STATUS
# =====================================

logger.info("Employee and Department API started")
