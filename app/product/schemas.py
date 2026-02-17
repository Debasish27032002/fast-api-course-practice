from pydantic import BaseModel
from datetime import datetime

class ProductBase(BaseModel): 
    name: str
    description: str
    price: int

class ProductRead(BaseModel):
    id: int
    name: str
    description: str
    price: int
    created_at: datetime
    model_config = {"from_attributes": True}

