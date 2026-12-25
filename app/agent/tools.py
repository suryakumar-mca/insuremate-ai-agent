from app.services.policy_service import get_policy_by_number
from app.services.quotation_service import generate_quotation
from app.services.claims_service import get_required_documents
from app.services.plan_service import create_plan_change_request


# Tool 1: Retrieve policy details
def get_policy_details(policy_number: str):
    policy = get_policy_by_number(policy_number)

    if not policy:
        return {"error": "Policy not found"}

    return policy


# Tool 2: Generate insurance quotation
def generate_insurance_quotation(
    customer_name: str,
    age: int,
    policy_type: str,
    coverage_amount: float
):
    return generate_quotation({
        "customer_name": customer_name,
        "age": age,
        "policy_type": policy_type,
        "coverage_amount": coverage_amount
    })


# Tool 3: Retrieve claim documents
def get_claim_documents(claim_type: str):
    documents = get_required_documents(claim_type)

    if documents is None:
        return {"error": "Unsupported claim type"}

    return {
        "claim_type": claim_type,
        "required_documents": documents
    }


# Tool 4: Submit plan change request
def submit_plan_change_request(
    policy_number: str,
    requested_plan: str,
    reason: str
):
    policy = get_policy_by_number(policy_number)

    if not policy:
        return {"error": "Policy not found"}

    if policy["status"] != "active":
        return {"error": "Only active policies can request a plan change"}

    return create_plan_change_request({
        "policy_number": policy_number,
        "requested_plan": requested_plan,
        "reason": reason
    })



TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_policy_details",
            "description": "Retrieve insurance policy details using a policy number.",
            "parameters": {
                "type": "object",
                "properties": {
                    "policy_number": {
                        "type": "string",
                        "description": "The customer's insurance policy number."
                    }
                },
                "required": ["policy_number"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "generate_insurance_quotation",
            "description": "Generate an estimated insurance quotation using customer details.",
            "parameters": {
                "type": "object",
                "properties": {
                    "customer_name": {"type": "string"},
                    "age": {"type": "integer"},
                    "policy_type": {
                        "type": "string",
                        "enum": ["health", "life", "vehicle"]
                    },
                    "coverage_amount": {"type": "number"}
                },
                "required": [
                    "customer_name",
                    "age",
                    "policy_type",
                    "coverage_amount"
                ]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_claim_documents",
            "description": "Retrieve the required documents for an insurance claim.",
            "parameters": {
                "type": "object",
                "properties": {
                    "claim_type": {
                        "type": "string",
                        "enum": ["health", "life", "vehicle"]
                    }
                },
                "required": ["claim_type"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "submit_plan_change_request",
            "description": "Submit a plan change request for an existing active policy. This creates a pending request and does not change the policy itself.",
            "parameters": {
                "type": "object",
                "properties": {
                    "policy_number": {"type": "string"},
                    "requested_plan": {"type": "string"},
                    "reason": {"type": "string"}
                },
                "required": [
                    "policy_number",
                    "requested_plan",
                    "reason"
                ]
            }
        }
    }
]


# Map tool names to Python functions
AVAILABLE_FUNCTIONS = {
    "get_policy_details": get_policy_details,
    "generate_insurance_quotation": generate_insurance_quotation,
    "get_claim_documents": get_claim_documents,
    "submit_plan_change_request": submit_plan_change_request
}