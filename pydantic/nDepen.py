from fastapi import FastAPI,Depends
from typing import Annotated

app = FastAPI()

def get_database():
    print('Database connecting')
    try:
        yield 'data base conneted'
    finally:
        print('Database cleanup successfully.')

def get_employee_data(db : Annotated[str,Depends(get_database)]):
    return {'name':'Anil','status':db}

def get_department_data(db:Annotated[str,Depends(get_database)]):
    try:
        yield {'department':'IT','status':db}
    finally:
        print('Department data finished')

@app.get('/employee')
def get_employee(employee:Annotated[dict,Depends(get_employee_data)]):
    return employee

@app.get('/department')
def get_department(department:Annotated[dict,Depends(get_department_data)]):
    return department
