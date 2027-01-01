
from pydantic import BaseModel,Field, field_validator,EmailStr
from fastapi import FastAPI

app = FastAPI()

employees = []
# Create Address Model
class Address(BaseModel):
    house_no : str
    city : str = Field(min_length=2)
    state : str
    pin_code : str =Field(min_length = 6, max_length = 6)

# Create EmployeeCreate Model
class EmployeeCreate(BaseModel):
    name : str = Field(descriptin="Employee full name ",min_length = 3, max_length=20)
    email: EmailStr
    salary : float = Field(gt=0)
    department : str
    phone : str = Field(min_length = 7 , max_length = 20)
    skills : list[str] = Field(min_length = 1)
    address : Address

    # Custom Validation for department
    @field_validator('department')
    @classmethod
    def department_validate(cls, value):
        if not value.strip():
            raise ValueError('Department cannot be empty')
        return value.strip().upper()


# Create Employee Update Model for patch
class EmployeeUpdate(BaseModel):
    name : str | None = None
    email : EmailStr | None = None
    salary : float | None = Field(default=None, gt=0)
    department : str | None = None
    address : Address | None = None

# Create Employee
@app.post('/employee')
def create_employee(employee:EmployeeCreate):
    newEmployees = {
        'emp_id':len(employees)+101,
        'email':employee.email,
        'name': employee.name,
        'department':employee.department,
        'salary':employee.salary,
        'phone':employee.phone,
        'skills':employee.skills,
        'address':employee.address

    }
    employees.append(newEmployees)
    return employees

# Creatin patch request
@app.patch('/employee/update')
def updateEmployee(employee : EmployeeUpdate):
    return employee.model_dump(exclude_unset=True)

