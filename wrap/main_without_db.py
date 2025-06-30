from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    id : int
    user_name : str
    user_info : str

list = []

@app.get('/')
def show_user():
    return list


@app.post('/')
def create_user(user: User):
    list.append(user)
    return {'message': 'user created successfully'}

@app.put('/{user_id}')
def update_user(user_id: int, updated_user: User):
    for i, user in enumerate(list):
        if user.id == user_id:
            list[i] = updated_user
            return {'message': 'your user has been updated'}
    return {'message': 'Fail to update user'}

@app.delete('/{user_id}')
def delete_user(user_id : int):
    global list
    list = [user for user in list if user.id != user_id]
    return {'message': 'user deleted successfully'}









import app.schemas as schemas,models
from models import Base
from sqlalchemy.orm import Session
from app.database import engine, SessionLocal
from fastapi import FastAPI, Depends, HTTPException

# Create tables if not exists
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/users", response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = models.User(user_name=user.user_name, information=user.information)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.get("/users", response_model=list[schemas.UserOut])
def read_users(db: Session = Depends(get_db)):
    return db.query(models.User).all()

@app.get("/users/{user_id}", response_model=schemas.UserOut)
def read_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.put("/users/{user_id}", response_model=schemas.UserOut)
def update_user(user_id: int, user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    db_user.user_name = user.user_name
    db_user.information = user.information
    db.commit()
    db.refresh(db_user)
    return db_user

@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()
    return {"message": "User deleted successfully"}