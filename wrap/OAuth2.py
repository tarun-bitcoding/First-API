# from fastapi import FastAPI

# # Response, status, HTTPException
# # from psycopg2.extras import RealDictCursor
# # from fastapi.params import Body
# # from pydantic import BaseModel
# # from typing import Optional
# # from random import randrange 
# # import psycopg2
# # import time

# app = FastAPI()


# @app.get('/')
# def get():
#     return {"Hello, welcome."}


from typing import Annotated
from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordBearer

app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

@app.get("/items/")
async def read_items(token: Annotated[str, Depends(oauth2_scheme)]):
    return {"token": token}



