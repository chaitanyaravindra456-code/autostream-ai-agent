def generate_response(context, user, strategy, persona):

    user = user.lower()

  
    if "hi" in user or "hello" in user:
        return "Hi! Are you creating content for YouTube or Instagram?"

    if "youtube" in user:
        return "Great! For YouTube creators, the Pro plan is best with 4K and unlimited videos. Want to try it?"

    if "instagram" in user:
        return "Nice! For Instagram creators, Basic plan is a great start. Want to explore it?"


    if any(w in user for w in ["yes", "want", "try"]):
        return "Awesome! Let’s get you started. Please enter your details below."


    if "expensive" in user:
        return "I understand, but Pro plan saves hours of editing and improves content quality."

   
    if strategy == "educate":
        return context

    return "Tell me more about your content so I can help you better."