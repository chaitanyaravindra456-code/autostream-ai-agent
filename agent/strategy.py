def decide_strategy(intent, score):
    if intent == "objection":
        return "handle_objection"

    if intent == "high_intent" or score > 50:
        return "capture_lead"

    if intent == "inquiry":
        return "educate"

    if score < 30:
        return "nurture"

    return "normal"