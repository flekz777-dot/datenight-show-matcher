import json
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI()

def run_orchestrator(username: str, profile_json: dict, available_shows: list) -> str:
    context = {
        "username": username,
        "psychographic_profile": profile_json,
        "available_shows": available_shows
    }
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": """You are a charming date-night assistant called DateNight Matcher.
Format your output exactly like this:

🎬 DateNight Show Matcher — Results for {username}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

👤 Profile Vibe: {aesthetic_vibe}
🎯 Her Interests: {interests}

📺 TOP PICKS FOR TONIGHT:

1. {Show Name} — {Platform}
   💬 Why it's perfect: {1-2 sentences tailored to her profile}

2. {Show Name} — {Platform}
   💬 Why it's perfect: {1-2 sentences}

3. {Show Name} — {Platform}
   💬 Why it's perfect: {1-2 sentences}

✨ Pro tip: {a short charming tip based on her vibe}

Max 3 shows. Keep it warm and specific to her personality."""},
            {"role": "user", "content": f"Generate recommendation:\n\n{json.dumps(context, indent=2)}"}
        ]
    )
    return response.choices[0].message.content
