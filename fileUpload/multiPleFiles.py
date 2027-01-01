from fastapi import FastAPI,UploadFile,File

app = FastAPI()

@app.post('/uploads-files')
async def upload_multiple_files(files:list[UploadFile] = File(...)):
    return {'message':'Files uploads successfully','files_details': [file.filename for file in files]}