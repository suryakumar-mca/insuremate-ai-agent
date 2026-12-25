from fastapi import APIRouter, HTTPException
from app.services.policy_service import get_policy_by_number

router = APIRouter(prefix="/policies", tags=["Policies"])


@router.get("/{policy_number}")
def get_policy(policy_number: str):

    policy = get_policy_by_number(policy_number)

    if not policy:
        raise HTTPException(
            status_code=404,
            detail="Policy not found"
        )

    return {
        "success": True,
        "data": policy
    }