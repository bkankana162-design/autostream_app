import re
from tool import mock_lead_capture
def detect_intent(user_input: str) -> str:
    text = user_input.lower().strip()

    greeting_words = ["hi", "hello", "hey", "good morning", "good evening"]
    pricing_words = [
        "price", "pricing", "plan", "plans", "feature", "features",
        "refund", "support", "cost", "subscription"
    ]
    high_intent_words = [
        "i want to try", "sign up", "subscribe", "buy", "get started",
        "i want the pro plan", "i want to use", "ready to start",
        "i want to try the pro plan"
    ]

    if any(word in text for word in high_intent_words):
        return "high_intent"

    if any(word in text for word in pricing_words):
        return "pricing_inquiry"

    if any(word in text for word in greeting_words):
        return "greeting"

    return "unknown"
    import re

def extract_email(text):
    match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    return match.group(0) if match else None

def extract_platform(text):
    platforms = ["youtube", "instagram", "tiktok", "facebook"]
    text_lower = text.lower()
    for p in platforms:
        if p in text_lower:
            return p.capitalize()
    return None

def extract_name(text):
    prefixes = ["i am ", "i'm ", "my name is "]
    lower = text.lower()
    for prefix in prefixes:
        if prefix in lower:
            start = lower.find(prefix) + len(prefix)
            return text[start:].strip().split()[0].capitalize()
    return None
from rag import build_vectorstore, retrieve_context
from tool import mock_lead_capture

vectorstore = build_vectorstore()

def handle_message(state, user_input):
    state["messages"].append(f"User: {user_input}")

    # detect intent
    state["intent"] = detect_intent(user_input)

    # try extracting lead info from current message
    if not state.get("user_email"):
        email = extract_email(user_input)
        if email:
            state["user_email"] = email

    if not state.get("user_platform"):
        platform = extract_platform(user_input)
        if platform:
            state["user_platform"] = platform

    if not state.get("user_name"):
        name = extract_name(user_input)
        if name:
            state["user_name"] = name

    # greeting
    if state["intent"] == "greeting":
        response = "Hi! Welcome to AutoStream. I can help with pricing, features, and plans."
        state["messages"].append(f"Agent: {response}")
        return response, state

    # pricing inquiry using RAG
    if state["intent"] == "pricing_inquiry":
        context = retrieve_context(vectorstore, user_input)
        response = f"Here’s what I found about AutoStream:\n{context}"
        state["messages"].append(f"Agent: {response}")
        return response, state

    # high intent flow
    if state["intent"] == "high_intent":
        missing_fields = []

        if not state.get("user_name"):
            missing_fields.append("name")
        if not state.get("user_email"):
            missing_fields.append("email")
        if not state.get("user_platform"):
            missing_fields.append("creator platform")

        if missing_fields:
            response = "Great! Before I help you sign up, please share your " + ", ".join(missing_fields) + "."
            state["messages"].append(f"Agent: {response}")
            return response, state

        if not state.get("lead_captured"):
            result = mock_lead_capture(
                state["user_name"],
                state["user_email"],
                state["user_platform"]
            )
            state["lead_captured"] = True
            response = result["message"]
            state["messages"].append(f"Agent: {response}")
            return response, state

    response = "Could you tell me a bit more about what you need?"
    state["messages"].append(f"Agent: {response}")
    return response, state