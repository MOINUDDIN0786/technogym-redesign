from pydantic import BaseModel
from typing import List, Optional


class ProductCreate(BaseModel):
    name: str
    slug: str
    category: str
    price: str = "Request price"
    numericPrice: int = 0
    tag: str = ""
    description: str
    shortDescription: str = ""
    image: str
    gallery: List[str] = []
    specs: List[str] = []
    features: List[str] = []
    stock: int = 0
    isFeatured: bool = False
    isActive: bool = True


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    slug: Optional[str] = None
    category: Optional[str] = None
    price: Optional[str] = None
    numericPrice: Optional[int] = None
    tag: Optional[str] = None
    description: Optional[str] = None
    shortDescription: Optional[str] = None
    image: Optional[str] = None
    gallery: Optional[List[str]] = None
    specs: Optional[List[str]] = None
    features: Optional[List[str]] = None
    stock: Optional[int] = None
    isFeatured: Optional[bool] = None
    isActive: Optional[bool] = None
