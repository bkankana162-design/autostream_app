from agent import handle_message

state = {
    "messages": [],
    "intent": "",
    "user_name": None,
    "user_email": None,
    "user_platform": None,
    "lead_captured": False
}

print("AutoStream Agent is running. Type 'exit' to stop.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break

    response, state = handle_message(state, user_input)
    print("Agent:", response)
    