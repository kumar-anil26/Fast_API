from fastapi import FastAPI,UploadFile,File,HTTPException
from pathlib import Path
from uuid import uuid4

app = FastAPI()

DIR_PATH = Path('upload')
DIR_PATH.mkdir(exist_ok=True)
MAX_FILE_SIZE = 2 * 1024 * 1024 # 2MB

@app.post('/upload')
async def upload_file(file:UploadFile = File(...)):

    if not file.filename:
        raise HTTPException(status_code=400,detail='File name is missing')

    if not file.filename.lower().endswith('.pdf'):
        raise HTTPException(status_code=400,detail='Only pdf file allowed.')

    unique_file_name = f"{uuid4().hex}.pdf"
    file_path = DIR_PATH/unique_file_name

    contents = await file.read()
    if len(contents)>MAX_FILE_SIZE:
        raise HTTPException(status_code=403,detail='File size exceeds 2 MB')

    with open(file_path,'wb') as f:
        f.write(contents)

    return {'message':'File upload successfully','original_filename':file.filename,'saved_filenme':unique_file_name,'size':len(contents)}
