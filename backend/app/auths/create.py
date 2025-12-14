from schemas import UserCreate 
from database import get_db 
from sqlalchemy.orm import Session
from typing import Annotated
from models import User
from pydantic import EmailStr
from uuid import UUID
from config import hash_password


class UserServices:
    @staticmethod
    def create_account(data: UserCreate, db: Session):
        data = User(
            username=data.username,
            email=data.email,
            password=hash_password(data.password)
        )
        
        db.add(data)
        db.commit()
        db.refresh(data)
        return data
    
    @staticmethod
    def email(user_email: EmailStr, db: Session):
        return db.query(User).filter(User.email == user_email).first()
    
    @staticmethod
    def user_id(user_id: UUID, db: Session):
        return db.query(User).filter(User.id == user_id).first()
    
    @staticmethod
    def delete_account(user_id: UUID, db: Session):
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise ValueError("user not found")
        
        db.delete(user)
        db.commit()
        
        
user_service = UserServices()