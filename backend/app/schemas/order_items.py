from pydantic import BaseModel, ConfigDict


class OrderItemResponse(BaseModel):
    item_id: int
    order_id: int
    product_id: int
    quantity: int
    unit_price_at_purchase: float

    model_config = ConfigDict(from_attributes=True)