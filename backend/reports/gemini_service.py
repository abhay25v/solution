import json
import logging
import mimetypes
import os
from typing import Any, Dict

import google.generativeai as genai

from reports.constants import VALID_CATEGORIES, VALID_URGENCY

logger = logging.getLogger(__name__)

PROMPT = """You are an AI assisting in disaster relief.

Extract:
- extracted_text
- category (Food, Medical, Shelter, Other)
- urgency_level (Low, Medium, High, Critical)

Return ONLY valid JSON.
"""


def _extract_json(raw_text: str) -> Dict[str, Any]:
    text = raw_text.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        if len(lines) >= 3:
            text = "\n".join(lines[1:-1]).strip()
    return json.loads(text)


def _normalize_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    extracted_text = str(payload.get("extracted_text", "")).strip()
    category = str(payload.get("category", "Other")).strip().title()
    urgency_level = str(payload.get("urgency_level", "Medium")).strip().title()

    if category not in VALID_CATEGORIES:
        category = "Other"
    if urgency_level not in VALID_URGENCY:
        urgency_level = "Medium"

    return {
        "extracted_text": extracted_text,
        "category": category,
        "urgency_level": urgency_level,
    }


def process_image_with_gemini(image_path: str) -> Dict[str, Any]:
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    model_name = os.getenv("GEMINI_MODEL", "gemini-1.5-pro").strip()

    if not api_key:
        raise RuntimeError("Missing GEMINI_API_KEY environment variable.")

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(model_name=model_name)

    try:
        mime_type, _ = mimetypes.guess_type(image_path)
        if not mime_type or not mime_type.startswith("image/"):
            mime_type = "image/jpeg"

        with open(image_path, "rb") as image_file:
            image_bytes = image_file.read()

        response = model.generate_content(
            [
                PROMPT,
                {
                    "mime_type": mime_type,
                    "data": image_bytes,
                },
            ],
            generation_config={"temperature": 0.1, "response_mime_type": "application/json"},
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        payload = _extract_json(response.text)
        return _normalize_payload(payload)
    except json.JSONDecodeError as exc:
        logger.exception("Gemini response was not valid JSON")
        raise RuntimeError("Gemini returned invalid JSON.") from exc
    except Exception as exc:
        logger.exception("Failed to process image with Gemini")
        raise RuntimeError("Gemini processing failed.") from exc
