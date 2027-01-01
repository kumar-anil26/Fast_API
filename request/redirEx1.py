from fastapi import FastAPI
from fastapi.responses import RedirectResponse

app = FastAPI()

@app.get('/old_employee')
def old_employee():
    return RedirectResponse(
        url='/employee',
        status_code=303
    )

@app.post('/employee_submit')
def submit_employee():
    return RedirectResponse(
        url='/employee',
        status_code=302
    )

@app.get('/employee')
def get_employee():
    return {'emp_id':101,'name':'Anil','department':'IT'}