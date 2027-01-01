from fastapi import FastAPI,Response,Request

app = FastAPI()

@app.post('/login')
def login(response:Response):
    response.set_cookie(key='employee_session',value='session101',max_age=3600,httponly=True,samesite='lax')
    return {'message':'Login successfully'}

@app.get('/porfile')
def get_profile(request:Request):
    employee_session = request.cookies.get('employee_session')

    if employee_session is None:
        return {'message':'Employee session not found!'}
    return {'message':'Profile get successfully','employee session':employee_session}

@app.post('/logout')
def logout(response:Response):
    response.delete_cookie(key='employee_session')
    return {'message':'Logout successfully'}