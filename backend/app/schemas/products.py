from pydantic import BaseModel, ConfigDict

class ProductResponse(BaseModel):
    product_id: int
    sku: str
    name: str
    price: float
    weight_kg: float
    category_id: int
    is_discontinued: bool

    model_config = ConfigDict(from_attributes=True)