from fastapi import FastAPI
import asyncio,time

app = FastAPI()

def get_employee():
    time.sleep(3)
    return {'name':'Anil','salary':50000}

async def get_department():
    await asyncio.sleep(3)
    return {'department':'IT'}

@app.get('/employee-dashboard')
async def employee_dashboard():
    employee,department = await asyncio.gather(asyncio.to_thread(get_employee),get_department())

    return {'employee':employee,
            'department':department}

