from pydantic import BaseModel,Field


class EmployeeCreate(BaseModel):
    name : str = Field(min_length=3,max_length=100)
    department : str
    salary : float = Field(gt=0)

class EmployeeUpdate(BaseModel):
    name : str = Field(min_length=3,max_length=100)
    department:str
    salary : float = Field(gt=0)

class EmployeeUpdatePatch(BaseModel):
    name : str = Field(default=None,min_length=3,max_length=100)
    department:str | None = None
    salary : float = Field(default=None,gt=0)