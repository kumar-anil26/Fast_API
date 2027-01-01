from typing import Annotated
from fastapi import FastAPI, Query,Depends

app = FastAPI()

#pagination dependencies
def get_pagination(page:int=Query(1,ge=1),limit:int=Query(10,le=50)):
    return {
        'page' : page,
        'limit':limit
    }

@app.get('/employee')
def get_employee(pagination: Annotated[dict,Depends(get_pagination)]):
    return pagination

# Search dependencies
def get_searched_employee(department:str | None= None, salary : float | None = None):
    return {
        'department':department,
        'salary':salary
    }

@app.get('/search_employees')
def get_search_employee(employee: Annotated[dict,Depends(get_searched_employee)]):
    return employee


