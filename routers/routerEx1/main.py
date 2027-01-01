from fastapi import FastAPI
from routers import employee,department

app  = FastAPI()

app.include_router(employee.router,prefix='/api/v1')
app.include_router(department.router,prefix='/api/v1')

@app.get('/')
def home():
    return {'Welcome to home page.'}

