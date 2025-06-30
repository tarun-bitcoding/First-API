import utils.clients
import utils.http_session
import utils.transport
import utils.session
from fastapi import FastAPI, Response, status, HTTPException, Depends
from psycopg2.extras import RealDictCursor
from pydantic import BaseModel
from fastapi.params import Body
from typing import Optional
from random import randrange 
import psycopg2
import time

from app import models, schemas, utils
from app.database import engine, get_db
from sqlalchemy.orm import Session
from pydantic import EmailStr
from app.routers import post, user, auth
# from typing import List (response_model=List[schemas.Project]) in get_all

#create a table "project_table" in postgresql 
models.Base.metadata.create_all(bind=engine)

#create fastapi app
app = FastAPI(
    title="QuickPost API",
    description="This is a fantastic API that does amazing post about the company's projects!"
    )

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
               

@app.get('/', tags=["Project Post"])
def get():
    return {"message": "hello, Welcome! Write docs behind the link to get FastAPI"}

















###############################################################################################################################################




















# while True:
#     try:
#         conn = psycopg2.connect(host='localhost', database='Fastapi_db', user='postgres', 
#                                 password='0202', cursor_factory=RealDictCursor)
#         cursor = conn.cursor()
#         print("Database connection successfull.")
#         break
#     except Exception as error:
#         print("Fail to connect the database!")
#         print("Error:", error)
#         time.sleep(2)

# my_post = []

# def find_post(id: int):
#      for p in my_post:
#           if p['id'] == id:
#                return p     
# def find_index_post(id: int):
#     for i, p in enumerate(my_post):
#         if p['id'] == id:
#             return i
#     return None







# @app.post('/posts')
# def create_posts(post: Post):
#     # print(new_post)
#     # print(new_post.dict())
#     post_dict = post.dict()
#     post_dict['id'] = 
#     my_post.append(post_dict)
#     return {"data": post_dict}

# @app.delete('/posts/{id}')
# def delete_post(id: int):
#      index = find_index_post(id)
#      if index == None:
#           raise HTTPException(status_code=status.HTTP_204_NO_CONTENT,
#                               details=f"post with id: {id} does not exist")
#      my_post.pop(index)
#      return Response(status_code=status.HTTP_204_NO_CONTENT)

# @app.put('/posts/{id}')
# def update_post(id: int, post: Post):
#     for i, p in enumerate(my_post):
#         if p.id == id:
#             p[i] = post
#             return {'message':'post updated'}
#     return {'message':'fail to update post'}