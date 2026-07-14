from pydantic import BaseModel,Field

class Patient(BaseModel):
    full_name:str=Field(...,min_length=1)
    phone_number:str=Field(...,min_length=1,max_length=10)
    address:str=Field(...,min_length=1)
    insurance_type:str=Field(...,min_length=1)