#!/usr/bin/env python3
"""
DateNight Show Matcher
Usage: python main.py @username

Example:
  python main.py @art_girl
  python main.py @tech_babe
  python main.py @fitness_queen
"""

import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(__file__))

# Load .env if present
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from agents.insta_reader import get_profile
from agents.sub_agents import run_profiler, run_show_matcher, run_streaming_checker
from orchestrator import run_orchestrator


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py @username")
        print("Example: python main.py @art_girl")
        sys.exit(1)

    username = sys.argv[1]
    if not username.startswith("@"):
        username = "@" + username

    print(f"\n🔍 Scanning profile {username}...")

    # Step 1 — Read Instagram (mock)
    raw_profile = get_profile(username)
    print("✅ Profile loaded")

    # Step 2 — Analyze interests
    print("🧠 Analyzing interests...")
    profile_json = run_profiler(raw_profile)
    print(f"✅ Profile analyzed: {profile_json.get('aesthetic_vibe', '')}")

    # Step 3 — Match shows
    print("🎬 Finding matching shows...")
    candidate_shows = run_show_matcher(profile_json)
    print(f"✅ Candidates: {', '.join(candidate_shows)}")

    # Step 4 — Check streaming availability
    print("📡 Checking Netflix & HBO availability...")
    available = run_streaming_checker(candidate_shows)

    if not available:
        print("⚠️  No matches found on Netflix/HBO. Trying again with broader search...")
        # Retry with different framing
        from agents.sub_agents import run_show_matcher as matcher
        candidate_shows = matcher({**profile_json, "note": "Focus on Netflix and HBO shows only"})
        available = run_streaming_checker(candidate_shows)

    print(f"✅ Found {len(available)} shows on your subscriptions\n")

    # Step 5 — Orchestrator formats final output
    result = run_orchestrator(username, profile_json, available)
    print(result)
    print()


if __name__ == "__main__":
    main()
