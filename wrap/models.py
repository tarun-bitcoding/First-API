from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class User(Base):
    __tablename__ = "user_table"

    id = Column(Integer, primary_key=True, index=True)
    user_name = Column(String(100))
    information = Column(String(100))
    done = Column(Boolean, default=False)






# from sqlalchemy import Column, Integer, String, Boolean
# from database import engine
# from database import Base

# class UserDB(Base):
#     __tablename__ = "User_database"

#     id = Column(Integer, primary_key=True, index=True)
#     user_name = Column(String, index=True)
#     information = Column(String, nullable=True)
#     done = Column(Boolean, default=False)

# Base.metadata.create_all(bind=engine)

