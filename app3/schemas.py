from pydantic import BaseModel, EmailStr, constr
from datetime import datetime
from typing import Optional

class Customers(BaseModel):
    # CustomerID: int
    CustomerName: str
    ContactName: str
    Address: str
    City: str
    PinCode: int
    Country: str
    # created_at: datetime

    class Config:
        from_attributes = True


class Categories(BaseModel):
    # CategoryID: int
    CategoryName: str
    Description: str

    class Config:
        from_attributes = True


class Suppliers(BaseModel):
    #SupplierID: int
    SupplierName: str
    ContactName: str
    Address: str
    City: str
    PinCode: int
    Country: str

    class Config:
        from_attributes = True



class Shippers(BaseModel):
    #ShipperId: int
    ShipperName: str
    Phone: int

    class Config:
        from_attributes = True


class Employees(BaseModel):
    #EmployeeID: int
    # EmployeeName: str
    EmployeeEmail: EmailStr
    password: str
    # BirthDate: datetime
    Notes: str

    class Config:
        from_attributes = True


class Products(BaseModel):
    #ProductID: int
    ProductName: str
    SupplierID: int             #from Suppliers table
    CategoryID: int             #from Categories table
    Price: int

    class Config:
        from_attributes = True


class Orders(BaseModel):
    #OrderID: int
    CustomerID: int             #from customers table
    EmployeeID: int             #from employees table
    OrderDate: datetime
    ShipperID: int              #from shippers table

    class Config:
        from_attributes = True 


#############################################################

class EmployeeLogin(BaseModel):
    email: EmailStr
    password: str


##############################################################

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[int] = None 