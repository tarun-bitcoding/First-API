from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy.orm import Session
from app3.database import get_database_db
from app3 import models, schemas, auth_HTTPBearer

router = APIRouter(
    tags = ['Products']
)

#get all products'
@router.get('/products')
def get_prod(db:Session = Depends(get_database_db)):
    prod = db.query(models.Products).all()
    return prod

#post product'
@router.post('/Post product')
def add_product(product: schemas.Products, db: Session = Depends(get_database_db),
                current_user: int = Depends(auth_HTTPBearer.get_current_user)):

    new_prod = models.Products(**product.dict())
    db.add(new_prod)
    db.commit()
    db.refresh(new_prod)
    return new_prod

#for update the product
@router.put('/update product/{ProductID}')
def update_product(ProductID: int, updated_supplier: schemas.Shippers, 
                db: Session = Depends(get_database_db), 
                current_user: int = Depends(auth_HTTPBearer.get_current_user)):
    updated_prod= db.query(models.Products).filter(models.Products.ProductID == ProductID)

    if updated_prod.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"product with id {ProductID} not found")

    updated_prod.update(updated_supplier.dict(), synchronize_session=False)
    db.commit()
    return updated_prod