from database.connection import get_db
from fastapi.params import Depends

from sqlalchemy import Select

from sqlalchemy.orm import Session
from models.employee import Employee

# Create new employee
def create_employee(db:Session , employee_data:dict):
    employee = Employee(**employee_data)
    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee

#Get all employees
def get_all_employees(db:Session):
    query = Select(Employee)
    result = db.execute(query)
    employees = result.scalars().all()
    return employees

#Get a employee
def get_a_employee(emp_id:int,db:Session):
    employee = db.get(Employee,emp_id)
    return employee

#Update a employee via put
def update_employee(emp_id:int,employee_data:dict,db:Session):
    employee = db.get(Employee,emp_id)
    if employee is None:
        return None
    employee.name = employee_data['name']
    employee.department = employee_data['department']
    employee.salary = employee_data['salary']

    db.commit()
    db.refresh(employee)
    return employee

#Update employee via Patch
def update_employee_patch(db:Session , emp_id:int,employee_data:dict):
    employee = db.get(Employee,emp_id)
    if employee is None:
        return None
    for field,value in employee_data.items():
        setattr(employee,field,value)

    db.commit()
    db.refresh(employee)
    return employee

# Delete Employee
def delete_employee(db:Session,emp_id:int):
    employee = db.get(Employee,emp_id)
    if employee is None:
        return None
    db.delete(employee)
    db.commit()
    return True