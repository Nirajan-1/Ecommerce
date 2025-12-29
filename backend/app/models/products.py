from backend.app.db.base import Base
from sqlalchemy import Column, Integer, String, Numeric, Boolean, ForeignKey

class Product(Base):
    __tablename__='products'

    product_id = Column(Integer, primary_key=True, index=True)
    sku = Column(String(120), unique=True, nullable=False)
    name = Column(String(120), nullable=False)
    price = Column(Numeric(6,2), nullable=False)
    weight_kg = Column(Numeric(4,2), nullable=False)
    category_id = Column(Integer, ForeignKey('categories.id',ondelete='CASCADE'), nullable=False, index=True)
    is_discontinued = Column(Boolean)
    