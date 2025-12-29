from pydantic import BaseModel, ConfigDict
from datetime import datetime

class InventoryResponse(BaseModel):
    inventory_id: int
    product_int: int
    warehouse_id: int
    quantity_on_hand: int
    last_restock_date: datetime

    model_config = ConfigDict(from_attributes=True)