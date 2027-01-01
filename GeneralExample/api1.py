from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def home():
    return {'message':'Welcome Anil to my first fastAPI program.'}

@app.get('/about')
def about():
    return {'name':'Anil','role':'Developer','goal':'Learn fastAPI'}