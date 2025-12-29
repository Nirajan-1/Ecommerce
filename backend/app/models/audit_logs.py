from app.db.base import Base
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime, timezone
class AuditLog(Base):
    __tablename__ = "audit_logs"

    log_id = Column(Integer, primary_key=True, index=True)
    table_name = Column(String(120))
    action = Column(String(20))
    changed_by_user = Column(Integer, ForeignKey("users.user_id", ondelete="SET NULL"), nullable=False, index="True")
    change_timestamp = Column(DateTime, default=datetime.now(timezone.utc))
    details = String(1000)
