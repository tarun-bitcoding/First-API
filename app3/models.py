from sqlalchemy import Column, Integer, String, ForeignKey, Date, BigInteger
from app3.database import Base
from pydantic import EmailStr
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.sql.expression import null, text


class Customers(Base):
    __tablename__ = "Customers"

    
    CustomerID = Column(Integer, primary_key= True, index=True, autoincrement=True, nullable=False)
    CustomerName = Column(String, nullable=False)
    ContactName = Column(String, nullable=False)
    Address = Column(String, nullable=False)
    City = Column(String, nullable=False)
    PinCode = Column(Integer, nullable=False)
    Country = Column(String, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True),
                        nullable= False, server_default=text('now()'))
    

class Categories(Base):
    __tablename__ = "Categories"

    CategoryID = Column(Integer, primary_key= True, autoincrement=True, index=True, nullable=False)
    CategoryName = Column(String, nullable=False)
    Description = Column(String, nullable=False)


class Suppliers(Base):
    __tablename__ = "Suppliers"

    SupplierID = Column(Integer, primary_key=True, autoincrement=True, index=True, nullable=False)
    SupplierName = Column(String, nullable=False)
    ContactName = Column(String, nullable=False)
    Address = Column(String, nullable=False)
    City = Column(String, nullable=False)
    PinCode = Column(Integer, nullable=False)
    Country = Column(String, nullable=False)


class Shippers(Base):
    __tablename__ = "Shippers"

    ShipperID = Column(Integer, primary_key=True, autoincrement=True, index=True, nullable=False)
    ShipperName = Column(String, nullable=False)
    Phone = Column(BigInteger, nullable=True)


class Employees(Base):
    __tablename__ = "Employees"

    EmployeeID = Column(Integer, primary_key=True, autoincrement=True, index=True, nullable=False)
    EmployeeEmail = Column(String, nullable=False)
    password = Column(String, nullable=False)
    BirthDate = Column(Date, nullable=True)
    Notes = Column(String, nullable=False)


class Products(Base):
    __tablename__ = "Products"

    ProductID = Column(Integer, primary_key=True, autoincrement=True, index=True, nullable=False)
    ProductName = Column(String, nullable=False)
    SupplierID = Column(Integer, ForeignKey("Suppliers.SupplierID", ondelete="CASCADE"))
    CategoryID = Column(Integer, ForeignKey("Categories.CategoryID", ondelete="CASCADE"))
    Price = Column(Integer, nullable=False)

class Orders(Base):
    __tablename__ = "Orders"

    OrderID = Column(Integer, primary_key=True, autoincrement=True, index=True, nullable=False)
    CustomerID = Column(Integer, ForeignKey("Customers.CustomerID"), nullable=False)                     
    EmployeeID = Column(Integer, ForeignKey("Employees.EmployeeID"), nullable=False)
    OrderDate = Column(Date, nullable=True)
    ShipperID = Column(Integer, ForeignKey("Shippers.ShipperID"), nullable=False)


class OrderDetails(Base):
    __tablename__ = "OrderDetails"

    OrderDetailID = Column(Integer, primary_key=True, autoincrement=True, index=True, nullable=False)
    OrderID = Column(Integer, ForeignKey("Orders.OrderID"), nullable=False)
    ProductID = Column(Integer, ForeignKey("Products.ProductID"), nullable=False)
    Quantity = Column(Integer, nullable=False)

