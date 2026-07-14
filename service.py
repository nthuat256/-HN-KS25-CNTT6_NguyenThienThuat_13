from models import patient
from fastapi import HTTPException
import schemas

def get_home(db):
    return {
        'message':'API đang chạy'
    }
def get_all_patient(db):
    return db.query(patient).all()

def get_patient_by_id(db,id:int):
    patients=db.query(patient).filter(patients.id==id)
    if not patients:
        raise HTTPException(status_code=404,detail='Không tìm thấy bệnh nhân')
    return patients
def delete_patient(db,id:int):
    patients=db.query(patient).filter(patients.id==id)
    if not patients:
        raise HTTPException(status_code=404,detail='Không tìm thấy bệnh nhân')
    db.detele(patients)
    db.commit()
    return {
        'message':'đã xóa bệnh nhân',
        'data':patients
    }
def post_patient(db):
    new_patients=db.query(**patient.model_dump())
    if not new_patients:
        raise HTTPException(status_code=404,detail='không tìm thấy')
    
def search_patients(db):
    return 
    
