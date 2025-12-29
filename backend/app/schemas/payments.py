from pydantic import BaseModel, ConfigDict
from datetime import datetime

class PaymentResponse(BaseModel):
    payment_id: int
    order_id: int
    payment_method: str
    transaction_id: int
    amount: float
    status: str
    payment_date: datetime

    model_config = ConfigDict(from_attributes=True)