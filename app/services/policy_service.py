from app.database.connection import policies_collection


def get_policy_by_number(policy_number: str):

    policy = policies_collection.find_one(
        {"policy_number": policy_number},
        {"_id": 0}
    )

    return policy