from  fastapi import FastAPI,Response

app = FastAPI()

employees = [
    {'emp_id': 101, 'name': 'Anil'},
    {'emp_id': 102, 'name': 'Rahul'},
    {'emp_id': 103, 'name': 'Priya'}
]
@app.post('/create-employee')
def create_employee(name:str,response:Response):
    for emp in employees:
        if emp['name']==name:
            response.status_code = 200
            return {'message':'Employee already present.'}

    newEmployee ={'emp_id':len(employees)+101,
                  'name':name
                  }
    employees.append(newEmployee)
    response.status_code= 201
    return {'message':'Emplyee created successfully','employee':employees}

# Search employee by id
@app.get('/employee/{emp_id}')
def get_a_employee(emp_id:int,response:Response):
    for emp in employees:
        if emp['emp_id'] == emp_id:
            response.status_code = 200
            return {'message':'Employee got successfully',"employee":emp}

    response.status_code = 404
    return {'message':'Employee not found !'}

#Delete employee via Emp id
@app.delete('/delete/{emp_id}')
def delete_employee(emp_id:int,response:Response):
    for index, emp in enumerate(employees):
        if emp['emp_id'] == emp_id:
            employees.pop(index)
            response.status_code = 204
            return {'message':'Employee deleted'}

    response.status_code = 404
    return {'message':'Employee not found !'}