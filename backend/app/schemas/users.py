from pydantic import BaseModel, EmailStr
from uuid import uuid4

class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    password: str 
    
    