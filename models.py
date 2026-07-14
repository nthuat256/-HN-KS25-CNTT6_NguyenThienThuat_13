from sqlalchemy import Column,Integer,String
from database import Base

class patient(Base):
    id =Column(Integer,primary_key=True,index=True,autoincrement=True)
    full_name=Column(String(50),nullable=False)
    phone_number=Column(String(50),unique=True,nullable=False)
    address=Column(String(50),nullable=False)
    insurance_type=Column(String(50),nullable=False)