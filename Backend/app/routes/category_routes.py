from fastapi import APIRouter, HTTPException
from pymongo.errors import DuplicateKeyError
from datetime import datetime, timezone

from app.db.mongodb import db
from app.schemas.category_schema import CategoryCreate
from app.models.helpers import serialize_doc, serialize_docs, now_utc

router = APIRouter(prefix="/categories", tags=["Categories"])


@router.get("")
def get_categories():
    docs = db.categories.find({"isActive": True}).sort("name", 1)
    data = serialize_docs(list(docs))
    return {"success": True, "count": len(data), "data": data}


@router.get("/{slug}")
def get_category_by_slug(slug: str):
    doc = db.categories.find_one({"slug": slug, "isActive": True})
    if not doc:
        raise HTTPException(status_code=404, detail="Category not found")
    return {"success": True, "data": serialize_doc(doc)}


@router.post("")
def create_category(payload: CategoryCreate):
    data = payload.model_dump()
    data["createdAt"] = now_utc()
    data["updatedAt"] = now_utc()

    try:
        result = db.categories.insert_one(data)
    except DuplicateKeyError:
        raise HTTPException(status_code=409, detail="Category slug already exists")

    doc = db.categories.find_one({"_id": result.inserted_id})
    return {"success": True, "data": serialize_doc(doc)}
