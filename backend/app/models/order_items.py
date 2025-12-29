from app.db.base import Base
from sqlalchemy import Column, Integer, Numeric, ForeignKey

class OrderItem(Base):

    __tablename__='order_items'

    item_id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.order_id", ondelete='CASCADE'), nullable=False, index=True)
    product_id = Column(Integer, ForeignKey("products.product_id", ondelete='CASCADE'), nullable=False, index=True)
    quantity = Column(Integer, nullable=False)
    unit_price_at_purchase = Column(Numeric(6,2), nullable=False)


    