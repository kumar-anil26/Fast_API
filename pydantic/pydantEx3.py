from pydantic import BaseModel,EmailStr
from fastapi import FastAPI

app = FastAPI()

# Employee data
employees = [
    {
        "emp_id": 101,
        "name": "Anil",
        "email": "anil@example.com",
        "department": "IT",
        "salary": 50000,
        "password": "secret123"
    },
    {
        "emp_id": 102,
        "name": "Rani",
        "email": "rani@example.com",
        "department": "HR",
        "salary": 25000,
        "password": "secret456"
    },
    {
        "emp_id": 103,
        "name": "Rahul",
        "email": "rahul@example.com",
        "department": "IT",
        "salary": 35000,
        "password": "secret789"
    },
    {
        "emp_id": 104,
        "name": "Priya",
        "email": "priya@example.com",
        "department": "Finance",
        "salary": 45000,
        "password": "secret000"
    }
]
# Creating Response model
class EmployeeResponse(BaseModel):
    emp_id:int
    name:str
    email:EmailStr
    department:str
    salary:float

# @app.get('/employees/filter',response_model=list[EmployeeResponse])
# def get_filtered_employee(department:str | None = None , min_salary : float | None = None):
#     filtered_employees = []
#     if department is None and min_salary is None:
#         return employees
#
#     elif department is not None and min_salary is None:
#         for emp in employees:
#             if emp['department'].lower()==department.lower():
#                 filtered_employees.append(emp)
#         return filtered_employees
#
#     elif department is None and min_salary is not None:
#         for emp in employees:
#             if emp['salary'] >= min_salary:
#                 filtered_employees.append(emp)
#         return filtered_employees
#
#     elif department is not None and min_salary is not None:
#         for emp in employees:
#             if emp['department'].lower() == department.lower() and emp['salary'] >= min_salary:
#                 filtered_employees.append(emp)
#         return filtered_employees
#
#     else:
#         return 0

# Short Version Professional version

# @app.get('/employees/filter',response_model=list[EmployeeResponse])
# def get_filtered_employees(department:str | None = None, min_salary : float | None = None):
#     filterd_employees = []
#
#     for emp in employees:
#         if department is not None:
#             if emp['department'].lower() != department.lower():
#                 continue
#         if min_salary is not None:
#             if emp['salary'] < min_salary:
#                 continue
#         filterd_employees.append(emp)
#
#     return filterd_employees

# More shorter Using List Comprehension
@app.get('/employees/filter',response_model=list[EmployeeResponse])
def get_filtered_employees(department:str | None = None , min_salary:float | None = None):
    return [emp for emp in employees if (department is None or emp['department'].lower() == department.lower()) and
            (min_salary is None or emp['salary'] >= min_salary) ]