from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy.orm import Session
from app3.database import get_database_db
from app3 import models, schemas, auth_HTTPBearer

router = APIRouter(
    tags = ['Categories']
)

#get all Categories'
@router.get('/Categories')
def get_cust(db:Session = Depends(get_database_db)):
    categories = db.query(models.Categories).all()
    return categories


@router.post('/Post category')
def add_catagory(category: schemas.Categories, db: Session = Depends(get_database_db),
                 current_user: int = Depends(auth_HTTPBearer.get_current_user)):
     new_cate = models.Categories(**category.dict())
     db.add(new_cate)
     db.commit()
     db.refresh(new_cate)
     return new_cate

#for update the category
@router.put('/update category/{CategoryID}')
def update_category(CategoryID: int, updated_category: schemas.Categories, 
                db: Session = Depends(get_database_db), 
                current_user: int = Depends(auth_HTTPBearer.get_current_user)):
    updated_cate= db.query(models.Categories).filter(models.Categories.CategoryID == CategoryID)

    if updated_cate.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"category with id {CategoryID} not found")

    updated_cate.update(updated_category.dict(), synchronize_session=False)
    db.commit()
    return updated_cate
