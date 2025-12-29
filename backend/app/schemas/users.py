from pydantic import BaseModel, ConfigDict
from datetime import datetime


class UserResponse(BaseModel):
    user_id: int
    full_name: str
    email: str
    tier: str
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
