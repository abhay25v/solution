import os
from typing import Any, Dict, List

import firebase_admin
from firebase_admin import credentials, firestore

_db = None


def _firebase_credentials() -> credentials.Base:
    project_id = os.getenv("FIREBASE_PROJECT_ID", "").strip()
    client_email = os.getenv("FIREBASE_CLIENT_EMAIL", "").strip()
    private_key = os.getenv("FIREBASE_PRIVATE_KEY", "").replace("\\n", "\n")

    if not project_id or not client_email or not private_key:
        raise RuntimeError(
            "Missing Firebase credentials. Set FIREBASE_PROJECT_ID, FIREBASE_CLIENT_EMAIL, FIREBASE_PRIVATE_KEY."
        )

    return credentials.Certificate(
        {
            "type": "service_account",
            "project_id": project_id,
            "private_key": private_key,
            "client_email": client_email,
            "token_uri": "https://oauth2.googleapis.com/token",
        }
    )


def get_firestore_client() -> firestore.Client:
    global _db

    if _db is not None:
        return _db

    if not firebase_admin._apps:
        cred = _firebase_credentials()
        firebase_admin.initialize_app(cred)

    _db = firestore.client()
    return _db


def save_report_to_firestore(data: Dict[str, Any]) -> str:
    db = get_firestore_client()
    doc_ref = db.collection("reports").document()
    doc_ref.set(data)
    return doc_ref.id


def list_reports(limit: int = 100) -> List[Dict[str, Any]]:
    db = get_firestore_client()
    docs = (
        db.collection("reports")
        .order_by("created_at", direction=firestore.Query.DESCENDING)
        .limit(limit)
        .stream()
    )

    results: List[Dict[str, Any]] = []
    for doc in docs:
        data = doc.to_dict() or {}
        data["id"] = doc.id
        created_at = data.get("created_at")
        if hasattr(created_at, "isoformat"):
            data["created_at"] = created_at.isoformat()
        results.append(data)

    return results
