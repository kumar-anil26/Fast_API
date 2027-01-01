from fastapi import FastAPI,Depends
from typing import Annotated

app = FastAPI()

#Original employee data
def get_employee_data():
    return {
        'id':101,
        'name':'Anil',
        'salary':50000
    }

# Testing employee data
def get_employee_test_data():
    return {
        'id':999,
        'name':'Test employee data'
    }

# Get employee data
@app.get('/employee')
def get_employee(employee: Annotated[dict,Depends(get_employee_data)]):
    return employee

# Replacement dependency with original employee data to test employee data
app.dependency_overrides[get_employee_data] = get_employee_test_data