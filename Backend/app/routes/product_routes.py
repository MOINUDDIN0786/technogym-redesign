from fastapi import APIRouter, HTTPException, Query
from bson import ObjectId
from pymongo.errors import DuplicateKeyError

from app.db.mongodb import db
from app.schemas.product_schema import ProductCreate, ProductUpdate
from app.models.helpers import serialize_doc, serialize_docs, now_utc

router = APIRouter(prefix="/products", tags=["Products"])


@router.get("")
def get_products(
    category: str | None = None,
    search: str | None = None,
    featured: bool | None = None
):
    query = {"isActive": True}

    if category:
        query["category"] = {"$regex": category, "$options": "i"}

    if featured is not None:
        query["isFeatured"] = featured

    if search:
        query["$or"] = [
            {"name": {"$regex": search, "$options": "i"}},
            {"category": {"$regex": search, "$options": "i"}},
            {"description": {"$regex": search, "$options": "i"}}
        ]

    docs = db.products.find(query).sort("createdAt", -1)
    data = serialize_docs(list(docs))
    return {"success": True, "count": len(data), "data": data}


@router.get("/{slug}")
def get_product_by_slug(slug: str):
    doc = db.products.find_one({"slug": slug, "isActive": True})
    if not doc:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"success": True, "data": serialize_doc(doc)}


@router.post("")
def create_product(payload: ProductCreate):
    data = payload.model_dump()
    data["createdAt"] = now_utc()
    data["updatedAt"] = now_utc()

    try:
        result = db.products.insert_one(data)
    except DuplicateKeyError:
        raise HTTPException(status_code=409, detail="Product slug already exists")

    doc = db.products.find_one({"_id": result.inserted_id})
    return {"success": True, "data": serialize_doc(doc)}


@router.put("/{product_id}")
def update_product(product_id: str, payload: ProductUpdate):
    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=400, detail="Invalid product id")

    update_data = {k: v for k, v in payload.model_dump().items() if v is not None}
    update_data["updatedAt"] = now_utc()

    result = db.products.update_one(
        {"_id": ObjectId(product_id)},
        {"$set": update_data}
    )

    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Product not found")

    doc = db.products.find_one({"_id": ObjectId(product_id)})
    return {"success": True, "data": serialize_doc(doc)}


@router.delete("/{product_id}")
def delete_product(product_id: str):
    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=400, detail="Invalid product id")

    result = db.products.update_one(
        {"_id": ObjectId(product_id)},
        {"$set": {"isActive": False, "updatedAt": now_utc()}}
    )

    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Product not found")

    return {"success": True, "message": "Product disabled successfully"}
