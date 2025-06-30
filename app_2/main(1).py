from fastapi import FastAPI, Depends, status, HTTPException, APIRouter
from app_2 import models, schemas
from app_2.database import engine, get_demo_db
from sqlalchemy.orm import Session
from pydantic import EmailStr
from app_2.config import settings 
# print(settings.database_username)
from app_2.router import blog, user, authentication


# from fastapi.openapi.docs import get_swagger_ui_html
# from fastapi.openapi.utils import get_openapi
# from fastapi import FastAPI
# app = FastAPI(docs_url=None, redoc_url=None, title="Blog Post API")
# @app.get("/docs", include_in_schema=False)
# async def custom_swagger_ui_html():
#     return get_swagger_ui_html(
#         openapi_url=app.openapi_url,
#         title="Blog API",
#         # swagger_favicon_url="https://fastapi.tiangolo.com/img/favicon.png",
#         init_oauth={},
#         swagger_ui_parameters={"persistAuthorization": False},  # 🛑 disables stored tokens
#     )

# @app.get("/openapi.json", include_in_schema=False)
# async def custom_openapi():
#     return get_openapi(title=app.title, version=app.version, routes=app.routes)



models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Blog API"
)

app.include_router(blog.router)
app.include_router(user.router)
app.include_router(authentication.router)

@app.get('/')
def get():
    return {"Hola! welcome to the fastapi, write /docs behind the https link to get access!!"}


# @app.get('/blogs')
# def get_blogs(db: Session = Depends(get_demo_db)):
#     blogs = db.query(models.BlogPost).all()
#     return blogs

# @app.post('/blog_post')
# def create_blog(blog: schemas.CreateBlog, db: Session = Depends(get_demo_db)):
#     new_post = models.BlogPost(**blog.dict())
#     db.add(new_post)
#     db.commit()    
#     db.refresh(new_post)

#     return new_post


# # @app.get('/blog/{id}',response_model=schemas.Blogs)
# @app.get('/blog/{id}')
# def get_blog_by_id(id: int, db: Session = Depends(get_demo_db)):
#     post = db.query(models.BlogPost).filter(models.BlogPost.id == id).first()
#     if not post:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"Blog with id {id} not found"
#         )
#     return post


# @app.put('/blog_update/{id}')
# def update_blog(id: int, updated_blog: schemas.CreateBlog, db: Session = Depends(get_demo_db)):
#     updated_blog= db.query(models.BlogPost).filter(models.BlogPost.id == id)

#     if updated_blog.first() is None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
#                             detail=f"blog with id {id} not found")

#     updated_blog.update(updated_blog.dict(), synchronize_session=False)
#     db.commit()
#     return update_blog

# @app.delete('/{id}')
# def delete_blog(id:int, db: Session = Depends(get_demo_db)):
#     delete_blog = db.query(models.BlogPost).filter(models.BlogPost.id == id)

#     if delete_blog.first() is None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
#                             detail=f"blog with id {id} not found")
#     delete_blog.delete(synchronize_session=False)
#     db.commit()
#     return {"Blog Deleted Successfully"}


# #update the specific field of the project
# @app.patch('/{id}')
# def update_specific(id: int, updated_project: schemas.PatchBlog, db: Session = Depends(get_demo_db)):

#     specific_updated_blog = db.query(models.BlogPost).filter(models.BlogPost.id == id)

#     if specific_updated_blog.first() is None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
#                             detail=f"Post with id : {id} does not exist")
    
#     specific_updated_blog.update(updated_project.dict(exclude_unset=True), synchronize_session=False)
#     db.commit()

#     return specific_updated_blog.first()


##########################################################################################################

# @app.get('/users')
# def get_users(db: Session = Depends(get_demo_db)):
#     users = db.query(models.User).all()
#     return users

# @app.post('/user_post')
# def create_user(user: schemas.CreateUser, db: Session = Depends(get_demo_db)):
#     new_user = models.User(**user.dict())
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user

# @app.get('/by-email/{email}')
# def get_user_by_email(email: EmailStr, db: Session = Depends(get_demo_db)):
#     get_user = db.query(models.User).filter(models.User.email == email).first()

#     if get_user is None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
#                             detail=f"Email {email} not found")
#     return get_user


# @app.patch('/update_partialy/{email}')
# def update_partial(email: EmailStr, updated_specific: schemas.PatchUser, db: Session = Depends(get_demo_db)):
#     update_specific = db.query(models.User).filter(models.User.email == email)

#     if update_specific.first() is None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
#                             detail=f"email with {email} not found")
#     update_specific.update(updated_specific.dict(exclude_unset=True), synchronize_session=False)
#     db.commit()

#     return update_specific.first()