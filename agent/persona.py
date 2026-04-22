def detect_persona(message):
    msg = message.lower()

    if "youtube" in msg:
        return "youtuber"
    elif "instagram" in msg:
        return "influencer"
    elif "agency" in msg:
        return "agency"
    return "general"