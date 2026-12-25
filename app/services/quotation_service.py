from uuid import uuid4


def generate_quotation(data: dict):

    age = data["age"]
    coverage = data["coverage_amount"]

    # Simplified demo pricing logic
    base_premium = coverage * 0.015

    if age > 50:
        base_premium *= 1.5
    elif age > 35:
        base_premium *= 1.2

    return {
        "quotation_id": f"QUO-{uuid4().hex[:8].upper()}",
        "customer_name": data["customer_name"],
        "policy_type": data["policy_type"],
        "coverage_amount": coverage,
        "estimated_annual_premium": round(base_premium, 2),
        "status": "generated"
    }