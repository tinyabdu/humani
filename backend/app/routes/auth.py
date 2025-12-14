from fastapi import APIRouter, Depends, status, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from database import get_db
from sqlalchemy.orm import Session 
from typing import Annotated
from schemas import UserCreate
from auths import user_service, auth_service
from config import verify_password

router = APIRouter(
    prefix="/auth",
    tags=["user"]
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def authenticate(db: Session, email, password):
    user = user_service.email(email, db)
    if not user:
        return False
    if not verify_password(password, user.password):
        return False
    return user


@router.post("/create-account", status_code=status.HTTP_201_CREATED)
async def signup(data: UserCreate, db: Annotated[Session, Depends(get_db)]):
    if user_service.email(data.email, db):
        raise HTTPException(
            status_code=404,
            detail="account already exits"
        )
    return user_service.create_account(data, db)
    

@router.post("/login")
async def login(payload: Annotated[OAuth2PasswordRequestForm, Depends()], db: Annotated[Session, Depends(get_db)]):
    user = authenticate(db, payload.username, payload.password)
    if not user: 
        raise HTTPException(
            status_code=404,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = auth_service.create_token(data={"sub": user.id})
    refresh_token = auth_service.create_refresh_token(data={"sub": user.id})
    return {"access_token": access_token, "refresh_token": refresh_token, "token_type": "bearer"}