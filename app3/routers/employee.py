from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy.orm import Session
from app3.database import get_database_db
from app3 import models, schemas, utils, auth_HTTPBearer

router = APIRouter(
    tags = ['Employees']
)

#get all employees'
@router.get('/employees')
def get_emp(db:Session = Depends(get_database_db), current_user: int = Depends(auth_HTTPBearer.get_current_user)):
    emp = db.query(models.Employees).all()
    return emp


@router.post('/Post employee')
def add_emp(employ: schemas.Employees, db: Session = Depends(get_database_db), current_user: int = Depends(auth_HTTPBearer.get_current_user)):
    
    hashed_password = utils.hash(employ.password)
    employ.password = hashed_password

    
    new_emp = models.Employees(**employ.dict())
    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)
    return new_emp
