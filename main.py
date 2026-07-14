from fastapi import FastAPI,Depends
from sqlalchemy import engine,Base,get_db
from sqlalchemy.orm import Session
import service
import schemas

Base.metadata.create_engine=engine
app = FastAPI()


@app.get('/')
def get_home(db:Session=Depends(get_db)):
    return service.get_home(db)

@app.get('/pattients')
def get_all_patient(db:Session=Depends(get_db)):
    return service.get_all_patient(db)

@app.get('/patients/{patient_id}')
def get_patient_id(db:Session=Depends(get_db)):
    return service.get_patient_by_id(db)
@app.delete('/patient/{patient_id}')
def delete_patient(db:Session=Depends(get_db)):
    return service.delete_patient(db)
@app.post('/patient')
def post_patient(db:Session=Depends(get_db)):
    return service.post_patient(db)
