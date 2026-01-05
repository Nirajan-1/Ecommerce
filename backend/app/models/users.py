from sqlalchemy import Column, Integer, String, DateTime, Boolean
from backend.app.db.base import Base
from datetime import datetime, timezone


class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(120), unique=True, index=True, nullable=False)
    password_hash = Column(String(225), nullable=True)
    tier = Column(String(120))
    is_active = Column(Boolean)
    created_at = Column(DateTime, default=datetime.now(timezone.utc), nullable=False)
    role = Column(String(50), nullable=False)