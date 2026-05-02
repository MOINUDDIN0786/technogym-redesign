from fastapi import APIRouter, HTTPException
from bson import ObjectId

from app.db.mongodb import db
from app.schemas.inquiry_schema import InquiryCreate, InquiryStatusUpdate
from app.models.helpers import serialize_doc, serialize_docs, now_utc

router = APIRouter(prefix="/inquiries", tags=["Inquiries"])


@router.post("")
def create_inquiry(payload: InquiryCreate):
    data = payload.model_dump()
    data["status"] = "NEW"
    data["createdAt"] = now_utc()
    data["updatedAt"] = now_utc()

    result = db.inquiries.insert_one(data)
    doc = db.inquiries.find_one({"_id": result.inserted_id})

    return {
        "success": True,
        "message": "Inquiry submitted successfully",
        "data": serialize_doc(doc)
    }


@router.get("")
def get_inquiries():
    docs = db.inquiries.find().sort("createdAt", -1)
    data = serialize_docs(list(docs))
    return {"success": True, "count": len(data), "data": data}


@router.patch("/{inquiry_id}/status")
def update_inquiry_status(inquiry_id: str, payload: InquiryStatusUpdate):
    if payload.status not in ["NEW", "IN_PROGRESS", "CLOSED"]:
        raise HTTPException(status_code=400, detail="Invalid inquiry status")

    if not ObjectId.is_valid(inquiry_id):
        raise HTTPException(status_code=400, detail="Invalid inquiry id")

    result = db.inquiries.update_one(
        {"_id": ObjectId(inquiry_id)},
        {"$set": {"status": payload.status, "updatedAt": now_utc()}}
    )

    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Inquiry not found")

    doc = db.inquiries.find_one({"_id": ObjectId(inquiry_id)})
    return {"success": True, "data": serialize_doc(doc)}
