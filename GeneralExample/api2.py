from fastapi import FastAPI
app = FastAPI()

employees = [
    {"id": 101, "name": "Anil", "department": "IT", "salary": 50000},
    {"id": 102, "name": "Rahul", "department": "HR", "salary": 40000},
    {"id": 103, "name": "Priya", "department": "Finance", "salary": 60000}
]

# Add new employee
@app.post('/add_employee')
def add_employee(employee:dict):
    employees.append(employee)
    return {'message':'Employee added successfully','employee':employee}

# Get All empployees
@app.get('/')
def get_all_employees():
    return {'message':'All employees fetch successfully','employees':employees}

# Get one employee by the employee id
@app.get('/{employee_id}')
def get_one_employee(employee_id:int):
    for emp in employees:
        if emp['id']==employee_id:
            return {'message':'Employee get successfully','Employee':emp}
    return {'message':'Employee not found!'}

# Update employee salary with the help of emp id
@app.patch('/update_emp_salary/{employee_id}')
def update_employee_salary(employee_id:int,salary:float):
    for emp in employees:
        if emp['id']==employee_id:
            emp['salary']=salary
            return {'message':'Employee salary updated','employee':emp}
    return {'message':'Employee not found.'}

#Update all employee data
@app.put('/update_emp/{employee_id}')
def update_employee(employee_id:int,employee:dict):
    for index,emp in enumerate(employees):
        if emp['id']==employee_id:
            employees[index] = employee
            return {'message':'Employee update successfully','employee':employees}
    return {'message':'Employee not found.'}

# Delete employee with the emp_id
@app.delete('/delete_emp/{employee_id}')
def delete_emp(employee_id:int):
    for index, emp in enumerate(employees):
        if emp['id']==employee_id:
            delete_employee = employees.pop(index)
            return {'message':'Employee deleted successfully.','Delete Employee':delete_employee}
    return {'message': 'Employee not found.'}
