def retrieve_answer(query):
    query = query.lower()

    if "basic" in query:
        return "Basic Plan: $29/month, 10 videos/month, 720p resolution."

    elif "pro" in query:
        return "Pro Plan: $79/month, unlimited videos, 4K resolution, AI captions."

    elif "price" in query or "plan" in query:
        return "We offer Basic ($29/month) and Pro ($79/month) plans."

    elif "refund" in query:
        return "No refunds after 7 days."

    return "We offer video editing solutions for creators."