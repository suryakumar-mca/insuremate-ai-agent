CLAIM_DOCUMENTS = {
    "health": [
        "Hospital bills",
        "Medical reports",
        "Discharge summary",
        "Insurance policy copy",
        "Identity proof"
    ],
    "vehicle": [
        "Driving licence",
        "Vehicle registration certificate",
        "Repair estimate",
        "Accident photographs",
        "Insurance policy copy"
    ],
    "life": [
        "Death certificate",
        "Policy document",
        "Claimant identity proof",
        "Bank account details"
    ]
}


def get_required_documents(claim_type: str):

    return CLAIM_DOCUMENTS.get(claim_type.lower())