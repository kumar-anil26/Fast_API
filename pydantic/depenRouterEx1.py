from fastapi import FastAPI,APIRouter,Depends

app = FastAPI()

# Create check permission function
def check_permission():
    print('Checking permission')

#Creating employee router with dependencies and prefix with employee
employee_router = APIRouter(prefix='/employee',dependencies=[Depends(check_permission)])

# Creating department router with dependencies and prefix with department
department_router = APIRouter(prefix='/department',dependencies=[Depends(check_permission)])

# Create request with employee
@employee_router.get('/')
def get_employee():
    return {'message':'Employee verified successfully.'}

# Creating deparment request
@department_router.get('/')
def get_department():
    return {'message':'Department verified successfully.'}

# Inclide router with app
app.include_router(employee_router)
app.include_router(department_router)