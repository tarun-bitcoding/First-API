from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Update with your own credentials
DATABASE_URL = "postgresql://postgres:0202@localhost/crud_database"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

Base = declarative_base()

#for getting/open the database (dependency)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



# from sqlalchemy import create_engine
# from sqlalchemy.ext.declarative import declarative_base
# from sqlalchemy.orm import sessionmaker


# DATABASE_URL = 'sqlite:///user_database.db'

# engine = create_engine(DATABASE_URL, connect_args={'check_same_thread':False})
# SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)
# Base = declarative_base()

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()