from fastapi import FastAPI,Depends
from database.connection import engine,Base,get_db
from sqlalchemy.orm import Session
from routers import employee

app = FastAPI()

app.include_router(employee.router,prefix='/api/v1')

Base.metadata.create_all(bind=engine)

@app.get('/')
def home():
    return {'message':'Employee management API'}

#check session
@app.get('/db-check')
def database_check(db:Session = Depends(get_db)):
    return {'message':'Data base session created successfully.'}