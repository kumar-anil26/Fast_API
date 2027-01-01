from fastapi import FastAPI,Depends

app = FastAPI()

def check_permission():
    print('Checking permission')

@app.get('/employee', dependencies=[Depends(check_permission)])
def get_employee():
    return {'message':'Employee verifed.'}

@app.get('/department',dependencies=[Depends(check_permission)])
def get_department():
    return {'message':'Deparment verified.'}

