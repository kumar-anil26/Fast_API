from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from pathlib import Path
from uuid import uuid4

app = FastAPI()

UPLOAD_DIR = Path('employee_resume')
UPLOAD_DIR.mkdir(exist_ok=True)
MAX_SIZE = 2 * 1024 * 1024 #2MB

@app.post('/upload-resume')
async def upload_resume(emp_id:int = Form(...),emp_name:str = Form(...),resume:UploadFile = File(...)):

# 1 File name validataion
    if not resume.filename:
        raise HTTPException(status_code=400,detail='File name missing.')

    #2 File extension validation
    if not resume.filename.lower().endswith('.pdf'):
        raise HTTPException(status_code=400, detail='Only PDF file allowed')

    #3 File type MIME validation
    if resume.content_type != 'application/pdf':
        raise HTTPException(status_code=400, detail='Invalid MIME type.')

    #4 Read uploaded resume
    content = await resume.read()

    #6 File size validation
    if len(content) > MAX_SIZE:
        raise HTTPException(status_code=413, detail='File size exceeded 2MB')

    #6 File signature validation
    if not content.startswith(b"%PDF-"):
        raise HTTPException(status_code=400, detail='File name missing.')

    #7 Generate unique file name with uuid4
    unique_filename = f"{uuid4().hex}.pdf"
    file_path = UPLOAD_DIR/unique_filename

    #8 Save file
    with open(file_path,'wb') as f:
        f.write(content)

    return {
            'message':'File saved successfully',
            'emplyee_id':emp_id,'emplyee_name':emp_name,
            'original_filename':resume.filename,
            'saved_filename':unique_filename,
            'file_size':len(content)
            }





