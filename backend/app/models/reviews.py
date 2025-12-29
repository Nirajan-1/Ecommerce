from app.db.base import Base
from sqlalchemy import Column, Integer, String, ForeignKey

class Review(Base):
    __tablename__ = 'reviews'

    review_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id", ondelete='CASCADE'), index=True)
    product_id = Column(Integer, ForeignKey("products.product_id", ondelete='CASCADE'), index=True)
    rating = Column(Integer, nullable=False)
    comment = Column(String(225))