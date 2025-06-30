from fastapi import status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
# from pydantic import EmailStr

from app import models, schemas, oauth2
from app.database import get_db

router = APIRouter(
    prefix="/ProjectPost",
    tags=["PostProject"]
)


@router.get('/')
def get_project_posts(db: Session = Depends(get_db)):
    posts = db.query(models.ProjectPost).all()
    return posts


#post into the ProjectPost 
@router.post('/', status_code=status.HTTP_201_CREATED, response_model=schemas.Project)
#(get_current_user) is set the authentication on post operation 
def create_project_posts(project: schemas.CreateProject, db: Session = Depends(get_db), user_id: int = Depends(oauth2.get_current_user)):
    print(user_id)
    new_post = models.ProjectPost(**project.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


#get the single by their id
@router.get('/{id}', response_model=schemas.Project)
def get_one_post(id: int, db: Session = Depends(get_db)):
    post = db.query(models.ProjectPost).filter(models.ProjectPost.id == id).first()
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post with id {id} was not found"
        )
    return post


#delete the post by id
@router.delete('/{id}')
def delete_post(id: int, db: Session = Depends(get_db)):
    delete_post = db.query(models.ProjectPost).filter(models.ProjectPost.id == id)

    if delete_post.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Post with id: {id} does not exist")
    
    delete_post.delete(synchronize_session=False)
    db.commit()
    return {"Project Deleted Successfully."}


#update the project by id 
@router.put('/{id}', response_model=schemas.Project)
def update_post(id: int, updated_project: schemas.CreateProject, db: Session = Depends(get_db)):

    updated_post = db.query(models.ProjectPost).filter(models.ProjectPost.id == id)

    if updated_post.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Post with id: {id} does not exist")
    updated_post.update(updated_project.dict(), synchronize_session=False)
    db.commit()
    return updated_post.first()


#update the specific field of the project
@router.patch('/{id}', response_model=schemas.Project)
def update_specific(id: int, updated_project: schemas.PatchProject, db: Session = Depends(get_db)):

    specific_updated_post = db.query(models.ProjectPost).filter(models.ProjectPost.id == id)

    if specific_updated_post.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Post with id : {id} does not exist")
    
    specific_updated_post.update(updated_project.dict(exclude_unset=True), synchronize_session=False)
    db.commit()

    return specific_updated_post.first()