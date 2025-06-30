from sqlalchemy import Column, Integer, String
from app_2.database import Base
from sqlalchemy.sql.expression import null
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.sql.expression import text

class BlogPost(Base):
    __tablename__ = "blogs_table"

    id = Column(Integer, primary_key=True, nullable=False)
    blog_title = Column(String, nullable=False)
    blog_discription = Column(String, nullable=False)
    create_at = Column(TIMESTAMP(timezone=True),
                       nullable=False, server_default=text('now()'))

class User(Base):
    __tablename__ = "user_table"

    id = Column(Integer, primary_key=True, nullable=False)
    email = Column(String, nullable=False, unique=True)
    password = Column(String, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True),
                        nullable=False, server_default=text('now()'))
    
#############################utils file replace with models###############################################
# from passlib.context import CryptContext

# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# def hash(password: str):
#     return pwd_context.hash(password)
 
# def verify(plain_password, hashed_password):
#     return pwd_context.verify(plain_password, hashed_password)


