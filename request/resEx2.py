from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.responses import PlainTextResponse

app = FastAPI()

# @app.get('/employee')
# def get_employee():
#     return JSONResponse(
#         content={'name':'Anil','department':'IT'},
#         status_code=200,
#         headers={'X-Compay':'ABC technology'}
#     )

@app.get('/employee')
def get_message():
    return PlainTextResponse(
        content='Employee created successfully',
        status_code=201,
        headers={'X-Opereation':'Employee Created'}
    )