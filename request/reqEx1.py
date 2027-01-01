from fastapi import FastAPI,Request

app = FastAPI()

@app.get('/employee')
async def get_information(request:Request):
    return {
        'method':request.method,
        'path':request.url.path,
        'query_params':dict(request.query_params),
        'url':request.url,
        'headers':dict(request.headers),
        'client':request.client.host if request.client else None
        }