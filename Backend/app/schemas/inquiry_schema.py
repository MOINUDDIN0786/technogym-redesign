from pydantic import BaseModel
from typing import Optional


class InquiryCreate(BaseModel):
    fullName: str
    emailOrPhone: str
    requirementType: str = "Home Gym"
    message: Optional[str] = ""


class InquiryStatusUpdate(BaseModel):
    status: str
