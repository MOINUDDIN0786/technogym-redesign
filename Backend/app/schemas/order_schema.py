from pydantic import BaseModel
from typing import List, Optional


class OrderItem(BaseModel):
    productId: Optional[str] = None
    name: str
    slug: str
    price: str
    quantity: int = 1


class Customer(BaseModel):
    fullName: str
    emailOrPhone: str
    address: Optional[str] = ""


class OrderCreate(BaseModel):
    customer: Customer
    items: List[OrderItem]
    notes: Optional[str] = ""


class OrderStatusUpdate(BaseModel):
    status: str
