from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy.orm import Session
from app3.database import get_database_db
from app3 import models, schemas, auth_HTTPBearer

router = APIRouter(
    tags = ['Shippers']
)

#get all shippers'
@router.get('/Shippers')
def get_shipper(db:Session = Depends(get_database_db)):
    shipps = db.query(models.Shippers).all()
    return shipps

#post shipper'
@router.post('/Post Shipper')
def add_supp(shipper: schemas.Shippers, db: Session = Depends(get_database_db), 
             current_user: int = Depends(auth_HTTPBearer.get_current_user)):

    new_shipp = models.Shippers(**shipper.dict())
    db.add(new_shipp)
    db.commit()
    db.refresh(new_shipp)
    return new_shipp

#for update the Shipper
@router.put('/update Shipper/{ShipperID}')
def update_shipper(ShipperID: int, updated_supplier: schemas.Shippers, 
                db: Session = Depends(get_database_db), 
                current_user: int = Depends(auth_HTTPBearer.get_current_user)):
    updated_ship= db.query(models.Shippers).filter(models.Shippers.ShipperID == ShipperID)

    if updated_ship.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"category with id {ShipperID} not found")

    updated_ship.update(updated_supplier.dict(), synchronize_session=False)
    db.commit()
    return updated_ship