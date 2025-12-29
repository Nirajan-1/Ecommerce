from pydantic import BaseModel, ConfigDict
from datetime import datetime

class ShipmentResponse(BaseModel):
    shipment_id: int
    order_id: int
    carrier_id: int
    tracking_number: int
    shipped_date: datetime
    estimated_arrival: datetime

    model_config = ConfigDict(from_attributes=True)