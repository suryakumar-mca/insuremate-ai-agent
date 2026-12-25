from uuid import uuid4
from datetime import datetime, timezone
from app.database.connection import db


change_requests_collection = db["plan_change_requests"]


def create_plan_change_request(data: dict):

    request = {
        "request_id": f"PCR-{uuid4().hex[:8].upper()}",
        "policy_number": data["policy_number"],
        "requested_plan": data["requested_plan"],
        "reason": data["reason"],
        "status": "pending_approval",
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    change_requests_collection.insert_one(request)

    request.pop("_id", None)

    return request