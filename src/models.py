from sqlalchemy import Column, Integer, Float, String, JSON, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .db import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=True)
    preferences = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class ShoppingList(Base):
    __tablename__ = "shopping_lists"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    items = Column(JSON, nullable=False)
    constraints = Column(JSON, nullable=True)
    location = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class VendorOffer(Base):
    __tablename__ = "vendor_offers"
    id = Column(Integer, primary_key=True)
    vendor = Column(String, index=True)
    sku = Column(String, index=True)
    name = Column(String)
    price = Column(Float)
    currency = Column(String, default="LKR")
    availability = Column(String, default="in_stock")
    meta = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Plan(Base):
    __tablename__ = "plans"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    shopping_list_id = Column(Integer, ForeignKey("shopping_lists.id"))
    summary = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    executed = Column(Boolean, default=False)
