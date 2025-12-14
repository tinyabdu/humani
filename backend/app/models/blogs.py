from sqlalchemy import Column, String, Integer, UUID, DateTime, Boolean, Float, ForeignKey, Text
from sqlalchemy.orm import relationship, Mapped, mapped_column
from database import Base
from datetime import datetime
import uuid



class Blog(Base):
    
    __tablename__ = "blogs"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title: Mapped[str] = mapped_column(Text, unique=True, index=True, nullable=False)
    content: Mapped[str] = mapped_column(Text, unique=True, index=True, nullable=False)
    category: Mapped[str] = mapped_column(String(50))
    Author_name: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    published_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    
class   Images(Base):
    
    __tablename__ = "images"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    blog_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("blogs.id"))
    filename: Mapped[str] = mapped_column(String(200), unique=True, index=True, nullable=False)