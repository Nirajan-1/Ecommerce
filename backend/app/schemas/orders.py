from pydantic import BaseModel, ConfigDict
from datetime import datetime

class OrderResponse(BaseModel):
    order_id: int
    user_id: int
    order_date: datetime
    status: str
    tax_amount: float
    discount_amount: float
    grand_total: float

    model_config=ConfigDict(from_attributes=True)