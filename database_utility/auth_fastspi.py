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
from pydantic import BaseModel
from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import OAuth2PasswordBearer

class Item(BaseModel):
    item_id: int
    name: str
    description: str | None = None
    price: float
    tax: float | None = None

app = FastAPI()

#empty list for store items
items = []

# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

@app.get("/items/")
# async def read_items(token: Annotated[str, Depends(oauth2_scheme)]):
def read_items():
    return items

@app.post('/items/')
async def post_items(item: Item):
    items.append(item)
    return {"message": "Item added successfully", "item": item}


@app.get('/items/{item_id}')
async def get_one_item(item_id: int,):
    for item in items:
        if item.item_id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")

