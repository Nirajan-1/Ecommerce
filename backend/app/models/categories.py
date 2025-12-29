from app.db.base import Base
from sqlalchemy import Column, Integer, String, Numeric, ForeignKey

class Category(Base):

    __tablename__ = 'categories'

    category_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(120), nullable=False)
    parent_id = Column(Integer, ForeignKey('categories.category_id', ondelete="SET NULL"), nullable=True)
    commission_rate = Column(Numeric(3,2))