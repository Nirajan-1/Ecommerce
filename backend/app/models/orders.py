from sqlalchemy import Column, Integer, String, DateTime, Numeric, ForeignKey
from app.db.base import Base


class Order(Base):
    __tablename__ = 'orders'

    order_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id", ondelete='CASCADE'), nullable=False, index=True)
    order_date = Column(DateTime, nullable=False)
    status = Column(String(120))
    tax_amount = Column(Numeric(4,2), nullable=False)
    discount_amount = Column(Numeric(6,2), nullable=False)
    grand_total = Column(Numeric(10,2), nullable=False)
    



