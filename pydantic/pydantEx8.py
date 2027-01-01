from typing import Annotated
from fastapi import FastAPI,Depends

app = FastAPI()
count = 0
def test():
    global count
    print('Test is running')
    count+=1
    return count

@app.get('/employee')
def test(db1:Annotated[str:,Depends(test)],
         db2: Annotated[str,Depends(test,use_cache=False)]):
    return {'db1':db1,'db2':db2}

