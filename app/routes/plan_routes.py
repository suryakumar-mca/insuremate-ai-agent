from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.plan_service import create_plan_change_request
from app.services.policy_service import get_policy_by_number

router = APIRouter(prefix="/plans", tags=["Plans"])


class PlanChangeRequest(BaseModel):
    policy_number: str
    requested_plan: str
    reason: str


@router.post("/change-request")
def submit_plan_change(data: PlanChangeRequest):

    policy = get_policy_by_number(data.policy_number)

    if not policy:
        raise HTTPException(
            status_code=404,
            detail="Policy not found"
        )

    if policy["status"] != "active":
        raise HTTPException(
            status_code=400,
            detail="Only active policies can request a plan change"
        )

    request = create_plan_change_request(data.model_dump())

    return {
        "success": True,
        "message": "Plan change request submitted for approval",
        "data": request
    }