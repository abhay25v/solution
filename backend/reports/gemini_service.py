import json
import logging
import os
from typing import Any, Dict

import google.generativeai as genai
from PIL import Image

from reports.constants import VALID_CATEGORIES, VALID_URGENCY

logger = logging.getLogger(__name__)

PROMPT = """You are an AI assisting in disaster relief.

Extract:
- extracted_text
- category (Food, Medical, Shelter, Other)
- urgency_level (Low, Medium, High, Critical)

Return ONLY valid JSON.
"""

DEFAULT_FALLBACK_MODELS = ("gemini-1.5-flash-002",)
DEFAULT_MODEL_PREFERENCES = (
    "gemini-2.5-flash",
    "gemini-2.0-flash",
    "gemini-flash-latest",
)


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


def _model_candidates(primary_model: str) -> list[str]:
    candidates = [primary_model]
    fallback_models = os.getenv(
        "GEMINI_FALLBACK_MODELS",
        ",".join((*DEFAULT_MODEL_PREFERENCES, *DEFAULT_FALLBACK_MODELS)),
    )
    for candidate in fallback_models.split(","):
        candidate = candidate.strip()
        if candidate and candidate not in candidates:
            candidates.append(candidate)
    return candidates


def _supported_model_names() -> set[str]:
    return {
        model.name.removeprefix("models/")
        for model in genai.list_models()
        if "generateContent" in getattr(model, "supported_generation_methods", [])
    }


def _resolve_model_name(preferred_models: list[str]) -> str:
    supported_models = _supported_model_names()
    for candidate in preferred_models:
        if candidate in supported_models:
            return candidate
    raise RuntimeError(
        "No supported Gemini generateContent model was found for this API key. "
        "Check the available models in Google AI Studio."
    )


def process_image_with_gemini(image_path: str) -> Dict[str, Any]:
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    model_name = os.getenv("GEMINI_MODEL", "gemini-1.5-pro").strip()

    if not api_key:
        raise RuntimeError("Missing GEMINI_API_KEY environment variable.")

    genai.configure(api_key=api_key)

    model_name = _resolve_model_name(_model_candidates(model_name))

    try:
        model = genai.GenerativeModel(model_name=model_name)

        with Image.open(image_path) as image:
            image.load()
            response = model.generate_content(
                [PROMPT, image],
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
        logger.exception("Failed to process image with Gemini using model %s", model_name)
        raise RuntimeError(f"Gemini processing failed: {exc}") from exc
