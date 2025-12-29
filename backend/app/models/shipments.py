from app.db.base import Base
from sqlalchemy import Column, Integer, String, Numeric,  ForeignKey

class Shipment(Base):
    __tablename__ = 'shipments'

    shipment_id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey('orders.order_id', ondelete='CASCADE'), nullable=False, index=True)
    carrier_id = Column(Integer, ForeignKey('shipping_carriers.carrier_id', ondelete='RESTRICT'), nullable=False, index=True)
    name = Column(String, nullable=False)
    base_rate = Column(Numeric(3,2), nullable=False)
    sla_delivery_rate = Column(Integer)