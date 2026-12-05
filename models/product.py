from pydantic import BaseModel, Field
from decimal import Decimal

class Product(BaseModel):
    id: int
    name: str = Field(min_length=1, max_length=500, default="productName")
    description: str = Field(min_length=1, max_length=1000, default="lorem ipsum")
    units: int = Field(ge=1, le=100_000)
    stock: int = Field(ge=0, le=1_000_000)
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)

class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=500)
    description: str = Field(min_length=1, max_length=1000)
    units: int = Field(ge=1, le=100_000)
    stock: int = Field(ge=0, le=1_000_000)
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)