from fastapi import FastAPI,HTTPException,status
from pydantic import BaseModel,EmailStr,Field

app = FastAPI()
# Creating Employee model
class EmployeeCreate(BaseModel):
    name:str = Field(min_length=3,max_length=20)
    email : EmailStr
    password:str = Field(min_length=6,max_length=20)
    department : str
    salary:float = Field(gt=0)
    is_active : bool

# Createing Response model
class EmployeeResponse(BaseModel):
    emp_id:int
    name:str
    email:EmailStr
    department:str
    salary:float

employees = []
# Create Employee request
@app.post('/create_employee',response_model=EmployeeResponse,status_code=201)
def create_employee(employee:EmployeeCreate):
    newEmployee={
        'emp_id':len(employees)+101,
        'name':employee.name,
        'email':employee.email,
        'password':employee.password,
        'department':employee.department,
        'salary':employee.salary,
        'is_active':employee.is_active
    }
    employees.append(newEmployee)

    return newEmployee

# Get all employees
@app.get('/employees',response_model=list[EmployeeResponse])
def get_all_employees():
    return employees

# GET one emplyee via empid
@app.get('/employee/{emp_id}',response_model=EmployeeResponse,status_code=200)
def get_employee(emp_id:int):
    for emp in employees:
        if emp['emp_id'] == emp_id:
            return emp
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Employee not found.",
    )

# Seracrch Employee via Department
@app.get('/employees/department',response_model=list[EmployeeResponse])
def employee_deparment(dept_name : str | None = None):
    if dept_name is None:
        return employees
    employees_deparment = []
    for emp in employees:
        if emp['department'].lower() == dept_name.lower():
            employees_deparment.append(emp)
    return employees_deparment