from fastapi import APIRouter

router = APIRouter(prefix='/department',tags=['Department'])

@router.get('/')
def get_departments():
    return {'message':'All departments got successfully.'}

@router.post('/')
def create_department():
    return {'message':'department created successfully.'}

@router.delete('/{emp_id}')
def delete_department(emp_id:int):
    return {'message':'department deleted.'}