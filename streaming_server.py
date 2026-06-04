"""
Mini MCP-style streaming checker.
Exposes a single tool: check_streaming_availability(show_title)
Returns which of Netflix/HBO the show is available on.
"""
import json
import os

CATALOG_PATH = os.path.join(os.path.dirname(__file__), "../data/catalog.json")
ALLOWED_PLATFORMS = {"Netflix", "HBO", "HBO Max"}

def load_catalog() -> dict:
    with open(CATALOG_PATH, "r") as f:
        return json.load(f)

def check_streaming_availability(show_title: str) -> dict:
    """
    MCP Tool: check_streaming_availability
    Returns availability on Netflix or HBO for a given show title.
    """
    catalog = load_catalog()
    platforms = catalog.get(show_title, [])
    available = [p for p in platforms if p in ALLOWED_PLATFORMS]

    return {
        "show": show_title,
        "available": len(available) > 0,
        "platforms": available,
        "note": "User has Netflix and HBO subscriptions only."
    }

def check_multiple(shows: list[str]) -> list[dict]:
    return [check_streaming_availability(s) for s in shows]

# Tool definition for Claude (MCP-style)
STREAMING_TOOL = {
    "name": "check_streaming_availability",
    "description": (
        "Check if a TV show is available on Netflix or HBO. "
        "User has subscriptions to Netflix and HBO only. "
        "Returns availability status and platform list."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "shows": {
                "type": "array",
                "items": {"type": "string"},
                "description": "List of show titles to check"
            }
        },
        "required": ["shows"]
    }
}
