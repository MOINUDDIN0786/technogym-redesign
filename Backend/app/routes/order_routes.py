from fastapi import APIRouter, HTTPException
from bson import ObjectId

from app.db.mongodb import db
from app.schemas.order_schema import OrderCreate, OrderStatusUpdate
from app.models.helpers import serialize_doc, serialize_docs, now_utc

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("")
def create_order(payload: OrderCreate):
    data = payload.model_dump()
    data["status"] = "CREATED"
    data["createdAt"] = now_utc()
    data["updatedAt"] = now_utc()

    result = db.orders.insert_one(data)
    doc = db.orders.find_one({"_id": result.inserted_id})

    return {
        "success": True,
        "message": "Order created successfully",
        "data": serialize_doc(doc)
    }


@router.get("")
def get_orders():
    docs = db.orders.find().sort("createdAt", -1)
    data = serialize_docs(list(docs))
    return {"success": True, "count": len(data), "data": data}


@router.get("/{order_id}")
def get_order_by_id(order_id: str):
    if not ObjectId.is_valid(order_id):
        raise HTTPException(status_code=400, detail="Invalid order id")

    doc = db.orders.find_one({"_id": ObjectId(order_id)})

    if not doc:
        raise HTTPException(status_code=404, detail="Order not found")

    return {"success": True, "data": serialize_doc(doc)}


@router.patch("/{order_id}/status")
def update_order_status(order_id: str, payload: OrderStatusUpdate):
    allowed = ["CREATED", "CONFIRMED", "DISPATCHED", "DELIVERED", "CANCELLED"]

    if payload.status not in allowed:
        raise HTTPException(status_code=400, detail="Invalid order status")

    if not ObjectId.is_valid(order_id):
        raise HTTPException(status_code=400, detail="Invalid order id")

    result = db.orders.update_one(
        {"_id": ObjectId(order_id)},
        {"$set": {"status": payload.status, "updatedAt": now_utc()}}
    )

    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Order not found")

    doc = db.orders.find_one({"_id": ObjectId(order_id)})
    return {"success": True, "data": serialize_doc(doc)}
