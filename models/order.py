from typing import List
from pydantic import BaseModel, Field
from models.product import Product
from datetime import datetime

class Order(BaseModel):
    id: int
    client: str = Field(min_length=1, max_length=500, default="@Jhon Doe")
    facturation_Date: datetime 
    payment_confirmed: bool = False
    products: List[Product] = Field(min_length=1)