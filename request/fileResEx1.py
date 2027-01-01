from fastapi import FastAPI
from fastapi.responses import FileResponse,StreamingResponse

app = FastAPI()

@app.get('/download-employee')
def download_file():
    return FileResponse(
        path='./files/employee.txt',
        filename='employee_details.txt',

    )

def generate_employee():
    yield 'employee_id,name\n'
    yield '101 Anil\n'
    yield '102 Rani\n'
    yield '103 Rahul\n'
    yield '104 Prity\n'

@app.get('/employee-csv')
def download_csv():
    return StreamingResponse(
        generate_employee(),
        media_type='text/csv',
        headers={'content-Diaposition':'attachment;filename=employee.csv'}
    )