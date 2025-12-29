from pydantic import BaseModel, ConfigDict

class ReviewResponse(BaseModel):
    review_id: int
    user_id: int
    product_id: int
    rating: int
    comment: str

    model_config = ConfigDict(from_attributes=True)