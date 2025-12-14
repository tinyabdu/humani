from pydantic import BaseModel, UUID4


class BlogBase(BaseModel):
    title: str
    content: str
    category: str
    

class BlogCreate(BlogBase):
    author: str
    
    
    