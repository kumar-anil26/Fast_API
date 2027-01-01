from typing import Annotated
from fastapi import FastAPI, Depends, Query

app = FastAPI()


class EmployeeFilter:
    def __init__(
        self,
        department: str | None = Query(default=None),
        min_salary: float | None = Query(default=None, gt=0),
        max_salary: float | None = Query(default=None, gt=0),
        is_active: bool | None = Query(default=None)
    ):
        self.department = department
        self.min_salary = min_salary
        self.max_salary = max_salary
        self.is_active = is_active


@app.get('/employee')
def get_filtered_employee(
    employee: Annotated[EmployeeFilter, Depends(EmployeeFilter)]
):
    return {
        "department": employee.department,
        "min_salary": employee.min_salary,
        "max_salary": employee.max_salary,
        "is_active": employee.is_active
    }