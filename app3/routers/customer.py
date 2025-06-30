from fastapi import FastAPI, Depends, status, HTTPException, APIRouter
from sqlalchemy.orm import Session
from app3.database import get_database_db
from app3 import models, schemas, auth_HTTPBearer

router = APIRouter(tags=['Customers'])

#get all Customers'
@router.get('/customers')
def get_cust(db:Session = Depends(get_database_db)):
    customers = db.query(models.Customers).all()
    return customers

#post Customer'
@router.post('/Post Customer')
def add_cust(cust: schemas.Customers, db: Session = Depends(get_database_db), current_user: int = Depends(auth_HTTPBearer.get_current_user)):

    new_cust = models.Customers(**cust.dict())
    db.add(new_cust)
    db.commit()
    db.refresh(new_cust)
    return new_cust

#for update the blog by id
@router.put('/update Customer/{CustomerID}')
def update_customer(CustomerID: int, updated_customer: schemas.Customers, 
                db: Session = Depends(get_database_db), 
                current_user: int = Depends(auth_HTTPBearer.get_current_user)):
    updated_cust= db.query(models.BlogPost).filter(models.Customers.CustomerID == CustomerID)

    if updated_cust.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"blog with id {id} not found")

    updated_cust.update(updated_customer.dict(), synchronize_session=False)
    db.commit()
    return updated_cust


