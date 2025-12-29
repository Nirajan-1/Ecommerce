from pydantic import BaseModel, ConfigDict

class WarehouseResponse(BaseModel):
    warehouse_id: int
    location_code: int
    city: str
    capacity_limit: int

    model_config = ConfigDict(from_attributes=True)