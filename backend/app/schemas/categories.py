from pydantic import BaseModel, ConfigDict

class CategoryResponse(BaseModel):
    category_id: int
    name: str
    parent_id: int
    commission_rate: float

    model_config = ConfigDict(from_attributes=True)