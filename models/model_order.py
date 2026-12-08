from typing import List, Optional
from pydantic import BaseModel, Field
from models.model_product import Product
from datetime import datetime

class Order(BaseModel):
    id: int
    client: str = Field(min_length=1, max_length=500, default="@Jhon Doe")
    created_date: datetime
    facturation_date: Optional[datetime] = None
    payment_confirmed: bool = False
    products: List[Product] = Field(default_factory=list)

class OrderCreate(BaseModel):
    client: str = Field(min_length=1, max_length=500)

class OrderUpdate(BaseModel):
    client: Optional[str] = Field(default=None, min_length=1, max_length=500)
    facturation_date: Optional[datetime] = None
    payment_confirmed: Optional[bool] = None

class ProductToAdd(BaseModel):
    id_product: int
    units: int = Field(gt=0)

class AddProductsToOrder(BaseModel):
    products: List[ProductToAdd] = Field(min_length=1)

class ProductIdsToRemove(BaseModel):
    products: List[int] = Field(min_length=1)