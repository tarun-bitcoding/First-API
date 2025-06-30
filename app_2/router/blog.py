from fastapi import Depends, status, HTTPException, APIRouter
from sqlalchemy.orm import Session
from app_2.database import get_demo_db
from app_2 import models, schemas, auth_HTTPBearer

router = APIRouter(
    prefix='/PostBlog',
    tags=['Post Blogs']
)

#get the all blogs
@router.get('/blogs')
def get_blogs(db: Session = Depends(get_demo_db)):
    blogs = db.query(models.BlogPost).all()
    return blogs


#post the new blog
@router.post('/blog_post')
def create_blog(blog: schemas.CreateBlog, db: Session = Depends(get_demo_db), 
                current_user: int = Depends(auth_HTTPBearer.get_current_user)):
    new_post = models.BlogPost(**blog.dict())
    db.add(new_post)
    db.commit()    
    db.refresh(new_post)

    return new_post


#for get the blog by thier id
# @app.get('/blog/{id}',response_model=schemas.Blogs)
@router.get('/blog/{id}')
def get_blog_by_id(id: int, db: Session = Depends(get_demo_db), 
                   current_user: int = Depends(auth_HTTPBearer.get_current_user)):
    post = db.query(models.BlogPost).filter(models.BlogPost.id == id).first()
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Blog with id {id} not found"
        )
    return post


#for update the blog by id
@router.put('/blog_update/{id}')
def update_blog(id: int, updated_blog: schemas.CreateBlog, 
                db: Session = Depends(get_demo_db), 
                current_user: int = Depends(auth_HTTPBearer.get_current_user)):
    updated_blog= db.query(models.BlogPost).filter(models.BlogPost.id == id)

    if updated_blog.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"blog with id {id} not found")

    updated_blog.update(updated_blog.dict(), synchronize_session=False)
    db.commit()
    return update_blog


#for delete the blog by id
@router.delete('/{id}')
def delete_blog(id:int, 
                db: Session = Depends(get_demo_db), 
                current_user: int = Depends(auth_HTTPBearer.get_current_user)):
    delete_blog = db.query(models.BlogPost).filter(models.BlogPost.id == id)

    if delete_blog.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"blog with id {id} not found")
    delete_blog.delete(synchronize_session=False)
    db.commit()
    return {"Blog Deleted Successfully"}


#update the specific field of the project
@router.patch('/{id}')
def update_specific(id: int, updated_project: schemas.PatchBlog, 
                    db: Session = Depends(get_demo_db), 
                    current_user: int = Depends(auth_HTTPBearer.get_current_user)):

    specific_updated_blog = db.query(models.BlogPost).filter(models.BlogPost.id == id)

    if specific_updated_blog.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Post with id : {id} does not exist")
    
    specific_updated_blog.update(updated_project.dict(exclude_unset=True), synchronize_session=False)
    db.commit()

    return specific_updated_blog.first()
