import hashlib
from datetime import datetime, timezone
from typing import Any, Dict

from reports.constants import VALID_CATEGORIES, VALID_URGENCY
from reports.gemini_service import process_image_with_gemini


def _deterministic_location(seed: str) -> Dict[str, float]:
    digest = hashlib.sha256(seed.encode("utf-8")).hexdigest()
    lat_seed = int(digest[:8], 16) / 0xFFFFFFFF
    lng_seed = int(digest[8:16], 16) / 0xFFFFFFFF

    # Constrain generated coordinates around Manila for demo-safe map visualization.
    latitude = 14.35 + (lat_seed * 0.9)
    longitude = 120.85 + (lng_seed * 0.8)
    return {"latitude": round(latitude, 6), "longitude": round(longitude, 6)}


def handle_report_processing(image_path: str) -> Dict[str, Any]:
    payload = process_image_with_gemini(image_path)

    extracted_text = str(payload.get("extracted_text", "")).strip()
    category = str(payload.get("category", "Other")).strip().title()
    urgency_level = str(payload.get("urgency_level", "Medium")).strip().title()

    if not extracted_text:
        extracted_text = "No readable text extracted."

    if category not in VALID_CATEGORIES:
        category = "Other"

    if urgency_level not in VALID_URGENCY:
        urgency_level = "Medium"

    location = _deterministic_location(extracted_text)

    return {
        "extracted_text": extracted_text,
        "category": category,
        "urgency_level": urgency_level,
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "created_at": datetime.now(timezone.utc),
    }
