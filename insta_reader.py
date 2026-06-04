MOCK_PROFILES = {
    "@art_girl": """
Bio: 🎨 painter & coffee addict | studying fine arts | film lover
Posts: Just finished a new canvas — moody blues and reds. Very Into Wong Kar-wai lately.
Went to a Tarkovsky retrospective last weekend, mind blown.
Love flea markets, vintage clothes, and rainy sundays with a book.
Currently reading: Bulgakov, The Master and Margarita
Hashtags: #filmphotography #contemporaryart #vinylrecords #slowliving #arthouse
""",
    "@tech_babe": """
Bio: 💻 software engineer | sci-fi nerd | cat mom x2
Posts: Just finished The Three-Body Problem — absolutely destroyed me.
Weekend hackathon done, now binging dystopian shows. 
Love escape rooms, board game nights, strong coffee.
Currently playing: Disco Elysium
Hashtags: #scifi #coding #darkacademia #indiegames #spacenerd
""",
    "@fitness_queen": """
Bio: 🏋️ personal trainer | clean eating | good vibes only
Posts: Morning run at 6am hits different. Meal prep Sunday done!
Love motivational podcasts and true crime before sleep.
Girls trip to Bali next month 🌴
Hashtags: #fitlife #wellness #truecrime #girlstrip #sunsets
""",
}

DEFAULT_PROFILE = """
Bio: Just a girl who loves movies and good food 🎬🍕
Posts: Movie night every Friday! Currently obsessed with thrillers.
Tried a new Italian place — 10/10.
Hashtags: #movienight #foodie #thriller #weekendvibes
"""

def get_profile(username: str) -> str:
    return MOCK_PROFILES.get(username.lower(), DEFAULT_PROFILE)
