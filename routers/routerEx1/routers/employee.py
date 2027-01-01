from fastapi import APIRouter,Depends
from dependencies import auth

router = APIRouter(prefix='/employee',tags=['Employees'],dependencies=[Depends(auth.check_auth)])

@router.get('/')
def get_employees():
    return {'message':'All employees got successfully.'}

@router.post('/')
def create_employee():
    return {'message':'Employee created successfully.'}

@router.delete('/{emp_id}')
def delete_employee(emp_id:int):
    return {'message':'Employee deleted.'}