from app.db.base import Base
from sqlalchemy import Column, Integer, String

class Warehouse(Base):
    __tablename__ = "warehouses"

    location_code = Column(String(120), nullable=False)
    city = Column(String(120), nullable=False)
    capacity_limit = Column(Integer, nullable=False)


