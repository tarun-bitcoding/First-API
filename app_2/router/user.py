from fastapi import status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from pydantic import EmailStr
from app_2.database import get_demo_db
from app_2 import models, schemas, utils, auth_HTTPBearer
from app_2.utils import hash

router = APIRouter(
    prefix='/user',
    tags=['User']
)

@router.get('/')
def get_users(db: Session = Depends(get_demo_db)):
    users = db.query(models.User).all()
    return users

@router.post('/add_user')
def create_user(user: schemas.CreateUser, db: Session = Depends(get_demo_db), current_user: int = Depends(auth_HTTPBearer.get_current_user)):
    
    hashed_password = utils.hash(user.password)
    user.password = hashed_password
    
    new_user = models.User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get('/by-email/{email}')
def get_user_by_email(email: EmailStr, db: Session = Depends(get_demo_db), 
                      current_user: int = Depends(auth_HTTPBearer.get_current_user)):
    get_user = db.query(models.User).filter(models.User.email == email).first()

    if get_user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Email {email} not found")
    return get_user


@router.delete('/delete_user/{email}')
def delete_user(email:EmailStr, db: Session = Depends(get_demo_db),
                current_user: int = Depends(auth_HTTPBearer.get_current_user)):
    delete_user = db.query(models.User).filter(models.User.email == email)

    if delete_user.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"user with {email} not found")
    
    delete_user.delete(synchronize_session=False)
    db.commit()
    return {"User Deleted!"}



@router.patch('/update_partialy/{email}')
def update_partially(email: EmailStr, updated_specific: schemas.PatchUser, 
                     db: Session = Depends(get_demo_db), 
                     current_user: int = Depends(auth_HTTPBearer.get_current_user)):
    update_specific = db.query(models.User).filter(models.User.email == email)

    if update_specific.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"email with {email} not found")
    update_specific.update(updated_specific.dict(exclude_unset=True), synchronize_session=False)
    db.commit()

    return update_specific.first()