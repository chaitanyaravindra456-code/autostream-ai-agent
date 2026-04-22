def detect_intent(message):
    msg = message.lower()

    if any(w in msg for w in ["hi", "hello", "hey"]):
        return "greeting"

    elif msg in ["yes", "yeah", "yup", "ok", "okay"]:
        return "engaged"   

    elif any(w in msg for w in ["price", "plan", "cost"]):
        return "inquiry"

    elif any(w in msg for w in ["buy", "subscribe", "try", "get started", "want"]):
        return "high_intent"

    elif any(w in msg for w in ["expensive", "costly"]):
        return "objection"

    return "general"