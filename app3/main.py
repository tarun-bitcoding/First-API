from fastapi import FastAPI, APIRouter
from app3 import models, schemas
from app3.database import engine, get_database_db
from app3.routers import customer, category, employee, order, product, shipper, supplier, Authentication

# router = APIRouter()
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(Authentication.router)

app.include_router(employee.router)
app.include_router(shipper.router)
app.include_router(supplier.router)
app.include_router(customer.router)
app.include_router(category.router)
app.include_router(product.router)
app.include_router(order.router)


@app.get('/')
def get():
    return {"Hello Welcome!"}
