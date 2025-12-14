from jose import JWTError, jwt
from fastapi import Depends, HTTPException, status
from datetime import datetime, timedelta
from uuid import UUID
from auths import user_service
from typing import Optional
from config import settings






SECRET_KEY = settings.SECRET_KEY
ALGORITHM = settings.ALGORITHM
REFRESH_TOKEN_EXPIRE_DAYS = settings.REFRESH_TOKEN_EXPIRE_DAYS
ACCESS_TOKEN_EXPIRE = settings.ACCESS_TOKEN_EXPIRE





class Auth:
    
    @staticmethod
    def create_token(data: dict, expires_delta:  Optional[timedelta] = None) -> str:
        to_encode = {
            k: (str(v) if isinstance(v, UUID) else v)
            for k, v in data.items()
        }
        expire =  datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE))
        to_encode.update({"exp": expire})
        return jwt.encode(to_encode, key=SECRET_KEY, algorithm=ALGORITHM)
    
    @staticmethod
    def create_refresh_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
        expire = datetime.utcnow() + (expires_delta or timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS))
        to_encode = {
            k: (str(v) if isinstance(v, UUID) else v)
             for k, v in data.items()
        }
        to_encode.update({"exp": expire, "type": "refresh"})
        encoded = jwt.encode(to_encode, key=SECRET_KEY, algorithm=ALGORITHM)
        return encoded
    
    @staticmethod
    def verify_access_token(token: str):
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            user_id = payload.get("sub")
        
            if user_service.user_id is None:
                raise HTTPException(
                    status_code=404,
                    detail="user not found"
                )
            return user_id
        except JWTError as e:   
            raise ValueError(f"Token validation error: {str(e)}")
        
 
 
auth_service = Auth()