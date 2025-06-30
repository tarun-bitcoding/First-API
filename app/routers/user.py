from fastapi import status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from pydantic import EmailStr
from app import models, schemas, utils
from app.database import get_db

router = APIRouter(
    prefix="/user",
    tags=["User"]
)

#create user
@router.post('/', status_code=status.HTTP_201_CREATED)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):

    hashed_password = utils.hash(user.password)
    user.password = hashed_password
    
    new_user = models.User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


#get user
@router.get('/by-email/{email}', response_model=schemas.UserOut)
def get_user_by_email(email: EmailStr, db: Session = Depends(get_db)):
    get_user= db.query(models.User).filter(models.User.email == email).first()
    if not get_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"emails {email} was not found"
        )
    return get_user

#get user by id
@router.get('/by-id/{id}', response_model=schemas.UserOut)
def get_user(id: int, db: Session = Depends(get_db)):
    get_user = db.query(models.User).filter(models.User.id == id).first()
    if not get_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"user with id {id} was not found"
        )
    return get_user