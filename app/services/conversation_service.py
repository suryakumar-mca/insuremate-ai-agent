from datetime import datetime, timezone
from app.database.connection import db

chat_sessions_collection = db["chat_sessions"]


def get_conversation(session_id: str):
    session = chat_sessions_collection.find_one(
        {"session_id": session_id},
        {"_id": 0, "messages": 1}
    )

    if session:
        return session.get("messages", [])

    return []


def save_conversation(session_id: str, messages: list):
    chat_sessions_collection.update_one(
        {"session_id": session_id},
        {
            "$set": {
                "messages": messages,
                "updated_at": datetime.now(timezone.utc).isoformat()
            },
            "$setOnInsert": {
                "session_id": session_id,
                "created_at": datetime.now(timezone.utc).isoformat()
            }
        },
        upsert=True
    )