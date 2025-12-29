from app.db.base import Base
from sqlalchemy import Column, Integer, DateTime, ForeignKey

class Inventory(Base):
    __tablename__ = 'inventory'

    inventory_id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.product_id", ondelete='RESTRICT'), index=True)
    warehouse_id = Column(Integer, ForeignKey("warehouses.warehouse_id", ondelete="RESTRICT"), index=True)
    quantity_on_hand = Column(Integer)
    last_restock_date = Column(DateTime)