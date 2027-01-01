from fastapi import FastAPI, Depends
from typing import Annotated

app = FastAPI()

def db_connection():
    print('Database connectiong')
    db = {'status':'Connected'}
    try:
        yield db
    finally:
        print('Database close successfully')

@app.get('/connectiondb')
def check_connection_db(db:Annotated[dict,Depends(db_connection)]):
    return {'status':db}
