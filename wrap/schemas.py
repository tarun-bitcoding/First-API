from pydantic import BaseModel
from typing import Optional

# For creating a user
class UserCreate(BaseModel):
    user_name: str
    information: str

# For reading/returning a user (response model)
class UserOut(BaseModel):
    id: int
    user_name: str
    information: str
    done: bool

    class Config:
        from_attributes = True  # Important for SQLAlchemy model conversion

# For partial updates (PATCH)
class UserUpdate(BaseModel):
    user_name: Optional[str] = None
    information: Optional[str] = None
    done: Optional[bool] = None
