from fastapi import APIRouter, Depends, status, HTTPException
from database import get_db
from sqlalchemy.orm import Session 
from typing import Annotated
from schemas import UserCreate
from uuid import UUID
from auths import user_service, auth_service

router = APIRouter(
    prefix="/auth",
    tags=["user"]
)

@router.post("/forget-password")
async def forget_password():
    pass

@router.delete("/delete-account/{user_id}")
async def delete_account(user_id: UUID, db: Annotated[Session, Depends(get_db)]):
    user = user_service.user_id(user_id, db)
    if not user:
        raise HTTPException(
            status_code=404,
            detail="user not found"
        )
    return user_service.delete_account(user_id, db)
    

@router.put("/update-account/{user_id}")
async def update_account():
    pass

@router.get("/user/{user_id}")
async def get_account():
    pass

@router.get("/all-accounts")
async def all_users():
    pass