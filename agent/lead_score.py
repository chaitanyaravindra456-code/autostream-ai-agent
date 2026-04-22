def calculate_score(state, message):
    score = state.get("score", 0)
    msg = message.lower()

    if "price" in msg:
        score += 10

    if "pro" in msg:
        score += 20

    if "youtube" in msg or "instagram" in msg:
        score += 20

    if any(w in msg for w in ["buy", "try", "want"]):
        score += 30

    score += 5  # interaction bonus

    return min(score, 100)