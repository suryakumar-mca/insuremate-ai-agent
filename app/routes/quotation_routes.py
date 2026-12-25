from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.services.quotation_service import generate_quotation

router = APIRouter(prefix="/quotations", tags=["Quotations"])


class QuotationRequest(BaseModel):
    customer_name: str
    age: int = Field(gt=0, le=100)
    policy_type: str
    coverage_amount: float = Field(gt=0)


@router.post("/")
def create_quotation(data: QuotationRequest):

    try:
        quotation = generate_quotation(data.model_dump())

        return {
            "success": True,
            "data": quotation
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to generate quotation"
        )