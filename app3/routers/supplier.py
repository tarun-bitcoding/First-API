from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy.orm import Session
from app3.database import get_database_db
from app3 import models, schemas, auth_HTTPBearer

router = APIRouter(
    tags = ['Suppliers']
)

#get all Suppliers'
@router.get('/Suppliers')
def get_supp(db:Session = Depends(get_database_db)):
    supps = db.query(models.Categories).all()
    return supps

#post Supplier'
@router.post('/Post Catagory')
def add_supp(supplier: schemas.Suppliers, db: Session = Depends(get_database_db),
             current_user: int = Depends(auth_HTTPBearer.get_current_user)):

    new_supp = models.Suppliers(**supplier.dict())
    db.add(new_supp)
    db.commit()
    db.refresh(new_supp)
    return new_supp


#for update the supplier
@router.put('/update supplier/{SupplierID}')
def update_supplier(SupplierID: int, updated_supplier: schemas.Suppliers, 
                db: Session = Depends(get_database_db), 
                current_user: int = Depends(auth_HTTPBearer.get_current_user)):
    updated_supp= db.query(models.Suppliers).filter(models.Suppliers.SupplierID == SupplierID)

    if updated_supp.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"category with id {SupplierID} not found")

    updated_supp.update(updated_supplier.dict(), synchronize_session=False)
    db.commit()
    return updated_supp