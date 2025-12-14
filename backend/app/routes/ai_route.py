from fastapi import APIRouter, Depends, status, HTTPException
from database import get_db
from sqlalchemy.orm import Session 
from typing import Annotated
from uuid import UUID


router = APIRouter(
    prefix="/auth",
    tags=["AI"]
)


@router.post("/ask")
async def prompt():
    pass