from fastapi import APIRouter, HTTPException
from app.services.claims_service import get_required_documents

router = APIRouter(prefix="/claims", tags=["Claims"])


@router.get("/documents/{claim_type}")
def get_claim_documents(claim_type: str):

    documents = get_required_documents(claim_type)

    if documents is None:
        raise HTTPException(
            status_code=404,
            detail="Unsupported claim type"
        )

    return {
        "success": True,
        "claim_type": claim_type,
        "required_documents": documents
    }