from fastapi import FastAPI, Depends, APIRouter, HTTPException
from sqlalchemy.orm import Session
from database.connection import get_db
from repositories.employee import create_employee,get_all_employees,get_a_employee,update_employee,update_employee_patch,delete_employee
from schemas.employee import EmployeeCreate,EmployeeUpdate,EmployeeUpdatePatch

router = APIRouter(prefix='/employee',tags=['Employees'])

#Create employee
@router.post('/create-employee')
def add_employee(employee_data:EmployeeCreate,db:Session = Depends(get_db)):

    employee = create_employee(db,employee_data.model_dump())
    return employee

#Get all employees
@router.get('/')
def get_employees(db:Session = Depends(get_db)):
    employees = get_all_employees(db)
    return employees

# Get a Employee
@router.get('/{emp_id}')
def get_employee(emp_id:int,db:Session = Depends(get_db)):
    employee = get_a_employee(emp_id,db)
    if employee is None:
        raise HTTPException(status_code=404,detail='Employee not found')
    return employee

#Update employee via put
@router.put('/update/{emp_id}')
def update_employee_detail(emp_id:int,employee_data: EmployeeUpdate,db:Session = Depends(get_db)):

    employee = update_employee(emp_id,employee_data.model_dump(),db)
    if employee is None:
        raise HTTPException(status_code=404,detail='Employee not found')
    return employee

#Update employee via PATCH
@router.patch('/update/{emp_id}')
def update_employee_detail(emp_id:int, employee_data:EmployeeUpdatePatch, db:Session = Depends(get_db)):

    employee = update_employee_patch(db,emp_id,employee_data.model_dump(exclude_unset=True))
    if employee is None:
        raise HTTPException(status_code=404,detail='Employee not found.')

    return employee

# Delete Employee
@router.delete('/delete/{emp_id}',status_code = 204)
def delete_employee_detail(emp_id:int,db:Session = Depends(get_db)):
    deleted = delete_employee(db,emp_id)
    if not deleted:
        raise HTTPException(status_code=404,detail='Employee not found.')
    return None