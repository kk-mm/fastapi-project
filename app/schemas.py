from pydantic import BaseModel, EmailStr
from datetime import datetime

class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True

class PostCreate(PostBase):
    pass

class Post(PostBase):
    id: int
    created_at: datetime

    class config:
        orm_mode = True

class UserBase(BaseModel):
    email: EmailStr
    
class CreateUser(UserBase):
    password: str
    
class UserOut(UserBase):
    id: int
    created_at: datetime

    class config:
        orm_mode = True

class UserLogin(UserBase):
    password: str