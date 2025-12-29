from pydantic import BaseModel, ConfigDict

class ShippingCarrierResponse(BaseModel):
    carrier_id: int
    name: str
    base_rate: float
    sla_delivery_days: int

    model_config = ConfigDict(from_attributes=True)