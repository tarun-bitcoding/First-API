from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class ProjectBase(BaseModel):
    title: str
    content: str
    published: bool = True

class CreateProject(ProjectBase):
    pass

class Project(BaseModel):
    id: int
    title: str
    content: str
    published: bool
    created_at: datetime

    class Config:
        orm_mode = True


class PatchProject(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    published: Optional[bool] = None

    class Config:
        orm_mode = True


##################################--for user.py (user create)--########################################

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        orm_mode = True


###################################--for auth.py (user login)--########################################

class UserLogin(BaseModel):
    # email: EmailStr
    username: str
    password: str


##############################--for oauth2.py (JWT token)--#############################################

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[int] = None 