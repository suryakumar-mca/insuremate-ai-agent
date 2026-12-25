
import os
import certifi

from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

# Source: your existing local MongoDB
LOCAL_URI = "mongodb://localhost:27017/"

# Destination: MongoDB Atlas
ATLAS_URI = os.getenv("MONGODB_URI")
DATABASE_NAME = os.getenv("MONGODB_DATABASE", "insuremate")

if not ATLAS_URI:
    raise ValueError("MONGODB_URI is missing from .env")

local_client = MongoClient(
    LOCAL_URI,
    serverSelectionTimeoutMS=10000
)

atlas_client = MongoClient(
    ATLAS_URI,
    tlsCAFile=certifi.where(),
    serverSelectionTimeoutMS=15000
)

try:
    # Verify both connections
    local_client.admin.command("ping")
    atlas_client.admin.command("ping")

    print("Both MongoDB connections successful.")

    # Access the policies collections
    local_collection = local_client[DATABASE_NAME]["policies"]
    atlas_collection = atlas_client[DATABASE_NAME]["policies"]

    # Read existing local policies
    policies = list(local_collection.find({}, {"_id": 0}))

    if not policies:
        print("No policies found in local MongoDB.")
    else:
        print(f"Found {len(policies)} local policies.")

        # Insert or update each policy in Atlas.
        # Running this script again won't create duplicates.
        for policy in policies:
            atlas_collection.update_one(
                {"policy_number": policy["policy_number"]},
                {"$set": policy},
                upsert=True
            )

        print("Policy migration completed!")

    # Verify destination
    atlas_count = atlas_collection.count_documents({})

    print(f"Policies in MongoDB Atlas: {atlas_count}")

    for policy in atlas_collection.find({}, {"_id": 0}):
        print(
            policy["policy_number"],
            "-",
            policy["customer_name"]
        )

finally:
    local_client.close()
    atlas_client.close()
