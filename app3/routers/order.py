from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy.orm import Session
from app3.database import get_database_db
from app3 import models, schemas, auth_HTTPBearer

router = APIRouter(
    tags = ['Orders']
)

#get all orders'
@router.get('/orders')
def get_prod(db:Session = Depends(get_database_db)):
    orders = db.query(models.Orders).all()
    return orders

#post order'
@router.post('/Post Order') 
def add_order(order: schemas.Orders, db: Session = Depends(get_database_db),
              current_user: int = Depends(auth_HTTPBearer.get_current_user)):

    new_order = models.Orders(**order.dict())
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order


#for update the product
@router.put('/update product/{OrderID}')
def update_product(OrderID: int, updated_supplier: schemas.Orders, 
                db: Session = Depends(get_database_db), 
                current_user: int = Depends(auth_HTTPBearer.get_current_user)):
    updated_order= db.query(models.Orders).filter(models.Orders.OrderID == OrderID)

    if updated_order.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"product with id {OrderID} not found")

    updated_order.update(updated_supplier.dict(), synchronize_session=False)
    db.commit()
    return updated_order
