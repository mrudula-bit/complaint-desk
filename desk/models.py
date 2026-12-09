from typing import Literal

from pydantic import BaseModel, Field





Class Complaint(BaseModel):
    complaint_id:  str = Field(pattern=r"C^\d{3}$")
    customer_id: str = Field(pattern=r"^CU\d{3}$")
    channel: Literal["email", "phone", "in-person"]
    text: str = Field(min_length=10, max_length=500)
    cus

    class Triage(BaseModel):
        category: Literal["Card", "Loan",  "Account", "Digital"]
        urgency: Literal["low", "medium", "high"]
        reason: str = Field(min_length=3, max_length=200)
    
