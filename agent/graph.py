from agent.intent import detect_intent
from agent.rag import retrieve_answer
from agent.persona import detect_persona
from agent.lead_score import calculate_score
from agent.strategy import decide_strategy
from agent.response import generate_response

def process_message(state, user):

    # Initialize history
    if "history" not in state:
        state["history"] = []

    state["history"].append(user)

    # Detect intent
    intent = detect_intent(user)

    # Detect persona
    persona = detect_persona(user)
    if persona != "general":
        state["persona"] = persona

    # Update score
    state["score"] = calculate_score(state, user)

    # Decide strategy
    strategy = decide_strategy(intent, state["score"])

    # Get knowledge
    context = retrieve_answer(user)

    # 🔥 IMPORTANT: pass raw user input (not only strategy)
    response = generate_response(context, user, strategy, state.get("persona", "general"))

    return response, strategy