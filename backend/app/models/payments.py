from app.db.base import Base
from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey

class Payment(Base):
    __tablename__ = 'payments'

    payment_id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.order_id", ondelete='RESTRICT'), nullable=False, index=True)
    payment_method = Column(String(120), nullable=False)
    transaction_id = Column(Integer, unique=True,nullable=False, index=True)
    amount = Column(Numeric(10,2), nullable=False)
    status = Column(String(20))
    payment_date = Column(DateTime)

