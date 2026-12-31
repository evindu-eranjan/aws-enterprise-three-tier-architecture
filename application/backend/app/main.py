from fastapi import FastAPI, Depends, HTTPException, Response
from sqlalchemy import select, text
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from app.database import get_db
from app.models import Employee
from app.schemas import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse
)

app = FastAPI(
    title="Enterprise Employee Management API",
    description="Enterprise Three-Tier AWS Application",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "application": "Enterprise HR Platform",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/ready")
def readiness_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "ready",
            "database": "connected"
        }

    except SQLAlchemyError as exc:
        print(f"Database readiness error: {type(exc).__name__}: {exc.orig if hasattr(exc, 'orig') else type(exc).__name__}", flush=True)
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )


@app.get(
    "/api/employees",
    response_model=list[EmployeeResponse]
)
def list_employees(db: Session = Depends(get_db)):

    statement = select(Employee).order_by(Employee.id)

    return db.scalars(statement).all()


@app.get(
    "/api/employees/{employee_id}",
    response_model=EmployeeResponse
)
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):

    employee = db.get(Employee, employee_id)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee


@app.post(
    "/api/employees",
    response_model=EmployeeResponse,
    status_code=201
)
def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):

    new_employee = Employee(
        **employee.model_dump()
    )

    try:
        db.add(new_employee)
        db.commit()
        db.refresh(new_employee)

    except IntegrityError as exc:
        db.rollback()

        if getattr(exc.orig, "pgcode", None) == "23505":
            raise HTTPException(
                status_code=409,
                detail="Employee email already exists"
            )

        raise HTTPException(
            status_code=400,
            detail="Database constraint violation"
        )

    return new_employee


@app.put(
    "/api/employees/{employee_id}",
    response_model=EmployeeResponse
)
def update_employee(
    employee_id: int,
    employee_data: EmployeeUpdate,
    db: Session = Depends(get_db)
):

    employee = db.get(Employee, employee_id)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    for field, value in employee_data.model_dump().items():
        setattr(employee, field, value)

    try:
        db.commit()
        db.refresh(employee)

    except IntegrityError as exc:
        db.rollback()

        if getattr(exc.orig, "pgcode", None) == "23505":
            raise HTTPException(
                status_code=409,
                detail="Employee email already exists"
            )

        raise HTTPException(
            status_code=400,
            detail="Database constraint violation"
        )

    return employee


@app.delete(
    "/api/employees/{employee_id}",
    status_code=204
)
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):

    employee = db.get(Employee, employee_id)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    db.delete(employee)
    db.commit()

    return Response(status_code=204)
