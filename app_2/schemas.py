from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class BlogPost(BaseModel):
    # id : int
    blog_title : str
    blog_discription : str
    # created_at: datetime

class CreateBlog(BlogPost):
    pass

class Blogs(BaseModel):
    id: int
    blog_title : str
    blog_discription: str
    created_at: datetime

    class Config:
        from_attributes = True

class PatchBlog(BaseModel):
    id : Optional[int] = None
    blog_title: Optional[str] = None
    blog_discription: Optional[str] = None
    
    class Config:
        from_attributes = True


######################################--schemas class for user.py--########################################

class CreateUser(BaseModel):
    email: EmailStr
    password: str

class OutUser(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        from_attributes = True

class PatchUser(BaseModel):
    email: Optional[EmailStr] = None
    password: Optional[str] = None

    class Config:
        from_attributes = True

################################################################################

# class UserLogin():
#     email: EmailStr
#     password: str
class UserLogin(BaseModel):
    email: EmailStr
    password: str

##############################################################################


class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[int] = None 