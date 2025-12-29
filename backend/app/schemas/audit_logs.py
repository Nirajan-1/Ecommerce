from pydantic import BaseModel, ConfigDict
from datetime import datetime

class AuditLogResponse(BaseModel):
    log_id: int
    table_name: str
    action: set
    changed_by_user: int
    change_timestamp: datetime
    details: str

    model_config = ConfigDict(from_attributes=True)

    