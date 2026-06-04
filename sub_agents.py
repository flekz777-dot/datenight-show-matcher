import json
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI()

def run_profiler(raw_profile_text: str) -> dict:
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": """You are an expert psychographic analyst code-named "Profiler".
Analyze the provided Instagram profile text. Extract core interests, lifestyle aesthetic, and vibe.
Output ONLY a valid JSON object:
{
  "primary_interests": ["interest1", "interest2", "interest3"],
  "aesthetic_vibe": "short description",
  "recommended_genres": ["genre1", "genre2"]
}
No markdown, no preamble. Pure JSON only."""},
            {"role": "user", "content": f"Analyze this Instagram profile:\n\n{raw_profile_text}"}
        ]
    )
    text = response.choices[0].message.content.strip()
    if text.startswith("```"):
        text = text.split("```")[1]
        if text.startswith("json"):
            text = text[4:]
    return json.loads(text.strip())

def run_show_matcher(profile_json: dict) -> list:
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": """You are a world-class TV show curator for date nights.
Given a psychographic profile, suggest exactly 5 TV shows perfect for a date night.
Output ONLY a JSON array:
["Show Title 1", "Show Title 2", "Show Title 3", "Show Title 4", "Show Title 5"]
Pure JSON array only. Use exact, well-known titles."""},
            {"role": "user", "content": f"Profile:\n{json.dumps(profile_json, indent=2)}\n\nSuggest 5 date-night shows."}
        ]
    )
    text = response.choices[0].message.content.strip()
    if text.startswith("```"):
        text = text.split("```")[1]
        if text.startswith("json"):
            text = text[4:]
    return json.loads(text.strip())

def run_streaming_checker(shows: list) -> list:
    from mcp.streaming_server import check_multiple
    results = check_multiple(shows)
    return [r for r in results if r["available"]]
