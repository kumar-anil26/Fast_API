from fastapi import FastAPI, UploadFile,File,Form

app = FastAPI()

@app.post('/upload-form')
async def upload_form_data(employee_name : str = Form(...), resume:UploadFile = File(...)):
    return {'employee_name':employee_name,'resume':resume.filename}