from fastapi import Depends, HTTPException, status, APIRouter
from sqlalchemy.orm import Session

from app_2 import models, schemas, auth_HTTPBearer, utils
from app_2.database import get_demo_db


router = APIRouter(tags=['Authentiaction'])


#for login in fast api and generate the token
@router.post('/Login', response_model=schemas.Token)
def login(user_credentials: schemas.UserLogin, db: Session = Depends(get_demo_db)):
    #check the entered email with user registered email 
    user = db.query(models.User).filter(models.User.email == user_credentials.email).first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail=f"Invalid Credentials")
    if not utils.verify(user_credentials.password, user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, 
                            detail=f"Invalid Credential")
    
    #create a token
    access_token = auth_HTTPBearer.create_access_token(data={"user_id": user.id})

    return {"access_token": access_token, "token_type": "bearer"}