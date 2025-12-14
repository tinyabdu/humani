from schemas import BlogCreate
from sqlalchemy.orm import Session
from models import Images, Blog
from uuid import UUID
from typing import List


class BlogServices:
    @staticmethod
    def create_blog(filenames: List, data: BlogCreate, db: Session):
        
        data = Blog(
            title=data.title,
            content=data.content,
            Author_name=data.author,
            category=data.category
        )
        db.add(data)
        db.commit()
        db.refresh(data)
        
        
        images = Images(
            blog_id=data.id,
            filename=filenames
        )
        db.add(images)
        db.commit()
        return data
    
    
    @staticmethod
    def blog_id(blog_id: UUID, db: Session):
        return db.query(Blog).filter(Blog.id == blog_id).first()
    
    @staticmethod
    def delete_account(blog_id: UUID, db: Session):
        user = db.query(Blog).filter(Blog.id == blog_id).first()
        if not user:
            raise ValueError("user not found")
        
        db.delete(user)
        db.commit()
        
        
blog_service = BlogServices()