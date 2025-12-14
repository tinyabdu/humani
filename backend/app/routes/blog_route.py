from fastapi import APIRouter, Depends, status, File, UploadFile, Form
from sqlalchemy.orm import Session
from database import get_db
from typing import Annotated, List
from uuid import UUID
from schemas import BlogCreate
from services import blog_service



router = APIRouter(
    prefix="/blog",
    tags=["blog"]
)


@router.post("/add-blog", status_code=status.HTTP_201_CREATED)
async def create_blog(payload: Annotated[BlogCreate, Form(...)], db: Annotated[Session, Depends(get_db)], files: Annotated[List[UploadFile], File(...)]):
    return blog_service.create_blog(files, payload, db)

@router.put("/update-blog/{blog_id}")
async def update_blog(blog_id: UUID, db: Annotated[Session, Depends(get_db)]):
    pass

@router.delete("/delete-blog/{blog_id}")
async def delete_blog(blog_id: UUID, db: Annotated[Session, Depends(get_db)]):
    pass

@router.get("/get-blogs")
async def get_all(db: Annotated[Session, Depends(get_db)]):
    pass 

@router.get("/blog/{blog_id}")
async def get_blog(blog_id: UUID, db: Annotated[Session, Depends(get_db)]):
    pass
