from pydantic import BaseModel
from fastapi import FastAPI

app = FastAPI()

# Crete a pydantic model
class Employee(BaseModel):
    name : str
    department : str
    salary :float

# Create post request to add new employee
@app.post('/employee')
def create_new_employee(employee:Employee):
    return {'message':"Employee created successfully","Employee details":employee}
