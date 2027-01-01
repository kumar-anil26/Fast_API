from fastapi import FastAPI,UploadFile,File
import os

app = FastAPI()

Dir_path = 'upload'
os.makedirs(Dir_path,exist_ok=True)

@app.post('/upload')
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(Dir_path,file.filename)

    with open(file_path,'wb') as f:
        f.write(await file.read())
    return {'message':'File upload successfully.','filename':file.filename,"filepath":file}

