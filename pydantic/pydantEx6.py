from typing import Annotated
from fastapi import FastAPI, Depends, Query

app = FastAPI()

class Pagination:
    def __init__(self,page:int = Query(1,ge=1),limit:int = Query(10,le=100)):
        self.page = page
        self.limit = limit

@app.get('/employee')
def get_employees(pagination:Annotated[Pagination,Depends(Pagination)]):
    return {
        'page':pagination.page,
        'limit':pagination.limit
    }