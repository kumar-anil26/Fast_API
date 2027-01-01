from fastapi import FastAPI,UploadFile,File,Form,HTTPException
from pathlib import Path
from uuid import uuid4

app = FastAPI()

UPLOAD_DIR = Path('employee_photo')
UPLOAD_DIR.mkdir(exist_ok=True)

MAX_SIZE = 1 * 1024 * 1024 #1MB

@app.post('/employee/upload-photo')
async def upload_image(emp_id:int=Form(...),image:UploadFile = File(...)):

    #1 File name validation
    if not image.filename:
        raise HTTPException(status_code=400,detail='File name missing')

    #2 File type validation
    if not image.filename.lower().endswith(('.jpg','.png')):
        raise HTTPException(status_code=400,detail='Only jpeg and png allowed.')

    #3 Read file data
    img_size = await image.read()
    unique_filename = f"{uuid4().hex}{Path(image.filename).suffix.lower()}"
    file_path = UPLOAD_DIR/unique_filename

    #4 File size validation
    if len(img_size) > MAX_SIZE:
        raise HTTPException(status_code=413,detail='File size exceeded 1MB')

    with open(file_path,'wb') as f:
        f.write(img_size)

    return {'message':'Image upload successfully','employee_id':emp_id,
            'original_filename':image.filename,'saved_filename':unique_filename,'file_size':len(img_size)}