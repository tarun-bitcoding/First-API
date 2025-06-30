from fastapi import FastAPI, Response, status, HTTPException, Depends
from psycopg2.extras import RealDictCursor
from pydantic import BaseModel
from fastapi.params import Body
from typing import Optional
from random import randrange 
import psycopg2
import time

import models
from app.database import engine, SessionLocal, get_db

#create a table "project_table" in postgresql 
models.Base.metadata.create_all(bind=engine)

#create fastapi app
app = FastAPI()


class Post(BaseModel):
    title: str
    content: str
    published: bool = True


while True:
    try:
        conn = psycopg2.connect(host='localhost', database='Fastapi_db', user='postgres', 
                                password='0202', cursor_factory=RealDictCursor)
        cursor = conn.cursor()
        print("Database connection successfull.")
        break
    except Exception as error:
        print("Fail to connect the database!")
        print("Error:", error)
        time.sleep(2)

my_post = []
# my_post = [{"title":"post-1", "content":"content of post-1", "id": 1},
#            {"title":"post-2", "content":"content of post-1", "id": 2}]

def find_post(id: int):
     for p in my_post:
          if p['id'] == id:
               return p     
def find_index_post(id: int):
    for i, p in enumerate(my_post):
        if p['id'] == id:
            return i
    return None

               

@app.get('/')
def get():
    return {"message": "hello, Welcome! Write docs behind the link to get FastAPI"}


# get the all post from "post_table"
@app.get('/posts')
def get_posts():
    cursor.execute(""" SELECT * FROM post_table """)
    posts = cursor.fetchall()
    return {"info": posts}


# post the content into "post_table"
@app.post('/posts')
def create_posts(post: Post):
    cursor.execute(""" INSERT INTO post_table (title, content, published, rating) VALUES (%s, %s, %s, %s) RETURNING * """, 
                   (post.title, post.content, post.published, post.rating))
    new_post = cursor.fetchall()
    conn.commit()
    return {"data": new_post}


#get the one/specific post from the "post_table"     
@app.get('/posts/{id}')
def get_post(id: int):
    try:
        # cursor.execute("SELECT * FROM post_table WHERE ID = %s", (id,))
        cursor.execute("SELECT * FROM post_table WHERE id = %s", (id,))
        print(f"Query executed for id: {id}, fetching post now...")
        post = cursor.fetchone()  # Get exactly one row

        if not post:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Post with id {id} was not found"
            )
        return {"One post detail": post}
    
    except Exception as e:
        print("🔥 Internal Server Error:", e)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unexpected error occurred while retrieving the post"
        )


#delete the post by id
@app.delete('/posts/{id}')
def delete_post(id: int):
    cursor.execute(""" DELETE FROM post_table WHERE id = %s RETURNING * """, (id,))
    deleted_post = cursor.fetchone()
    conn.commit()
    if deleted_post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Post with id: {id} does not exist")
    return Response(status_code=status.HTTP_204_NO_CONTENT)


